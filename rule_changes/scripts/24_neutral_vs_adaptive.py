"""24_neutral_vs_adaptive.py - a Kimura-style (neutral vs selected) reading of rulebook change.  EXPLORATORY.

    .venv/bin/python rule_changes/scripts/24_neutral_vs_adaptive.py

Three measurable analogues of standard tests in molecular evolution (see PROJECT_SUMMARY.md section 7 for what they can and cannot show):
  a. "Non-synonymous share": rule-content events / (rule-content + wording-only events) - how much of the change alters what the rules require
     rather than how they are worded (the analogue of dN versus dS).
  b. "Molecular clock": is the number of rule-content events per year Poisson with a constant rate (a neutral clock), or over-dispersed (episodic, as under
     selection or shocks)?  Pearson dispersion index per dynamics group, with and without the recodification gaps. Also the same per word of rulebook.
  c. "Per-site rate": rule-content events per 1000 words of rulebook per year, through time (a neutral substitution rate is independent of population size;
     here rulebook size is the number of 'sites').
Outputs: data/final/neutral_tests.csv, figures/forces/f13_neutral_vs_adaptive.{png,pdf}
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

REPO = Path(__file__).resolve().parents[2]
RECOD = {1835, 1884, 1947, 1980, 2000, 2010, 2017}
SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
GCOL = {"G1": "#2a78d6", "G2": "#8a6bd1", "G3": "#3aa17e", "G4": "#eb6834", "G5": "#a3a29b"}
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "axes.axisbelow": True, "legend.frameon": False, "font.size": 9})

ev = pd.read_csv(REPO / "rule_changes/data/final/substantive_changes.csv", dtype=str, keep_default_na=False)
ev = ev[ev.event_type != "renumbering"].copy()
ev["end"] = ev.pair.str.split("_").str[1].astype(int)
dg = pd.read_csv(REPO / "rule_changes/data/final/dynamics_groups.csv", dtype=str)
grp = dict(zip(dg.event_id, dg.group))
gaps = pd.read_csv(REPO / "rule_changes/data/final/forces_by_gap.csv")
gaps["recod"] = gaps.end.isin(RECOD)
rc = ev[ev.form == "rule_content"]
for g in GCOL:
    gaps["n_" + g] = gaps.pair.map(rc[rc.event_id.map(grp) == g].groupby("pair").size()).fillna(0)
allev = pd.read_csv(REPO / "rule_changes/data/categories/event_labels_all.csv", dtype=str, keep_default_na=False)
gaps["n_wording"] = gaps.pair.map(allev[allev.form == "wording"].groupby("pair").size()).fillna(0)
gaps["n_content"] = gaps.pair.map(rc.groupby("pair").size()).fillna(0)
gaps = gaps[gaps.years > 0].copy()


def dispersion(y, expo):
    y = np.asarray(y, float)
    m = sm.GLM(y, np.ones((len(y), 1)), family=sm.families.Poisson(), offset=np.log(np.asarray(expo, float))).fit()
    mu = m.fittedvalues
    chi = float((((y - mu) ** 2) / mu).sum())
    df = len(y) - 1
    return chi / df, 1 - stats.chi2.cdf(chi, df), int(y.sum()), len(y)


rows = []
for g in list(GCOL) + ["all"]:
    col = "n_content" if g == "all" else "n_" + g
    for lab, d in (("all gaps", gaps), ("without recodification gaps", gaps[~gaps.recod])):
        for ex, e in (("per year", d.years), ("per word-year", d.years * d.words_start / 1000)):
            di, p, n, k = dispersion(d[col], e)
            rows.append({"group": g, "gaps_used": lab, "exposure": ex, "dispersion_index": di, "p_value": p, "events": n, "n_gaps": k})
tests = pd.DataFrame(rows)
tests.to_csv(REPO / "rule_changes/data/final/neutral_tests.csv", index=False)

# a. non-synonymous share by era
bins = [(1744, 1830), (1830, 1884), (1884, 1932), (1932, 1980), (1980, 2000), (2000, 2020)]
ns = []
for lo, hi in bins:
    g = gaps[(gaps.end > lo) & (gaps.end <= hi)]
    c, w = g.n_content.sum(), g.n_wording.sum()
    ns.append(c / (c + w))
# c. per-site rate through time
gaps["rate_site"] = gaps.n_content / (gaps.years * gaps.words_start / 1000)
gaps["mid"] = (gaps.start + gaps.end) / 2
d2 = gaps[gaps.start >= 1755]
sl, ic = np.polyfit(np.log(d2.mid), np.log(d2.rate_site.where(d2.rate_site > 0).fillna(d2.rate_site[d2.rate_site > 0].min() / 2)), 1)

fig, axs = plt.subplots(1, 3, figsize=(15, 4.8))
ax = axs[0]
ax.bar(range(len(bins)), ns, color="#2a78d6", width=0.65)
for i, v in enumerate(ns):
    ax.text(i, v + 0.01, f"{v:.0%}", ha="center", fontsize=8, color=INK2)
ax.set_xticks(range(len(bins)))
ax.set_xticklabels([f"{lo + 1}-{hi}" for lo, hi in bins], fontsize=8)
ax.set_ylim(0, 1)
ax.set_ylabel("rule-content events / (rule-content + wording-only)")
ax.set_title("a. How much change alters requirements,\nnot just wording (dN/dS analogue)", loc="left", fontsize=9.5)
ax.grid(axis="x", visible=False)

ax = axs[1]
labs = list(GCOL) + ["all"]
x = np.arange(len(labs))
for j, (lab, mk, off) in enumerate((("all gaps", "o", -0.12), ("without recodification gaps", "s", 0.12))):
    d = tests[(tests.gaps_used == lab) & (tests.exposure == "per year")].set_index("group").loc[labs]
    ax.scatter(x + off, d.dispersion_index, marker=mk, s=44, color=[GCOL.get(g, INK) for g in labs], edgecolor=INK, linewidth=0.6, label=lab)
ax.axhline(1, color=INK, lw=1, ls="--")
ax.text(len(labs) - 0.6, 1.15, "Poisson clock = 1", fontsize=7.5, ha="right", color=INK2)
ax.set_yscale("log")
ax.set_xticks(x)
ax.set_xticklabels(labs)
ax.legend(fontsize=7.5, loc="upper left")
ax.set_ylabel("dispersion index of events per gap (log)")
ax.set_title("b. Is change a constant-rate clock?\n(dispersion of events per gap, rate per year)", loc="left", fontsize=9.5)

ax = axs[2]
pos = d2[d2.rate_site > 0]
ax.scatter(pos.words_start, pos.rate_site, s=22, color="#2a78d6", alpha=0.85)
sl2, ic2 = np.polyfit(np.log(pos.words_start), np.log(pos.rate_site), 1)
xs = np.linspace(pos.words_start.min(), pos.words_start.max(), 50)
ax.plot(xs, np.exp(ic2) * xs ** sl2, color=INK, lw=1.4)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("rulebook size at start of gap (words, log)")
ax.set_ylabel("rule-content events per 1000 words per year (log)")
ax.set_title(f"c. Rate per unit of rulebook ('site') against size\n(log-log slope {sl2:.2f}; 0 would be a size-independent rate)", loc="left", fontsize=9.5)
fig.tight_layout()
fig.savefig(REPO / "rule_changes/figures/forces/f13_neutral_vs_adaptive.png", dpi=170)
plt.close(fig)
print([round(v, 2) for v in ns])
print(tests[tests.exposure == "per year"].round(2).to_string())
print(tests[tests.exposure == "per word-year"].round(2).to_string())
print("per-site rate slope (log-log on words)", round(sl2, 2), "mean first 10 gaps", d2.rate_site.head(10).mean(), "last 10", d2.rate_site.tail(10).mean())
