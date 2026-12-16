"""25_headline_figures.py - the four headline figures used in PROJECT_SUMMARY.md (clean redesigns from the detailed figures in figures/forces/).

    .venv/bin/python rule_changes/scripts/25_headline_figures.py

H1 growth_and_change     the rulebook grows, and how much of it changes (time axis and matches axis)
H2 origins               endogenous vs exogenous: events, additions and net text; by era; robustness to our definitions
H3 density_dependence    Schulz-style exponents of change rate on rulebook size and on matches played, by origin and by dynamics group
Outputs: figures/headline/H1..H3 (png + pdf)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[2]
D = REPO / "rule_changes/data/final"
OUT = REPO / "rule_changes/figures/headline"
OUT.mkdir(exist_ok=True)
SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
OC = {"endogenous_play": "#2a78d6", "endogenous_rulebook": "#a3a29b", "exogenous": "#eb6834", "unknown": "#e1e0d9"}
OL = {"endogenous_play": "endogenous: play", "endogenous_rulebook": "endogenous: rulebook", "exogenous": "exogenous", "unknown": "unknown"}
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "axes.axisbelow": True, "legend.frameon": False, "font.size": 9})
gaps = pd.read_csv(D / "forces_by_gap.csv")
ev = pd.read_csv(D / "substantive_changes.csv", dtype=str, keep_default_na=False)
ev = ev[(ev.event_type != "renumbering") & (ev.form == "rule_content")].copy()
ev["end"] = ev.pair.str.split("_").str[1].astype(int)

# ---------------- H1
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
ax = axs[0]
ax.plot(gaps.end, gaps.words_end, color="#2a78d6", marker="o", ms=3)
ax.set_yscale("log")
yrs = gaps.end.to_numpy()
w = gaps.words_end.to_numpy()
b, a = np.polyfit(yrs, np.log(w), 1)
ax.text(0.04, 0.88, f"doubling time {np.log(2) / b:.0f} years", transform=ax.transAxes, fontsize=9)
ax.set_xlabel("edition year")
ax.set_ylabel("words in the Laws (log)")
ax.set_title("a. The rulebook grows exponentially in time", loc="left", fontsize=9.5)
ax = axs[1]
g = gaps[gaps.cum_end.notna()]
ax.plot(g.cum_end, g.words_end, color="#2a78d6", marker="o", ms=3)
ax.set_xscale("log")
ax.set_yscale("log")
s, c = np.polyfit(np.log(g.cum_end), np.log(g.words_end), 1)
ax.text(0.04, 0.88, f"words ~ matches^{s:.2f}", transform=ax.transAxes, fontsize=9)
ax.set_xlabel("cumulative men's matches played (log)")
ax.set_ylabel("words in the Laws (log)")
ax.set_title("b. ...but as a sublinear power law in matches played", loc="left", fontsize=9.5)
ax = axs[2]
bottom = np.zeros(len(gaps))
for o in ("endogenous_rulebook", "endogenous_play", "exogenous", "unknown"):
    v = (gaps["n_" + o] / gaps.years).to_numpy()
    ax.bar(gaps.start, v, width=gaps.years, align="edge", bottom=bottom, color=OC[o], label=OL[o], edgecolor=SURF, linewidth=0.3)
    bottom += v
ax.set_xlabel("year")
ax.set_ylabel("rule-content changes per year")
ax.set_title("c. Change is bursty: recodifications dominate", loc="left", fontsize=9.5)
ax.legend(fontsize=7.5, loc="upper left")
for x, t in ((1902, "1902"), (1947, "1947"), (2000, "2000")):
    ax.annotate(t, (x, bottom[(gaps.end == x).to_numpy()].max() if (gaps.end == x).any() else 0), fontsize=7, ha="center", color=INK2, xytext=(0, 3), textcoords="offset points")
fig.tight_layout()
fig.savefig(OUT / "H1_growth_and_change.png", dpi=200)
plt.close(fig)

# ---------------- H2
add = pd.read_csv(D / "additions_by_cause.csv")
gr = pd.read_csv(D / "growth_by_cause.csv")
order = ["endogenous_rulebook", "endogenous_play", "exogenous", "unknown"]
ev_c = ev.origin.value_counts()
add_c = add.groupby("origin").n.sum()
gr_c = gr.groupby("origin").net_chars.sum()
bars = {"events\n(588)": ev_c, "additions:\nnew Laws and provisions\n(146)": add_c, "net text added\n(188,794 characters)": gr_c}
fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.8), gridspec_kw={"width_ratios": [1.05, 1.1, 1.1]})
ax = axs[0]
for i, (k, s_) in enumerate(bars.items()):
    s_ = s_.reindex(order).fillna(0)
    sh = s_ / s_.sum()
    left = 0
    for o in order:
        ax.barh(i, sh[o], left=left, color=OC[o], height=0.6, label=OL[o] if i == 0 else None)
        if sh[o] > 0.045:
            ax.text(left + sh[o] / 2, i, f"{sh[o]:.0%}", ha="center", va="center", fontsize=8, color="white" if o != "endogenous_rulebook" and o != "unknown" else INK)
        left += sh[o]
ax.set_yticks(range(3))
ax.set_yticklabels(list(bars))
ax.invert_yaxis()
ax.set_xlim(0, 1)
ax.set_xlabel("share")
ax.grid(axis="y", visible=False)
ax.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2)
ax.set_title("a. What prompted change and growth", loc="left", fontsize=9.5)
ax = axs[1]
eras = [(1744, 1830), (1830, 1884), (1884, 1932), (1932, 1980), (1980, 2000), (2000, 2020)]
for o in order[:3]:
    ys = []
    for lo, hi in eras:
        e = ev[(ev.end > lo) & (ev.end <= hi)]
        ys.append((e.origin == o).mean())
    ax.plot(range(len(eras)), ys, marker="o", color=OC[o], lw=2, label=OL[o])
ax.set_xticks(range(len(eras)))
ax.set_xticklabels([f"{lo + 1}-\n{hi}" for lo, hi in eras], fontsize=8)
ax.set_ylabel("share of rule-content events")
ax.set_title("b. Origins through time: no steady shift to\nexogenous causes", loc="left", fontsize=9.5)
ax.legend(fontsize=7.5)
ax = axs[2]
sc = pd.read_csv(D / "sensitivity_scenarios.csv")
sc = sc[~sc.scenario.str.startswith("causal core only")]   # constructed to have no rulebook-driven events
base = sc[sc.scenario == "baseline"].iloc[0]
for i, (col, lab, colr) in enumerate((("share_endogenous_rulebook", "endogenous: rulebook", OC["endogenous_rulebook"]), ("share_endogenous_play", "endogenous: play", OC["endogenous_play"]), ("share_exogenous", "exogenous", OC["exogenous"]))):
    ax.hlines(i, sc[col].min(), sc[col].max(), color=colr, lw=7, alpha=0.55)
    ax.scatter([base[col]], [i], color=INK, zorder=3, s=26)
    ax.text(sc[col].max() + 0.012, i, f"{sc[col].min():.0%}-{sc[col].max():.0%}", va="center", fontsize=8, color=INK2)
ax.set_yticks(range(3))
ax.set_yticklabels(["endogenous: rulebook", "endogenous: play", "exogenous"])
ax.invert_yaxis()
ax.set_xlim(0, 0.95)
ax.set_xlabel("share of rule-content events (dot = baseline)")
ax.grid(axis="y", visible=False)
ax.set_title(f"c. Range over {len(sc)} alternative definitions\n(excluding the constructed causal-core case)", loc="left", fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "H2_origins.png", dpi=200)
plt.close(fig)

# ---------------- H3
ff = pd.read_csv(D / "forces_fits.csv")
dgf = pd.read_csv(D / "dynamics_groups_fits.csv")
rows_w = [("all rule-content", ff[(ff.outcome == "all rule-content") & ff.x_variable.str.startswith("words")].iloc[0], INK),
          ("births (new Law/provision)", ff[(ff.outcome.str.startswith("births")) & ff.x_variable.str.startswith("words")].iloc[0], INK),
          ("endogenous: play", ff[(ff.outcome == "endogenous: play") & ff.x_variable.str.startswith("words")].iloc[0], OC["endogenous_play"]),
          ("endogenous: rulebook", ff[(ff.outcome == "endogenous: rulebook") & ff.x_variable.str.startswith("words")].iloc[0], "#7d7c75"),
          ("exogenous", ff[(ff.outcome == "exogenous") & ff.x_variable.str.startswith("words")].iloc[0], OC["exogenous"])]
GL = {"G1": "G1 holes found through play", "G2": "G2 conflict in rulebook", "G3": "G3 norms and fairness", "G4": "G4 outside pressure", "G5": "G5 maintenance"}
GC = {"G1": "#2a78d6", "G2": "#8a6bd1", "G3": "#3aa17e", "G4": "#eb6834", "G5": "#a3a29b"}
for g in GL:
    rows_w.append((GL[g], dgf[(dgf.group == g) & dgf.x_variable.str.startswith("rulebook size")].iloc[0], GC[g]))
fig, axs = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.2, 1]})
ax = axs[0]
for i, (lab, r, c) in enumerate(rows_w):
    ax.errorbar(r.exponent, i, xerr=[[r.exponent - r.ci_low], [r.ci_high - r.exponent]], fmt="o", color=c, capsize=3)
ax.axvline(0, color=INK, lw=1)
ax.axvline(1, color=MUTED, lw=1, ls="--")
ax.set_yticks(range(len(rows_w)))
ax.set_yticklabels([r[0] for r in rows_w], fontsize=8)
ax.invert_yaxis()
ax.set_xlabel("exponent of events per year on rulebook size (words); 95% CI\n(dashed line: 1 = rate proportional to size)")
ax.set_title("a. Does change depend on how full the rulebook is?\n(Schulz-style density dependence; 43 edition gaps)", loc="left", fontsize=9.5)
ax = axs[1]
rows_m = [(GL[g], dgf[(dgf.group == g) & dgf.x_variable.str.startswith("cumulative matches, per match, 26")].iloc[0], GC[g]) for g in GL]
for i, (lab, r, c) in enumerate(rows_m):
    ax.errorbar(r.exponent, i, xerr=[[r.exponent - r.ci_low], [r.ci_high - r.exponent]], fmt="o", color=c, capsize=3)
ax.axvline(0, color=INK, lw=1)
ax.axvline(-1, color=MUTED, lw=1, ls="--")
ax.set_yticks(range(len(rows_m)))
ax.set_yticklabels([r[0] for r in rows_m], fontsize=8)
ax.invert_yaxis()
ax.set_xlabel("exponent of events per match played on cumulative matches; 95% CI\n(dashed line: -1 = number of events per gap constant)")
ax.set_title("b. Change per match played falls as matches accumulate\n(26 gaps from 1877)", loc="left", fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "H3_density_dependence.png", dpi=200)
plt.close(fig)
print("done")
