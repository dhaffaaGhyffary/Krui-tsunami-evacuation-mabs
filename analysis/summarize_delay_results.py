"""Ringkas hasil 450 simulasi (3 skenario x 5 tunda x 30 repetisi).

Pakai:  python analysis/summarize_delay_results.py results/BehaviorSpace_450_runs.csv
Keluaran: results/summary_by_scenario_delay.csv dan results/critical_delay.csv
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

POP = 17788
SIGMA_MEAN = 1.25          # menit; rata-rata Rayleigh (sigma = 1) untuk tunda > 0
THRESHOLDS = (90, 80, 70)


def ci95(x):
    n = len(x)
    return stats.t.ppf(0.975, n - 1) * x.std(ddof=1) / np.sqrt(n)


def main(path):
    d = pd.read_csv(path)
    rows = []
    for (s, t), g in d.groupby(["skenario", "tunda_awal_menit"]):
        r = {"skenario": s, "tunda_awal_menit": t, "n": len(g),
             "ER_mean": g.tingkat_evakuasi_pct.mean(),
             "ER_sd": g.tingkat_evakuasi_pct.std(ddof=1),
             "ER_ci95": ci95(g.tingkat_evakuasi_pct),
             "belum_terevakuasi_jiwa": (g.populasi_jiwa - g.jiwa_terevakuasi).mean(),
             "laju_pejalan": g.laju_pejalan_pct.mean(),
             "laju_motor": g.laju_motor_pct.mean(),
             "laju_mobil": g.laju_mobil_pct.mean()}
        for k in ("T50_menit", "T90_menit", "T95_menit"):
            ok = g[g[k] > 0][k]                      # -1 = tidak tercapai (tersensor)
            r[k + "_tercapai"] = len(ok)
            r[k + "_mean"] = ok.mean() if len(ok) else np.nan
        rows.append(r)
    out = pd.DataFrame(rows)
    out.to_csv("results/summary_by_scenario_delay.csv", index=False)

    crit = []
    for s, g in out.groupby("skenario"):
        g = g.sort_values("tunda_awal_menit")
        x = np.where(g.tunda_awal_menit == 0, 0.0, g.tunda_awal_menit + SIGMA_MEAN)
        y = g.ER_mean.values
        for th in THRESHOLDS:
            if y[0] < th:
                val = "tidak tercapai"
            else:
                val = ">%.2f" % x[-1]
                for i in range(1, len(y)):
                    if y[i] < th:
                        val = round(x[i-1] + (y[i-1]-th)/(y[i-1]-y[i])*(x[i]-x[i-1]), 2)
                        break
            crit.append({"skenario": s, "ambang_pct": th, "tunda_efektif_kritis_menit": val})
    pd.DataFrame(crit).to_csv("results/critical_delay.csv", index=False)
    print(out.round(2).to_string(index=False))
    print(pd.DataFrame(crit).to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results/BehaviorSpace_450_runs.csv")
