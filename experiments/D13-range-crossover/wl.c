/*
 * wl.c -- Wang-Landau density of states for the q-state Potts ring with
 * power-law couplings, restricted to an energy window.
 *
 * Model.  N sites on a ring, H = - sum_{i<j} J(r_ij) delta(s_i, s_j), with
 * J(r) proportional to d(r)^-alpha, d(r) = (N/pi) sin(pi r / N) the chord
 * distance (smooth and periodic), and the Kac normalization
 * sum_{r=1}^{N-1} J(r) = 1: every site's total coupling is 1 for every alpha,
 * so the ground state is E = -N/2 and the energy is extensive at every alpha.
 * (A uniform rescaling of J rescales e and leaves the order-0 defect unchanged;
 * the normalization matters only for alpha <= 1, where it is what makes the
 * energy extensive.)
 *
 * Energies are real, so ln Omega is binned: bin b covers
 * e in [elo + b*de, elo + (b+1)*de), de = (ehi - elo)/nbin.  The walker is
 * confined to the window; moves leaving it are rejected (and the current bin is
 * updated, as usual for windowed WL).
 *
 * Moves: a random site takes a random different colour.  Local fields
 * h[c][i] = sum_j J_ij delta(s_j, c) make dE = h[a][k] - h[b][k] O(1); an
 * accepted move updates two rows of h in O(N).  Fields and E are rebuilt from
 * scratch every 2^20 accepted moves to stop round-off drift.
 *
 * Schedule: Belardinelli-Pereyra, as D12 after its Amendment A.  The initial
 * phase halves ln f each time every *expected* bin has been visited since the
 * last halving (checked every 10*nbin trials), until ln f < 1/t; then
 * ln f = 1/t, t = trials / nexp, until ln f < lnf_final.  Expected bins: all of
 * them, unless a mask file (one 0/1 per bin) is given -- the validation passes
 * the non-empty bins of an exact enumeration.  A run whose initial phase cannot
 * finish aborts (exit 3) instead of hanging (4e11 trials, or $WL_MAXTRIALS).
 *
 * Measurement: once ln f < 1e-4 the walker accumulates, per bin, the visit
 * count, the mean energy density, and the mean of sum_c x_c^2 (x_c = n_c/N),
 * the Potts overlap: (1 + (q-1) m^2)/q for a phase with order parameter m.
 * Within a bin WL weights all states equally, so these are microcanonical
 * averages over the bin.
 *
 * Usage: wl q N alpha elo ehi nbin seed lnf_final out.txt [mask.txt]
 * Output: header, then "b e_centre ln_g visited n_meas e_mean x2_mean".
 * Deterministic given seed (xoshiro256**).
 *
 * Two bin widths (added 2026-12-09, D13 Amendment B).  If $WL_SPLIT is
 * "esplit nlow", bins 0..nlow-1 split [elo, esplit) evenly and bins
 * nlow..nbin-1 split [esplit, ehi) evenly.  Unset, the bins are uniform and the
 * arithmetic is exactly as before (output byte-identical).
 *
 * Checkpointing (added 2026-12-09, D13 Amendment A).  If $WL_CKPT names a
 * file, the full state is written there every $WL_CKPT_SECS seconds (default
 * 300), atomically (write to .tmp, fsync, rename).  The state is the RNG, the
 * spins, the incrementally updated fields h and energy E (with their round-off),
 * the schedule (ln f, phase, trial and loop counters, accepted moves) and every
 * per-bin array.  If the file exists at start the run resumes from it, so an
 * interrupted-and-resumed run gives output byte-identical to an uninterrupted
 * one.  Checkpoints are taken only at loop-iteration boundaries and read the
 * state without changing it or drawing random numbers, so a run with
 * checkpointing follows the same trajectory as one without.  The clock is read
 * every 2^$WL_CKPT_TICK trials (default 24; the test uses a smaller value to
 * catch the short initial phase).  A checkpoint whose
 * parameters differ from the command line is refused (exit 5).  The checkpoint
 * is deleted once the output is written.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

static uint64_t s[4];
static inline uint64_t rotl(const uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t next(void) {
    const uint64_t r = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return r;
}
static inline double unif(void) { return (next() >> 11) * 0x1.0p-53; }
static inline uint32_t randint(uint32_t n) { return (uint32_t)(((next() >> 32) * (uint64_t)n) >> 32); }
static void seed_rng(uint64_t seed) {
    for (int i = 0; i < 4; i++) {           /* splitmix64 */
        uint64_t z = (seed += 0x9e3779b97f4a7c15ULL);
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        s[i] = z ^ (z >> 31);
    }
}

static int N, q;
static double *Jd;          /* Jd[N + r] = J(r mod N) for r in [-N, N) */
static double *h;           /* h[c * N + i] */
static unsigned char *sp;
static long *cnt;           /* colour counts n_c */
static long S2;             /* sum_c n_c^2 */

static double rebuild(void) {
    memset(h, 0, sizeof(double) * (size_t)q * N);
    for (int j = 0; j < N; j++) {
        double *hr = h + (size_t)sp[j] * N;
        const double *Jj = Jd + N - j;           /* Jj[i] = J(i - j) */
        for (int i = 0; i < N; i++) hr[i] += Jj[i];
    }
    double E = 0;
    for (int i = 0; i < N; i++) E -= 0.5 * h[(size_t)sp[i] * N + i];
    return E;
}

static inline void apply(int k, int a, int b) {
    double *ha = h + (size_t)a * N, *hb = h + (size_t)b * N;
    const double *Jk = Jd + N - k;
    for (int j = 0; j < N; j++) { ha[j] -= Jk[j]; hb[j] += Jk[j]; }
    S2 += 2 * (cnt[b] - cnt[a]) + 2;
    cnt[a]--; cnt[b]++;
    sp[k] = (unsigned char)b;
}

/* ---- checkpoint I/O ---------------------------------------------------- */
static const char CK_MAGIC[8] = {'W', 'L', 'C', 'K', '0', '0', '0', '2'};
struct ckhdr { char magic[8]; int q, N, nbin, nexp; double alpha, elo, ehi, lnf_final; uint64_t seed;
               double esplit; int nlow, pad; };

/* ---- binning ------------------------------------------------------------ */
static double B_elo, B_de, B_esplit, B_de1, B_de2;
static int B_nbin, B_nlow, B_split;
static inline int binof(double E) {
    int b;
    if (!B_split) { b = (int)((E / N - B_elo) / B_de); if (b >= B_nbin) b = B_nbin - 1; return b; }
    double e = E / N;
    if (e < B_esplit) { b = (int)((e - B_elo) / B_de1); if (b >= B_nlow) b = B_nlow - 1; }
    else { b = B_nlow + (int)((e - B_esplit) / B_de2); if (b >= B_nbin) b = B_nbin - 1; }
    return b;
}
static inline double centre(int j) {
    if (!B_split) return B_elo + (j + 0.5) * B_de;
    return j < B_nlow ? B_elo + (j + 0.5) * B_de1 : B_esplit + (j - B_nlow + 0.5) * B_de2;
}
struct ckstate {
    double *E, *lnf; long *acc, *it; int *one_over_t; long double *trials;
    double *g, *msum_e, *msum_x2; long *H, *mcount; unsigned char *vis; int nbin;
};
static int io(FILE *f, int w, void *p, size_t n) { return (w ? fwrite(p, 1, n, f) : fread(p, 1, n, f)) == n; }
static int ck_body(FILE *f, int w, struct ckstate *x) {
    int ok = 1; size_t nb = (size_t)x->nbin;
    ok = ok && io(f, w, s, sizeof s);
    ok = ok && io(f, w, sp, (size_t)N);
    ok = ok && io(f, w, h, sizeof(double) * (size_t)q * N);
    ok = ok && io(f, w, x->E, sizeof *x->E) && io(f, w, x->lnf, sizeof *x->lnf);
    ok = ok && io(f, w, x->acc, sizeof *x->acc) && io(f, w, x->it, sizeof *x->it);
    ok = ok && io(f, w, x->one_over_t, sizeof *x->one_over_t) && io(f, w, x->trials, sizeof *x->trials);
    ok = ok && io(f, w, x->g, sizeof(double) * nb) && io(f, w, x->H, sizeof(long) * nb);
    ok = ok && io(f, w, x->vis, nb) && io(f, w, x->msum_e, sizeof(double) * nb);
    ok = ok && io(f, w, x->msum_x2, sizeof(double) * nb) && io(f, w, x->mcount, sizeof(long) * nb);
    return ok;
}
static void ck_save(const char *path, struct ckhdr *hd, struct ckstate *x) {
    char tmp[4096];
    snprintf(tmp, sizeof tmp, "%s.tmp", path);
    FILE *f = fopen(tmp, "wb");
    int ok = f != NULL;
    ok = ok && io(f, 1, hd, sizeof *hd) && ck_body(f, 1, x);
    if (f) { ok = ok && fflush(f) == 0 && fsync(fileno(f)) == 0; ok = (fclose(f) == 0) && ok; }
    if (!ok || rename(tmp, path) != 0)       /* a failed checkpoint costs progress, not correctness */
        fprintf(stderr, "warning: checkpoint write failed (%s)\n", path);
}

int main(int argc, char **argv) {
    if (argc != 10 && argc != 11) {
        fprintf(stderr, "usage: wl q N alpha elo ehi nbin seed lnf_final out [mask]\n");
        return 1;
    }
    q = atoi(argv[1]); N = atoi(argv[2]);
    double alpha = atof(argv[3]), elo = atof(argv[4]), ehi = atof(argv[5]);
    int nbin = atoi(argv[6]);
    uint64_t seed = strtoull(argv[7], 0, 10);
    double lnf_final = atof(argv[8]);
    const char *out = argv[9];
    const char *maskf = argc == 11 ? argv[10] : NULL;
    if (q < 2 || q > 255 || N < 2 || nbin < 1 || !(ehi > elo)) { fprintf(stderr, "bad args\n"); return 1; }
    seed_rng(seed);

    /* couplings */
    double *J = calloc(N, sizeof(double)), Jsum = 0;
    for (int r = 1; r < N; r++) { J[r] = pow((N / M_PI) * sin(M_PI * r / N), -alpha); Jsum += J[r]; }
    for (int r = 1; r < N; r++) J[r] /= Jsum;
    Jd = malloc(sizeof(double) * 2 * N);
    for (int r = -N; r < N; r++) Jd[N + r] = J[((r % N) + N) % N];

    h = malloc(sizeof(double) * (size_t)q * N);
    sp = malloc(N);
    cnt = calloc(q, sizeof(long));
    for (int i = 0; i < N; i++) { sp[i] = (unsigned char)randint(q); cnt[sp[i]]++; }
    S2 = 0; for (int c = 0; c < q; c++) S2 += cnt[c] * cnt[c];
    double E = rebuild();

    const double de = (ehi - elo) / nbin;
    B_elo = elo; B_de = de; B_nbin = nbin; B_split = 0;
    if (getenv("WL_SPLIT")) {
        if (sscanf(getenv("WL_SPLIT"), "%lf %d", &B_esplit, &B_nlow) != 2 || !(B_esplit > elo && B_esplit < ehi)
            || B_nlow < 1 || B_nlow >= nbin) { fprintf(stderr, "bad WL_SPLIT\n"); return 1; }
        B_split = 1; B_de1 = (B_esplit - elo) / B_nlow; B_de2 = (ehi - B_esplit) / (nbin - B_nlow);
    }
    const double Elo = elo * N, Ehi = ehi * N;

    /* expected bins */
    unsigned char *expect = malloc(nbin);
    memset(expect, 1, nbin);
    if (maskf) {
        FILE *fm = fopen(maskf, "r");
        if (!fm) { fprintf(stderr, "no mask\n"); return 1; }
        for (int b = 0; b < nbin; b++) { int v; if (fscanf(fm, "%d", &v) != 1) { fprintf(stderr, "short mask\n"); return 1; } expect[b] = (unsigned char)(v != 0); }
        fclose(fm);
    }
    int nexp = 0; for (int b = 0; b < nbin; b++) nexp += expect[b];

    /* drive into the window greedily (accept any move that does not increase
       the distance to it) */
    long long guard = 0;
    while (E < Elo || E >= Ehi) {
        int k = randint(N), a = sp[k], b = randint(q - 1); if (b >= a) b++;
        double E2 = E + h[(size_t)a * N + k] - h[(size_t)b * N + k];
        double dist = E < Elo ? Elo - E : E - Ehi;
        double dist2 = E2 < Elo ? Elo - E2 : (E2 >= Ehi ? E2 - Ehi : 0);
        if (dist2 <= dist) { apply(k, a, b); E = E2; }
        if (++guard > 4000000000LL) { fprintf(stderr, "could not enter window\n"); return 2; }
    }

    double *g = calloc(nbin, sizeof(double));
    long *H = calloc(nbin, sizeof(long));
    unsigned char *vis = calloc(nbin, 1);
    double *msum_e = calloc(nbin, sizeof(double)), *msum_x2 = calloc(nbin, sizeof(double));
    long *mcount = calloc(nbin, sizeof(long));
    double lnf = 1.0;
    int one_over_t = 0;
    long double trials = 0;
    long check = (long)nbin * 10;
    int progress = getenv("WL_PROGRESS") != NULL;
    long double maxtrials = getenv("WL_MAXTRIALS") ? strtold(getenv("WL_MAXTRIALS"), 0) : 4e11L;
    long it = 0, acc = 0;
    const double invN2 = 1.0 / ((double)N * N);

    /* checkpoint: resume if one exists (it overwrites everything set above) */
    const char *ckpath = getenv("WL_CKPT");
    long ck_secs = getenv("WL_CKPT_SECS") ? atol(getenv("WL_CKPT_SECS")) : 300;
    int ck_log2 = getenv("WL_CKPT_TICK") ? atoi(getenv("WL_CKPT_TICK")) : 24;
    if (ck_log2 < 1 || ck_log2 > 40) ck_log2 = 24;
    const unsigned long ck_mask = (1UL << ck_log2) - 1;
    struct ckhdr hd;
    memset(&hd, 0, sizeof hd);
    memcpy(hd.magic, CK_MAGIC, 8);
    hd.q = q; hd.N = N; hd.nbin = nbin; hd.nexp = nexp;
    hd.alpha = alpha; hd.elo = elo; hd.ehi = ehi; hd.lnf_final = lnf_final; hd.seed = seed;
    if (B_split) { hd.esplit = B_esplit; hd.nlow = B_nlow; }
    struct ckstate cs = {&E, &lnf, &acc, &it, &one_over_t, &trials, g, msum_e, msum_x2, H, mcount, vis, nbin};
    if (ckpath) {
        FILE *f = fopen(ckpath, "rb");
        if (f) {
            struct ckhdr hr;
            if (!io(f, 0, &hr, sizeof hr) || memcmp(&hr, &hd, sizeof hd) != 0) {
                fprintf(stderr, "checkpoint %s does not match these arguments\n", ckpath); return 5;
            }
            if (!ck_body(f, 0, &cs) || fgetc(f) != EOF) { fprintf(stderr, "checkpoint %s is truncated or too long\n", ckpath); return 5; }
            fclose(f);
            memset(cnt, 0, sizeof(long) * q);
            for (int i = 0; i < N; i++) cnt[sp[i]]++;
            S2 = 0; for (int c = 0; c < q; c++) S2 += cnt[c] * cnt[c];
            fprintf(stderr, "resumed from %s at trials=%.6Le lnf=%.3e phase=%s\n", ckpath, trials, lnf,
                    one_over_t ? "1/t" : "initial");
        }
    }
    time_t ck_last = time(NULL);
    unsigned long ck_tick = 0;
    for (;;) {
        int k = randint(N), a = sp[k], b = randint(q - 1); if (b >= a) b++;
        double E2 = E + h[(size_t)a * N + k] - h[(size_t)b * N + k];
        int bo = binof(E);
        if (E2 >= Elo && E2 < Ehi) {
            int bn = binof(E2);
            double dg = g[bo] - g[bn];
            if (dg >= 0 || unif() < exp(dg)) {
                apply(k, a, b); E = E2; bo = bn;
                if ((++acc & ((1L << 20) - 1)) == 0) {
                    double Er = rebuild();
                    if (fabs(Er - E) > 1e-6 * (1 + fabs(E))) { fprintf(stderr, "drift %.3e\n", Er - E); return 4; }
                    /* a state sitting on a window edge can round to either side;
                       keep the incremental value then (the state is unchanged) */
                    if (Er >= Elo && Er < Ehi) E = Er;
                    bo = binof(E);
                }
            }
        }
        g[bo] += lnf; H[bo]++; vis[bo] = 1;
        if (lnf < 1e-4) { msum_e[bo] += E / N; msum_x2[bo] += (double)S2 * invN2; mcount[bo]++; }
        trials += 1;
        if (one_over_t) {
            if ((++it & 0xFFFF) == 0) {
                lnf = (double)nexp / (double)trials;
                if (lnf < lnf_final) break;
            }
        } else if (++it % check == 0) {
            int nv = 0, nvis = 0; long hmin = -1;
            for (int j = 0; j < nbin; j++) {
                nvis += vis[j];
                if (expect[j]) { if (H[j] > 0) nv++; if (hmin < 0 || H[j] < hmin) hmin = H[j]; }
            }
            if (trials > maxtrials) {  /* a wrong expected-bin set must fail loudly, not hang */
                fprintf(stderr, "abort: initial phase did not finish (%d of %d expected bins hit this stage; %d ever)\n",
                        nv, nexp, nvis);
                fprintf(stderr, "never visited (bin: e_centre):");
                for (int j = 0, shown = 0; j < nbin && shown < 40; j++)
                    if (expect[j] && !vis[j]) { fprintf(stderr, " %d:%.5f", j, centre(j)); shown++; }
                fprintf(stderr, "\n");
                return 3;
            }
            if (hmin > 0 && nv == nexp) {
                if (progress) fprintf(stderr, "lnf=%.3e trials=%.3Le\n", lnf, trials);
                lnf *= 0.5;
                memset(H, 0, sizeof(long) * nbin);
                if (lnf < (double)nexp / (double)trials) { one_over_t = 1; lnf = (double)nexp / (double)trials; }
            }
        }
        /* end of an iteration: the only place a checkpoint is taken */
        if (ckpath && (++ck_tick & ck_mask) == 0 && time(NULL) - ck_last >= ck_secs) {
            ck_save(ckpath, &hd, &cs);
            ck_last = time(NULL);
        }
    }
    FILE *fo = fopen(out, "w");
    fprintf(fo, "# q=%d N=%d alpha=%.6g elo=%.8g ehi=%.8g nbin=%d seed=%llu lnf_final=%g trials=%.6Le accepted=%ld\n",
            q, N, alpha, elo, ehi, nbin, (unsigned long long)seed, lnf_final, trials, acc);
    if (B_split) fprintf(fo, "# split esplit=%.10g nlow=%d de_low=%.10g de_high=%.10g\n", B_esplit, B_nlow, B_de1, B_de2);
    for (int j = 0; j < nbin; j++)
        fprintf(fo, "%d %.10f %.10f %d %ld %.10f %.10f\n", j, centre(j),
                vis[j] ? g[j] : NAN, vis[j], mcount[j],
                mcount[j] ? msum_e[j] / mcount[j] : NAN, mcount[j] ? msum_x2[j] / mcount[j] : NAN);
    if (fclose(fo) != 0) { fprintf(stderr, "could not write %s\n", out); return 6; }
    if (ckpath) remove(ckpath);
    return 0;
}
