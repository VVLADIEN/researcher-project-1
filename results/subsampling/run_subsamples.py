"""Запуск неизменённой src/impedance_fit.py на подвыборках частот (файлы передаются через --data)."""
import argparse, csv, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
KEYS = ["R_C_Ohm", "Q_uF_s_alpha_minus_1", "alpha", "R_A_Ohm", "R_ct_Ohm", "C_A_uF", "C_eff_uF"]
# Границы поиска из impedance_fit.py в единицах metrics.json
BOUNDS = dict(R_C_Ohm=(1, 1e3), Q_uF_s_alpha_minus_1=(1e-2, 1e5), alpha=(0.5, 1.0), R_A_Ohm=(0.1, 1e3),
              R_ct_Ohm=(0.1, 1e4), C_A_uF=(0.1, 1e5))

ap = argparse.ArgumentParser()
ap.add_argument("--full", action="store_true", help="все 40 частот, зёрна стартовых точек 1, 2, 3")
ap.add_argument("--m", type=int); ap.add_argument("--n", type=int, default=200)
ap.add_argument("--seed", type=int); ap.add_argument("--workers", type=int, default=12)
a = ap.parse_args()

src = (ROOT / "data" / "impedance_435.csv").read_text(encoding="utf-8").splitlines()
head, rows = src[0], [r for r in src[1:] if r.strip()]

def run(tag, data, seed):
    out = ROOT / "results" / tag / "metrics.json"
    if not out.exists():
        r = subprocess.run([sys.executable, str(ROOT / "src" / "impedance_fit.py"), "--data", str(data),
                            "--extra-windows=", "--no-plots", "--seed", str(seed), "--tag", tag],
                           cwd=ROOT, capture_output=True)
        if r.returncode:
            return None, r.stderr.decode("utf-8", "replace")
    return json.loads(out.read_text(encoding="utf-8")), ""

if a.full:
    name, jobs = "full", [("subsampling/full/seed%d" % s, ROOT / "data" / "impedance_435.csv", s) for s in (1, 2, 3)]
else:
    name = "m%d" % a.m
    rng = np.random.default_rng(a.seed)
    ddir = HERE / name / "data"; ddir.mkdir(parents=True, exist_ok=True)
    jobs = []
    for i in range(a.n):
        idx = np.sort(rng.choice(len(rows), a.m, replace=False))
        p = ddir / ("s%03d.csv" % i)
        p.write_text("\n".join([head] + [rows[j] for j in idx]) + "\n", encoding="utf-8")
        jobs.append(("subsampling/%s/runs/s%03d" % (name, i), p, 1))

(HERE / name).mkdir(parents=True, exist_ok=True)
log = open(HERE / "progress.log", "a", encoding="utf-8")
failed, table = [], []
with ThreadPoolExecutor(a.workers) as ex:
    for k, (job, (m, err)) in enumerate(zip(jobs, ex.map(lambda j: run(*j), jobs)), 1):
        if m is None:
            failed.append(job[0]); print("FAILED", job[0], err[-500:]); continue
        p = m["params"]
        at = [q for q, (lo, hi) in BOUNDS.items() if p[q] <= lo * 1.001 or p[q] >= hi * 0.999]
        table.append([job[0].split("/")[-1], m["n_points_per_curve"]] + [p[q] for q in KEYS]
                     + [m["rms_percent"], "+".join(at)])
        if k % 25 == 0 or k == len(jobs):
            log.write("%s: %d из %d подгонок, ошибок запуска %d\n" % (name, k, len(jobs), len(failed))); log.flush()
with open(HERE / name / "params.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["sample", "n_points"] + KEYS + ["rms_percent", "at_bound"]); w.writerows(table)
print(name, "подгонок:", len(table), "ошибок запуска:", len(failed))
sys.exit(bool(failed))
