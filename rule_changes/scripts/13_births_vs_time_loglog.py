"""13_births_vs_time_loglog.py - whole-code rule births against time in log-log space (uses data/density/pair_table.csv from script 12).
Panel a: births per year of each edition gap against age of the code (years since 1751). Gaps with no births cannot be shown on a log axis and are marked at the bottom.
Panel b: cumulative births against age, with a straight-line (power-law) fit; slope > 1 means accelerating accumulation.
Run script 12 first."""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401  (also writes vector PDFs, PNG at >= 300 dpi)
ROOT = Path(__file__).resolve().parents[1]
p = pd.read_csv(ROOT / "data/density/pair_table.csv")
p = p[p.level == "code"]
SURF, INK, INK2, MUTED, GRID, AXIS, BLUE, ORANGE = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#2a78d6", "#eb6834"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "legend.frameon": False})
fig, axs = plt.subplots(2, 2, figsize=(13, 9))
for row, sample in zip(axs, ("all editions", "reliable editions")):
    g = p[p["sample"] == sample].sort_values("end").copy()
    g["t"] = g.end - 1751
    g["mid"] = (g.start + g.end) / 2 - 1751
    a, b = row
    pos = g.births > 0
    a.scatter(g.mid[pos], g.births[pos] / g.years[pos], s=40, color=BLUE, edgecolor=SURF, zorder=3)
    a.scatter(g.mid[~pos], np.full((~pos).sum(), 0.04), s=40, marker="v", color=MUTED, zorder=3, label="no births in the gap")
    x, y = np.log(g.mid[pos]), np.log(g.births[pos] / g.years[pos])
    sl, ic = np.polyfit(x, y, 1)
    xs = np.linspace(x.min(), x.max(), 50)
    a.plot(np.exp(xs), np.exp(ic + sl * xs), color=ORANGE, lw=2, label=f"fit to gaps with births: slope {sl:+.2f}")
    a.set_xscale("log"); a.set_yscale("log"); a.set_ylim(0.03, 20)
    a.set_xlabel("Age of the code, years since 1751 (gap midpoint)"); a.set_ylabel("Birth events per year")
    a.set_title(f"{sample}: births per year", loc="left", fontsize=11, fontweight="bold"); a.legend(fontsize=8, loc="upper left")
    g["cum"] = g.births.cumsum()
    b.plot(g.t, g.cum, "o", color=BLUE, ms=5, markeredgecolor=SURF, zorder=3)
    m = g.cum > 0
    s2, i2 = np.polyfit(np.log(g.t[m]), np.log(g.cum[m]), 1)
    xs = np.linspace(np.log(g.t[m].min()), np.log(g.t.max()), 50)
    b.plot(np.exp(xs), np.exp(i2 + s2 * xs), color=ORANGE, lw=2, label=f"power-law fit: slope {s2:.2f}")
    b.set_xscale("log"); b.set_yscale("log")
    b.set_xlabel("Age of the code, years since 1751 (edition year)"); b.set_ylabel("Cumulative birth events")
    b.set_title(f"{sample}: cumulative births", loc="left", fontsize=11, fontweight="bold"); b.legend(fontsize=8, loc="upper left")
    print(sample, "rate slope", round(sl, 2), "n gaps with births", int(pos.sum()), "of", len(g), "| cumulative slope", round(s2, 2), "total births", int(g.births.sum()))
fig.suptitle("Whole-code rule births against time, log-log", x=0.01, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.95))
(ROOT / "figures/density").mkdir(exist_ok=True)
fig.savefig(ROOT / "figures/density/d5_births_vs_time_loglog.png", dpi=140, bbox_inches="tight")
