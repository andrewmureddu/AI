"""
Checkpoint test for wl.c (D13 Amendment A, 2026-12-09).

Claims checked, each as a byte-for-byte comparison of the output file:
  T1  the checkpointing build, with checkpointing off, reproduces the build
      that produced the first production files (pass its path as argv[1];
      skipped if not given);
  T2  checkpointing on (the clock read every 2^24 trials, a checkpoint each
      time), never interrupted, changes nothing;
  T3  a run killed with SIGKILL many times and resumed each time from its
      checkpoint, with resumes in both schedule phases (initial halving and
      1/t), gives the same output as an uninterrupted run;
  T4  a checkpoint written for other arguments is refused (exit 5).

Case: system C (q=20, alpha=1.5) at N=256 with its production window from
run.py, but seed 7, which is not a production seed.  No defect is computed:
output files are compared, never analysed.
Run: python3 test_checkpoint.py [path/to/old/wl]   (~2 min)
"""
import filecmp
import importlib.util
import json
import os
import signal
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("run", os.path.join(HERE, "run.py"))
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)

WL = os.path.join(HERE, "wl")
SD = run.SYSTEMS["C"]
N, SEED = 256, 7                       # seed 7 is not a production seed
lo, hi, nbin = run.window(SD, N)
ARGS = [str(SD["q"]), str(N), str(SD["alpha"]), repr(lo), repr(hi), str(nbin), str(SEED), str(run.LNF_FINAL)]


def wl(out, env_extra=None, binary=WL):
    env = dict(os.environ, **(env_extra or {}))
    t0 = time.time()
    r = subprocess.run([binary] + ARGS + [out], env=env, capture_output=True, text=True)
    return r, time.time() - t0


def main():
    tmp = tempfile.mkdtemp(prefix="wlck_")
    res = {"case": dict(system="C", N=N, seed=SEED, window=[lo, hi], nbin=nbin)}
    ref = os.path.join(tmp, "ref.txt")
    r, dt = wl(ref)
    assert r.returncode == 0, r.stderr
    res["reference_seconds"] = round(dt, 1)

    if len(sys.argv) > 1:
        old = os.path.join(tmp, "old.txt")
        r, _ = wl(old, binary=sys.argv[1])
        assert r.returncode == 0, r.stderr
        res["T1_old_build_identical"] = filecmp.cmp(ref, old, shallow=False)

    ck = os.path.join(tmp, "t2.ckpt")
    out2 = os.path.join(tmp, "t2.txt")
    r, _ = wl(out2, {"WL_CKPT": ck, "WL_CKPT_SECS": "0"})
    assert r.returncode == 0, r.stderr
    res["T2_checkpointing_on_identical"] = filecmp.cmp(ref, out2, shallow=False)
    res["T2_checkpoint_removed_after_success"] = not os.path.exists(ck)

    # T3: kill with SIGKILL repeatedly, resume each time.  Clock read every
    # 2^18 trials so that early kills land inside the short initial phase too.
    ck = os.path.join(tmp, "t3.ckpt")
    out3 = os.path.join(tmp, "t3.txt")
    env = dict(os.environ, WL_CKPT=ck, WL_CKPT_SECS="0", WL_CKPT_TICK="18")
    resumes, kills, finished = [], 0, False
    for seg in [0.15, 0.15, 0.2, 0.3, 0.5] + [0.12 * res["reference_seconds"]] * 12:
        p = subprocess.Popen([WL] + ARGS + [out3], env=env, stderr=subprocess.PIPE, text=True)
        try:
            p.wait(timeout=seg)
            finished = True
        except subprocess.TimeoutExpired:
            p.send_signal(signal.SIGKILL)
            kills += 1
        err = p.communicate()[1]
        resumes += [ln for ln in err.splitlines() if ln.startswith("resumed")]
        if finished:
            assert p.returncode == 0, err
            break
    if not finished:
        r = subprocess.run([WL] + ARGS + [out3], env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        resumes += [ln for ln in r.stderr.splitlines() if ln.startswith("resumed")]
    phases = [ln.split("phase=")[1] for ln in resumes]
    res["T3_kills"] = kills
    res["T3_resume_points"] = [ln.split(" at ")[1] for ln in resumes]
    res["T3_resumed_in_initial_phase"] = phases.count("initial")
    res["T3_resumed_in_1_over_t_phase"] = phases.count("1/t")
    res["T3_killed_and_resumed_identical"] = filecmp.cmp(ref, out3, shallow=False)

    # T4: a checkpoint from different arguments must be refused
    ck4 = os.path.join(tmp, "t4.ckpt")
    p = subprocess.Popen([WL] + ARGS + [os.path.join(tmp, "x.txt")],
                         env=dict(os.environ, WL_CKPT=ck4, WL_CKPT_SECS="0"))
    while not os.path.exists(ck4):
        time.sleep(0.1)
    p.kill(); p.wait()
    args_other = ARGS.copy(); args_other[6] = str(SEED + 1)
    r = subprocess.run([WL] + args_other + [os.path.join(tmp, "y.txt")],
                       env=dict(os.environ, WL_CKPT=ck4), capture_output=True, text=True)
    res["T4_mismatch_refused"] = r.returncode == 5

    checks = [k for k in res if k.startswith("T") and isinstance(res[k], bool)]
    res["all_pass"] = (all(res[k] for k in checks) and res["T3_resumed_in_initial_phase"] >= 1
                       and res["T3_resumed_in_1_over_t_phase"] >= 1)
    print(json.dumps(res, indent=1))
    with open(os.path.join(HERE, "test_checkpoint.json"), "w") as f:
        json.dump(res, f, indent=1)
    sys.exit(0 if res["all_pass"] else 1)


if __name__ == "__main__":
    main()
