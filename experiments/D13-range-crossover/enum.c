/*
 * enum.c -- exact binned density of states for the q-state Potts ring with
 * Kac-normalized chord-distance couplings J(r) ~ d(r)^-alpha (the model of
 * wl.c, same coupling table, same bins).  Odometer over all q^N states; each
 * digit change updates local fields in O(N).  Code check only.
 *
 * Usage: enum q N alpha elo ehi nbin out.txt
 * Output: "b e_centre ln_count count" per bin (ln_count = -inf if empty);
 *         states outside [elo, ehi) are not counted.
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 8) { fprintf(stderr, "usage: enum q N alpha elo ehi nbin out\n"); return 1; }
    int q = atoi(argv[1]), N = atoi(argv[2]);
    double alpha = atof(argv[3]), elo = atof(argv[4]), ehi = atof(argv[5]);
    int nbin = atoi(argv[6]);
    double *J = calloc(N, sizeof(double)), Jsum = 0;
    for (int r = 1; r < N; r++) { J[r] = pow((N / M_PI) * sin(M_PI * r / N), -alpha); Jsum += J[r]; }
    for (int r = 1; r < N; r++) J[r] /= Jsum;
    double *h = calloc((size_t)q * N, sizeof(double));
    int *sp = calloc(N, sizeof(int));
    for (int j = 0; j < N; j++) for (int i = 0; i < N; i++) h[i] += J[((i - j) % N + N) % N];
    double E = 0; for (int i = 0; i < N; i++) E -= 0.5 * h[i];
    double de = (ehi - elo) / nbin;
    double *count = calloc(nbin, sizeof(double));
    long long nstates = 1; for (int i = 0; i < N; i++) nstates *= q;
    for (long long t = 0; t < nstates; t++) {
        double e = E / N;
        if (e >= elo && e < ehi) { int b = (int)((e - elo) / de); if (b >= nbin) b = nbin - 1; count[b] += 1; }
        /* odometer increment: digit k goes a -> a+1 (mod q), with carry */
        for (int k = 0; k < N; k++) {
            int a = sp[k], b = (a + 1) % q;
            E += h[(size_t)a * N + k] - h[(size_t)b * N + k];
            for (int j = 0; j < N; j++) { double v = J[((j - k) % N + N) % N]; h[(size_t)a * N + j] -= v; h[(size_t)b * N + j] += v; }
            sp[k] = b;
            if (b != 0) break;
        }
    }
    FILE *fo = fopen(argv[7], "w");
    fprintf(fo, "# q=%d N=%d alpha=%.6g elo=%.8g ehi=%.8g nbin=%d states=%lld\n", q, N, alpha, elo, ehi, nbin, nstates);
    for (int b = 0; b < nbin; b++)
        fprintf(fo, "%d %.10f %.10f %.0f\n", b, elo + (b + 0.5) * de, count[b] > 0 ? log(count[b]) : -INFINITY, count[b]);
    fclose(fo);
    return 0;
}
