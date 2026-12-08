"""Сводка по подвыборкам: U, W, корреляции, выводы по правилу §2 отчёта, графики. Подгонок не выполняет."""
import csv, json
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

H = Path(__file__).resolve().parent
P = ["R_C_Ohm", "Q_uF_s_alpha_minus_1", "alpha", "R_A_Ohm", "R_ct_Ohm", "C_A_uF"]
K = P + ["C_eff_uF"]
NAME = dict(zip(K, ["R_c", "Q", "α", "R_a", "R_ct", "C_A", "C_eff"]))
LIM = lambda k, t: 0.3 * t if k == "alpha" else t      # порог 10 % <-> 0,03 для alpha

def load(name):
    f = H / name / "params.csv"
    return list(csv.DictReader(open(f, encoding="utf-8"))) if f.exists() else None

full = load("full"); base = {k: float(full[0][k]) for k in K}
div = {k: 1.0 if k == "alpha" else base[k] for k in K}
win = json.loads((H.parent / "free" / "metrics.json").read_text(encoding="utf-8"))["windows"]
out = dict(base=base, start_spread={k: (max(float(r[k]) for r in full) - min(float(r[k]) for r in full)) / base[k] for k in K},
           W={k: (max(w[k] for w in win) - min(w[k] for w in win)) / 2 / div[k] for k in K}, exp={})
X = {}
for name, m in (("m20", 20), ("m30", 30)):
    rows = load(name)
    if not rows: continue
    x = X[name] = {k: np.array([float(r[k]) for r in rows]) for k in K}
    q = {k: np.percentile(x[k], [2.5, 50, 97.5]) for k in K}
    s = np.sqrt(m / (40 - m))
    L = np.array([x[k] if k == "alpha" else np.log(x[k]) for k in P])
    r, rs = np.corrcoef(L), spearmanr(L.T).statistic
    out["exp"][name] = dict(
        n=len(rows), scale=s, pct={k: q[k].tolist() for k in K},
        U_raw={k: (q[k][2] - q[k][0]) / 2 / div[k] for k in K},
        U={k: s * (q[k][2] - q[k][0]) / 2 / div[k] for k in K},
        sd_scaled={k: s * x[k].std(ddof=1) / div[k] for k in K},
        rms=[float(f([float(a["rms_percent"]) for a in rows])) for f in (min, np.median, max)],
        at_bound={k: sum(k in a["at_bound"].split("+") for a in rows) for k in P},
        pearson={NAME[P[i]] + "–" + NAME[P[j]]: float(r[i, j]) for i, j in combinations(range(6), 2)},
        spearman={NAME[P[i]] + "–" + NAME[P[j]]: float(rs[i, j]) for i, j in combinations(range(6), 2)})
E = out["exp"]
if "m30" in E:
    def verdict(k, t):
        lim = LIM(k, t)
        if E["m20"]["U"][k] > lim or out["W"][k] > lim: return "не определяется надёжно"
        return "вывод не определён" if E["m30"]["U"][k] > lim else "определяется надёжно"
    out["verdict"] = {str(t): {k: verdict(k, t) for k in P} for t in (0.05, 0.10, 0.20)}
    out["strong_pairs"] = [p for p in E["m20"]["pearson"] if min(abs(E[e]["pearson"][p]) for e in E) >= 0.9]
out["W_gt_U20"] = [NAME[k] for k in P if out["W"][k] > E["m20"]["U"][k]]
(H / "summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

pl = H / "plots"; pl.mkdir(exist_ok=True)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw=dict(width_ratios=[6, 1.3]))
for ax, ks in ((axs[0], [k for k in K if k != "alpha"]), (axs[1], ["alpha"])):
    for i, k in enumerate(ks):
        f = (lambda v: v) if k == "alpha" else (lambda v: np.asarray(v) / base[k])
        for (e, x), dx, c in zip(X.items(), (-0.2, 0.0), ("#2a78b5", "#e08a1e")):
            lo, md, hi = f(np.percentile(x[k], [2.5, 50, 97.5]))
            ax.errorbar(i + dx, md, [[md - lo], [hi - md]], fmt="o", color=c, capsize=4, ms=4,
                        label="подвыборки по %s частот: медиана и 95 %%" % e[1:] if i == 0 else None)
        ax.plot([i + 0.22] * 6, f([w[k] for w in win]), "kx", ms=6, label="шесть окон частот" if i == 0 else None)
    c0 = base["alpha"] if ks == ["alpha"] else 1; t = 0.03 if ks == ["alpha"] else 0.1
    ax.axhspan(c0 - t, c0 + t, color="0.85", zorder=0, label="порог ±10 % (для α ±0,03)")
    ax.set_xticks(range(len(ks)), [NAME[k] for k in ks]); ax.set_xlim(-0.6, len(ks) - 0.4); ax.grid(axis="y", alpha=0.3)
axs[0].set_yscale("log"); axs[0].set_yticks([0.3, 0.5, 0.7, 1, 1.5, 2, 3], ["0,3", "0,5", "0,7", "1", "1,5", "2", "3"]); axs[0].minorticks_off()
axs[0].set_ylabel("значение / значение по всем 40 частотам"); axs[1].set_ylabel("показатель α")
axs[0].legend(loc="upper left", fontsize=8); fig.suptitle("Разброс параметров: подвыборки частот и окна частот")
fig.tight_layout(); fig.savefig(pl / "spread.png", dpi=150); plt.close(fig)

fig, axs = plt.subplots(1, len(E), figsize=(5.2 * len(E), 4.8), squeeze=False)
for ax, e in zip(axs[0], E):
    R = np.eye(6)
    for (i, j) in combinations(range(6), 2): R[i, j] = R[j, i] = E[e]["pearson"][NAME[P[i]] + "–" + NAME[P[j]]]
    im = ax.imshow(R, cmap="RdBu_r", vmin=-1, vmax=1)
    for i in range(6):
        for j in range(6):
            ax.text(j, i, ("%.2f" % R[i, j]).replace(".", ",").replace("-", "−"), ha="center", va="center", fontsize=9,
                    color="w" if abs(R[i, j]) > 0.65 else "k", weight="bold" if i != j and abs(R[i, j]) >= 0.9 else None)
    lab = [NAME[k] if k == "alpha" else "ln " + NAME[k] for k in P]
    ax.set_xticks(range(6), lab); ax.set_yticks(range(6), lab); ax.set_title("Подвыборки по %s частот" % e[1:])
fig.colorbar(im, ax=axs[0].tolist(), shrink=0.8, label="коэффициент корреляции Пирсона r")
fig.savefig(pl / "corr.png", dpi=150, bbox_inches="tight"); plt.close(fig)

fig, axs = plt.subplots(1, 2, figsize=(10, 4.4)); x = X["m20"]
for ax, a, b, la, lb in ((axs[0], "alpha", "Q_uF_s_alpha_minus_1", "показатель α", "Q, мкФ·с^(α−1)"),
                         (axs[1], "R_A_Ohm", "C_A_uF", "R_a, Ом", "C_A, мкФ")):
    ax.plot(x[a], x[b], "o", ms=4, alpha=0.5, color="#2a78b5", label="подвыборки по 20 частот")
    ax.plot([w[a] for w in win], [w[b] for w in win], "kx", ms=7, label="шесть окон частот")
    ax.plot(base[a], base[b], "r*", ms=12, label="все 40 частот")
    ax.set_yscale("log"); ax.set_xlabel(la); ax.set_ylabel(lb); ax.grid(alpha=0.3, which="both"); ax.legend(fontsize=8)
    ax.yaxis.set_major_formatter(matplotlib.ticker.ScalarFormatter()); ax.yaxis.set_minor_formatter(matplotlib.ticker.ScalarFormatter())
    ax.tick_params(axis="y", which="minor", labelsize=7)
fig.suptitle("Пары параметров в подгонках по подвыборкам и окнам"); fig.tight_layout(); fig.savefig(pl / "pairs.png", dpi=150); plt.close(fig)

for k in K:
    print(NAME[k], "база %.4g" % base[k], "W %.4f" % out["W"][k], *["%s: U %.4f (без множителя %.4f) 95%% %.4g–%.4g граница %s" % (
        e, E[e]["U"][k], E[e]["U_raw"][k], E[e]["pct"][k][0], E[e]["pct"][k][2], E[e]["at_bound"].get(k)) for e in E])
for p in E["m20"]["pearson"]: print(p, *["%s r=%.3f rs=%.3f" % (e, E[e]["pearson"][p], E[e]["spearman"][p]) for e in E])
print("rms", {e: E[e]["rms"] for e in E}); print("старты", max(out["start_spread"].values()))
print("W>U20:", out["W_gt_U20"]); print(out.get("verdict")); print("сильные пары:", out.get("strong_pairs"))
