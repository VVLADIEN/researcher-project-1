"""Подгонка схемы замещения «звезда с CPE» под измеренные импедансы датчика №435.

Запуск из корня проекта:
    python src/impedance_fit.py                     # основной прогон: все окна, сравнение с alpha = 1, графики
    python src/impedance_fit.py --window 24 300     # основное окно 24–300 Гц
    python src/impedance_fit.py --alpha-fixed 1     # звезда с идеальными ёмкостями в основном окне
    python src/impedance_fit.py --tag test1         # результаты в results/test1/

Результаты записываются в results/<tag>/:
    summary.txt    — то же, что печатается в консоль;
    metrics.json   — параметры, ошибки, множитель T, таблица окон, сравнение с alpha = 1;
    fit.png, residuals.png, T_afc.png — графики (если не задан --no-plots).
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parent.parent

# Консоль Windows и вывод агента в файл могут быть не в UTF-8: без этого печать «°» и «−» падает.
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

# ---------------------------------------------------------------- 0. Параметры запуска
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--data", default=str(ROOT / "data" / "impedance_435.csv"),
                help="CSV со столбцами f_Hz, Z_K2_abs_Ohm, Z_A1_abs_Ohm")
ap.add_argument("--window", nargs=2, type=float, default=(24, 540), metavar=("F_LO", "F_HI"),
                help="основное окно частот подгонки, Гц (по умолчанию 24 540)")
ap.add_argument("--extra-windows", default="24-150,24-300,60-540,100-540,150-540",
                help="дополнительные окна для проверки устойчивости, через запятую; пустая строка — без них")
ap.add_argument("--alpha-fixed", type=float, default=None,
                help="зафиксировать показатель alpha (1 — идеальная ёмкость двойного слоя катода)")
ap.add_argument("--n-start", type=int, default=30, help="число стартовых точек подгонки")
ap.add_argument("--seed", type=int, default=1, help="зерно генератора стартовых точек")
ap.add_argument("--f-mark", default="50,117,300", help="частоты, Гц, для которых печатается множитель T")
ap.add_argument("--tag", default="main", help="имя подпапки в results/")
ap.add_argument("--no-plots", action="store_true", help="не строить графики")
args = ap.parse_args()

OUT = ROOT / "results" / args.tag
OUT.mkdir(parents=True, exist_ok=True)
F_MARK = [float(s) for s in args.f_mark.split(",") if s.strip()]
F_PLOT = np.logspace(1, np.log10(600), 400)   # частоты для графика АЧХ, Гц

lines = []
def say(s=""):
    print(s)
    lines.append(s)

# ---------------------------------------------------------------- 1. Данные
# Оцифровка Рис. 5 отчёта по датчику №435: частота f [Гц] и модули импедансов [Ом].
raw = np.genfromtxt(args.data, delimiter=",", names=True)
f_data = np.asarray(raw["f_Hz"], float)
ZK2_data = np.asarray(raw["Z_K2_abs_Ohm"], float)   # красная кривая: |Z_K2|
ZA1_data = np.asarray(raw["Z_A1_abs_Ohm"], float)   # синяя кривая: |Z_A1|

# Окна по частоте: первое основное, остальные показывают, насколько результат зависит от диапазона.
WINDOWS = [tuple(args.window)]
for s in args.extra_windows.split(","):
    if s.strip():
        lo, hi = s.split("-")
        WINDOWS.append((float(lo), float(hi)))

# ---------------------------------------------------------------- 2. Модель
def branches(p, w):
    """Ветви звезды. p = [R_C, Q, alpha, R_A, R_ct, C_A]. Возвращает Z_1, Z_d, Z_A (комплексные)."""
    R_C, Q, alpha, R_A, R_ct, C_A = p
    s = 1j * w
    Z_d = 1.0 / (Q * s**alpha)                    # CPE двойного слоя катода
    Z_1 = R_C + Z_d                               # ветвь катода
    Z_A = R_A + 1.0 / (1.0 / R_ct + s * C_A)      # ветвь анода
    return Z_1, Z_d, Z_A

def measured(p, w):
    """Измеряемые импедансы звезды Z_K2, Z_A1 (комплексные)."""
    Z_1, _, Z_A = branches(p, w)
    return 2 * Z_1 + Z_1**2 / Z_A, Z_1 + 2 * Z_A

def ratio(p, w):
    """Множитель T = J_out / (J_C1 - J_C2) = 1 / (1 + R_C Q (i w)^alpha)."""
    R_C, Q, alpha = p[0], p[1], p[2]
    return 1.0 / (1.0 + R_C * Q * (1j * w)**alpha)

# Пять параметров подгоняются в логарифмах, показатель alpha — напрямую.
# Порядок: R_C, Q, alpha, R_A, R_ct, C_A.  При alpha = 1 CPE превращается в идеальную ёмкость C_d = Q.
X0 = np.r_[np.log([55, 4e-5]), 0.9, np.log([45, 30, 1e-4])]
LO = np.r_[np.log([1, 1e-8]), 0.5, np.log([0.1, 0.1, 1e-7])]
HI = np.r_[np.log([1e3, 1e-1]), 1.0, np.log([1e3, 1e4, 1e-1])]

def decode(x):
    p = np.exp(x)
    p[2] = x[2]
    return p

def fit(f_lo, f_hi, alpha_fixed=None, n_start=args.n_start, seed=args.seed):
    """Подгонка красной и синей кривых вместе в окне [f_lo, f_hi] по логарифму модуля.
    alpha_fixed = 1 даёт звезду с идеальными ёмкостями."""
    m = (f_data >= f_lo) & (f_data <= f_hi)
    w = 2 * np.pi * f_data[m]
    lo, hi = LO.copy(), HI.copy()
    if alpha_fixed is not None:
        lo[2], hi[2] = alpha_fixed - 1e-9, alpha_fixed
    def resid(x):
        ZK2, ZA1 = measured(decode(x), w)
        return np.r_[np.log(np.abs(ZK2) / ZK2_data[m]), np.log(np.abs(ZA1) / ZA1_data[m])]
    rng = np.random.default_rng(seed)
    best = None
    for k in range(n_start):
        x0 = X0 + (0 if k == 0 else rng.normal(0, 0.6, len(X0)))
        x0 = np.clip(x0, lo + 1e-10, hi - 1e-10)
        try:
            sol = least_squares(resid, x0, bounds=(lo, hi), max_nfev=5000,
                                xtol=1e-13, ftol=1e-13, gtol=1e-13)
        except Exception:
            continue
        if best is None or sol.cost < best.cost:
            best = sol
    n = int(m.sum())
    r = best.fun
    return dict(p=decode(best.x), win=(f_lo, f_hi), n=n,
                rms=np.sqrt(np.mean(r**2)),               # ошибка по двум кривым вместе
                rms_K2=np.sqrt(np.mean(r[:n]**2)),        # ошибка по красной кривой
                rms_A1=np.sqrt(np.mean(r[n:]**2)),        # ошибка по синей кривой
                rss=float(np.sum(r**2)))

def C_eff_of(p):
    """Эффективная ёмкость по формуле Брага: C_eff = Q^(1/alpha) R_C^((1-alpha)/alpha)."""
    R_C, Q, alpha = p[0], p[1], p[2]
    return Q**(1 / alpha) * R_C**((1 - alpha) / alpha)

def params_dict(p):
    return dict(R_C_Ohm=p[0], Q_uF_s_alpha_minus_1=p[1] * 1e6, alpha=p[2], R_A_Ohm=p[3],
                R_ct_Ohm=p[4], C_A_uF=p[5] * 1e6, C_eff_uF=C_eff_of(p) * 1e6,
                R_C_times_C_eff_ms=p[0] * C_eff_of(p) * 1e3)

fits = [fit(lo, hi, alpha_fixed=args.alpha_fixed) for lo, hi in WINDOWS]
main = fits[0]
w_data = 2 * np.pi * f_data

# ---------------------------------------------------------------- 3. Результаты
R_C, Q, alpha, R_A, R_ct, C_A = main["p"]
model_name = "Звезда с CPE" if args.alpha_fixed is None else "Звезда с alpha = %g" % args.alpha_fixed
say("%s, подгонка под красную и синюю кривые, %g–%g Гц (%d точек на кривую)"
    % ((model_name,) + main["win"] + (main["n"],)))
say("  ветвь катода: R_C = %.1f Ом, Q = %.1f мкФ*с^(alpha-1), alpha = %.3f" % (R_C, Q * 1e6, alpha))
say("  ветвь анода:  R_A = %.1f Ом, R_ct = %.1f Ом, C_A = %.0f мкФ" % (R_A, R_ct, C_A * 1e6))
say("  эффективная ёмкость катода C_eff = %.1f мкФ, R_C*C_eff = %.2f мс"
    % (C_eff_of(main["p"]) * 1e6, R_C * C_eff_of(main["p"]) * 1e3))
say("  ошибка: красная %.2f %%, синяя %.2f %%, обе вместе %.2f %%"
    % (100 * main["rms_K2"], 100 * main["rms_A1"], 100 * main["rms"]))

say("\nМножитель T = J_out/(J_C1 - J_C2): модуль и фаза")
T_marks = []
for f0 in F_MARK:
    T = ratio(main["p"], 2 * np.pi * f0)
    T_marks.append(dict(f_Hz=f0, abs=abs(T), phase_deg=float(np.degrees(np.angle(T)))))
    say("  %4g Гц: %.3f, %.1f°" % (f0, abs(T), np.degrees(np.angle(T))))

window_rows = []
if len(fits) > 1:
    say("\nЗависимость от окна частот")
    say("  окно, Гц      R_C     Q     alpha   C_eff   R_A    R_ct    C_A   ошибка  |T(117)|  фаза")
    for ft in fits:
        p = ft["p"]; T = ratio(p, 2 * np.pi * 117.0)
        say("  %3g–%3g    %5.1f  %5.1f  %.3f   %5.1f  %5.1f  %5.1f  %5.0f   %4.2f %%   %.3f   %5.1f°"
            % (ft["win"] + (p[0], p[1] * 1e6, p[2], C_eff_of(p) * 1e6, p[3], p[4], p[5] * 1e6,
                            100 * ft["rms"], abs(T), np.degrees(np.angle(T)))))
        window_rows.append(dict(window_Hz=list(ft["win"]), n_points=ft["n"], **params_dict(p),
                                rms_percent=100 * ft["rms"], T117_abs=abs(T),
                                T117_phase_deg=float(np.degrees(np.angle(T)))))
    vT = [abs(ratio(ft["p"], 2 * np.pi * 117.0)) for ft in fits]
    say("  разброс |T| на 117 Гц по окнам: %.3f ... %.3f" % (min(vT), max(vT)))

comparison = None
if args.alpha_fixed is None:
    ideal = fit(*WINDOWS[0], alpha_fixed=1.0)
    n2 = 2 * main["n"]
    aic = lambda ft, k: n2 * np.log(ft["rss"] / n2) + 2 * k      # критерий Акаике: меньше — лучше
    d_aic = aic(ideal, 5) - aic(main, 6)
    say("\nСравнение со звездой с идеальными ёмкостями (alpha = 1), то же окно")
    say("  идеальные ёмкости: красная %.2f %%, синяя %.2f %%, вместе %.2f %%  (5 параметров)"
        % (100 * ideal["rms_K2"], 100 * ideal["rms_A1"], 100 * ideal["rms"]))
    say("  CPE:               красная %.2f %%, синяя %.2f %%, вместе %.2f %%  (6 параметров)"
        % (100 * main["rms_K2"], 100 * main["rms_A1"], 100 * main["rms"]))
    say("  разность критерия Акаике (идеальные − CPE) = %.0f; положительная — в пользу CPE" % d_aic)
    comparison = dict(ideal_C=dict(params=params_dict(ideal["p"]), rms_K2_percent=100 * ideal["rms_K2"],
                                   rms_A1_percent=100 * ideal["rms_A1"], rms_percent=100 * ideal["rms"]),
                      delta_AIC_ideal_minus_CPE=d_aic)

# Отклонения модели от данных в каждой точке, %
ZK2_m, ZA1_m = measured(main["p"], w_data)
dev_K2 = 100 * (np.abs(ZK2_m) / ZK2_data - 1)
dev_A1 = 100 * (np.abs(ZA1_m) / ZA1_data - 1)

metrics = dict(
    data_file=str(Path(args.data).resolve().relative_to(ROOT)) if Path(args.data).resolve().is_relative_to(ROOT) else args.data,
    model=model_name, window_Hz=list(main["win"]), n_points_per_curve=main["n"],
    params=params_dict(main["p"]),
    rms_K2_percent=100 * main["rms_K2"], rms_A1_percent=100 * main["rms_A1"], rms_percent=100 * main["rms"],
    T=T_marks, windows=window_rows, comparison_alpha_1=comparison,
    deviations_percent=[dict(f_Hz=float(f), Z_K2=float(a), Z_A1=float(b))
                        for f, a, b in zip(f_data, dev_K2, dev_A1)],
    settings=dict(n_start=args.n_start, seed=args.seed, alpha_fixed=args.alpha_fixed),
)
(OUT / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
(OUT / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 4. Графики
if not args.no_plots:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import ScalarFormatter

    def fmt_log_x(a, ticks):
        a.set_xticks(ticks)
        a.xaxis.set_major_formatter(ScalarFormatter()); a.xaxis.set_minor_formatter(plt.NullFormatter())

    XT = [20, 30, 50, 100, 200, 300, 500]

    # График 1: подгонка
    f_fine = np.logspace(np.log10(22), np.log10(600), 300)
    ZK2_f, ZA1_f = measured(main["p"], 2 * np.pi * f_fine)
    fig1, ax1 = plt.subplots(figsize=(8, 5.2))
    ax1.plot(f_data, ZK2_data, "o", color="C3", ms=5, label="данные: красная кривая, |Z_K2| (катод)")
    ax1.plot(f_data, ZA1_data, "s", color="C0", ms=5, label="данные: синяя кривая, |Z_A1| (анод)")
    ax1.plot(f_fine, np.abs(ZK2_f), "-", color="darkred", lw=1.8, label="модель: |Z_K2| (ошибка %.1f %%)" % (100 * main["rms_K2"]))
    ax1.plot(f_fine, np.abs(ZA1_f), "-", color="navy", lw=1.8, label="модель: |Z_A1| (ошибка %.1f %%)" % (100 * main["rms_A1"]))
    ax1.set_xscale("log"); ax1.set_yscale("log")
    ax1.set_xlabel("частота f, Гц"); ax1.set_ylabel("модуль импеданса, Ом")
    ax1.set_title("Подгонка: " + model_name.lower())
    ax1.legend(); ax1.grid(True, which="both", alpha=0.3)
    fmt_log_x(ax1, XT)
    ax1.set_yticks([100, 150, 200, 300, 500, 1000, 2000])
    ax1.yaxis.set_major_formatter(ScalarFormatter()); ax1.yaxis.set_minor_formatter(plt.NullFormatter())
    fig1.tight_layout(); fig1.savefig(OUT / "fit.png", dpi=150); plt.close(fig1)

    # График 2: отклонения модели от данных
    fig2, ax2 = plt.subplots(figsize=(8, 4.6))
    ax2.axhline(0, color="k", lw=1)
    ax2.plot(f_data, dev_K2, "o-", color="C3", ms=4, lw=1.6, label="красная кривая, |Z_K2|")
    ax2.plot(f_data, dev_A1, "s-", color="C0", ms=4, lw=1.6, label="синяя кривая, |Z_A1|")
    ax2.set_xscale("log"); ax2.set_xlabel("частота f, Гц"); ax2.set_ylabel("(модель / данные − 1), %")
    ax2.set_title("Отклонение модели от данных")
    ax2.legend(); ax2.grid(True, which="both", alpha=0.3)
    fmt_log_x(ax2, XT)
    fig2.tight_layout(); fig2.savefig(OUT / "residuals.png", dpi=150); plt.close(fig2)

    # График 3: АЧХ множителя T
    w_plot = 2 * np.pi * F_PLOT
    fig3, ax3 = plt.subplots(figsize=(8, 5))
    ax3.plot(F_PLOT, np.abs(ratio(main["p"], w_plot)), color="C1", lw=2.4, label=model_name.lower())
    ax3.set_xscale("log"); ax3.set_yscale("log"); ax3.set_xlim(10, 600); ax3.set_ylim(0.2, 1.2)
    fmt_log_x(ax3, [10, 20, 30, 50, 100, 200, 300, 500])
    ax3.set_yticks([0.2, 0.3, 0.5, 0.7, 1])
    ax3.yaxis.set_major_formatter(ScalarFormatter()); ax3.yaxis.set_minor_formatter(plt.NullFormatter())
    ax3.set_xlabel("частота f, Гц"); ax3.set_ylabel("|J_out / (J_C1 − J_C2)|")
    ax3.set_title("АЧХ множителя T")
    ax3.legend(loc="lower left"); ax3.grid(True, which="both", alpha=0.3)
    fig3.tight_layout(); fig3.savefig(OUT / "T_afc.png", dpi=150); plt.close(fig3)

print("\nРезультаты сохранены в", OUT.relative_to(ROOT))
