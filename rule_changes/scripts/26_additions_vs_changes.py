"""26_additions_vs_changes.py - additions to the rulebook versus modifications of existing rules versus removals.

    .venv/bin/python rule_changes/scripts/26_additions_vs_changes.py

Operation class of a rule-content event (field event_type):
  addition      new_law, new_provision
  modification  numeric_change, revision, rewording (a rewording that changes officiating)
  removal       removed_provision, law_removed
  relocation    relocation (rule content that also moves text)
Outputs: figures/forces/f14_additions_vs_changes.{png,pdf} (time, origin, mechanism group, net text),
         figures/forces/f15_density_by_operation.{png,pdf} (Schulz-style exponents for births, modifications, removals),
         data/final/operation_class_counts.csv, operation_class_fits.csv
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401
import numpy as np
import pandas as pd
import statsmodels.api as sm

REPO = Path(__file__).resolve().parents[2]
D = REPO / "rule_changes/data/final"
CLASS = {"new_law": "addition", "new_provision": "addition", "numeric_change": "modification", "revision": "modification", "rewording": "modification",
         "removed_provision": "removal", "law_removed": "removal", "relocation": "relocation"}
CC = {"addition": "#2a78d6", "modification": "#a3a29b", "removal": "#eb6834", "relocation": "#8a6bd1"}
ORD = ["addition", "modification", "removal", "relocation"]
OL = {"endogenous_play": "endogenous: play", "endogenous_rulebook": "endogenous: rulebook", "exogenous": "exogenous", "unknown": "unknown"}
GL = {"G1": "G1 holes", "G2": "G2 conflict", "G3": "G3 norms", "G4": "G4 outside", "G5": "G5 maintenance"}
SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "axes.axisbelow": True, "legend.frameon": False, "font.size": 9})

ev = pd.read_csv(D / "substantive_changes.csv", dtype=str, keep_default_na=False)
ev = ev[(ev.event_type != "renumbering") & (ev.form == "rule_content")].copy()
ev["cls"] = ev.event_type.map(CLASS)
dg = pd.read_csv(D / "dynamics_groups.csv", dtype=str)
ev["group"] = ev.event_id.map(dict(zip(dg.event_id, dg.group)))
chars = {}
for f in (REPO / "rule_changes/data/events").glob("*.jsonl"):
    for line in open(f):
        e = json.loads(line)
        chars[e["event_id"]] = (e.get("chars_new") or 0) - (e.get("chars_old") or 0)
ev["net_chars"] = ev.event_id.map(chars).fillna(0)
gaps = pd.read_csv(D / "forces_by_gap.csv")
gaps = gaps[gaps.years > 0].copy()
for c in ORD:
    gaps["n_" + c] = gaps.pair.map(ev[ev.cls == c].groupby("pair").size()).fillna(0)

# counts table
rows = []
for key in ("all",) + tuple(OL) + tuple(GL):
    sub = ev if key == "all" else (ev[ev.origin == key] if key in OL else ev[ev.group == key])
    r = {"subset": key, "events": len(sub)}
    for c in ORD:
        r[c] = int((sub.cls == c).sum())
        r[c + "_net_chars"] = int(sub[sub.cls == c].net_chars.sum())
    rows.append(r)
pd.DataFrame(rows).to_csv(D / "operation_class_counts.csv", index=False)


def poisson(y, x, expo):
    y = np.asarray(y, float)
    if y.sum() < 3:
        return np.nan, np.nan, np.nan
    X = pd.DataFrame({"const": 1.0, "lx": np.log(np.asarray(x, float))})
    m = sm.GLM(y, X, family=sm.families.Poisson(), offset=np.log(np.asarray(expo, float))).fit(cov_type="HC1")
    ci = m.conf_int().loc["lx"]
    return m.params["lx"], ci[0], ci[1]


gm = gaps[gaps.matches.notna() & (gaps.matches > 0)].copy()
fits = []


def add_fit(label, sel):
    for c in ("addition", "modification", "removal"):
        sub = sel[sel.cls == c]
        n = len(sub)
        cnt = gaps.pair.map(sub.groupby("pair").size()).fillna(0)
        e, lo, hi = poisson(cnt, gaps.words_start, gaps.years)
        fits.append((label, c, "words", n, e, lo, hi))
        cm = gm.pair.map(sub.groupby("pair").size()).fillna(0)
        e, lo, hi = poisson(cm, gm.cum_start.clip(lower=1), gm.matches)
        fits.append((label, c, "matches (per match)", int(cm.sum()), e, lo, hi))


add_fit("all", ev)
for o in ("endogenous_play", "endogenous_rulebook", "exogenous"):
    add_fit(OL[o], ev[ev.origin == o])
for g in GL:
    add_fit(GL[g], ev[ev.group == g])
fit = pd.DataFrame(fits, columns=["subset", "class", "x_variable", "events", "exponent", "ci_low", "ci_high"])
fit.to_csv(D / "operation_class_fits.csv", index=False)

# robustness: drop the recodification gaps
RECOD = {1835, 1884, 1947, 1980, 2000, 2010, 2017}
g2 = gaps[~gaps.end.isin(RECOD)]
rob = []
for c in ("addition", "modification"):
    cnt = g2.pair.map(ev[ev.cls == c].groupby("pair").size()).fillna(0)
    e, lo, hi = poisson(cnt, g2.words_start, g2.years)
    rob.append(("all", c, "words, without recodification gaps", int(cnt.sum()), e, lo, hi))
pd.DataFrame(rob, columns=["subset", "class", "x_variable", "events", "exponent", "ci_low", "ci_high"]).to_csv(D / "operation_class_fits_no_recodification.csv", index=False)
print(pd.DataFrame(rob).round(2).to_string())

# ---------------- f14
fig, axs = plt.subplots(2, 2, figsize=(14, 9.5))
ax = axs[0, 0]
bottom = np.zeros(len(gaps))
for c in ORD:
    v = (gaps["n_" + c] / gaps.years).to_numpy()
    ax.bar(gaps.start, v, width=gaps.years, align="edge", bottom=bottom, color=CC[c], label=c, edgecolor=SURF, linewidth=0.3)
    bottom += v
ax.set_xlabel("year")
ax.set_ylabel("rule-content events per year")
ax.legend(fontsize=8, loc="upper left")
ax.set_title("a. Additions, modifications and removals through time", loc="left", fontsize=9.5)

def share_bars(ax, labels, subsets, title):
    for i, (lab, sub) in enumerate(zip(labels, subsets)):
        sh = sub.cls.value_counts(normalize=True).reindex(ORD).fillna(0)
        left = 0
        for c in ORD:
            ax.barh(i, sh[c], left=left, color=CC[c], height=0.62)
            if sh[c] > 0.06:
                ax.text(left + sh[c] / 2, i, f"{sh[c]:.0%}", ha="center", va="center", fontsize=7.5, color="white" if c in ("addition", "removal", "relocation") else INK)
            left += sh[c]
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels([f"{l} (n={len(s)})" for l, s in zip(labels, subsets)], fontsize=8)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.grid(axis="y", visible=False)
    ax.set_title(title, loc="left", fontsize=9.5)

share_bars(axs[0, 1], ["all"] + [OL[o] for o in OL] , [ev] + [ev[ev.origin == o] for o in OL], "b. Operation mix by origin")
share_bars(axs[1, 0], ["all"] + [GL[g] for g in GL], [ev] + [ev[ev.group == g] for g in GL], "c. Operation mix by mechanism group")
ax = axs[1, 1]
cats = [("all", ev)] + [(OL[o], ev[ev.origin == o]) for o in ("endogenous_rulebook", "endogenous_play", "exogenous")]
x = np.arange(len(cats))
w = 0.26
for j, c in enumerate(("addition", "modification", "removal")):
    vals = [s[s.cls == c].net_chars.sum() / 1000 for _, s in cats]
    ax.bar(x + (j - 1) * w, vals, width=w, color=CC[c], label=c)
ax.axhline(0, color=INK, lw=0.8)
ax.set_xticks(x)
ax.set_xticklabels([l for l, _ in cats], fontsize=8)
ax.set_ylabel("net characters added (thousands)")
ax.legend(fontsize=8)
ax.set_title("d. Net text added by operation and origin\n(modifications add more text than additions: 116k vs 79k characters)", loc="left", fontsize=9.5)
fig.tight_layout()
fig.savefig(REPO / "rule_changes/figures/forces/f14_additions_vs_changes.png", dpi=170)
plt.close(fig)

# ---------------- f15
fig, axs = plt.subplots(1, 2, figsize=(14, 6.2))
for ax, xv, ttl, ref in ((axs[0], "words", "a. Events per year against rulebook size (words)", 1), (axs[1], "matches (per match)", "b. Events per match played against cumulative matches", -1)):
    subs = ["all", "endogenous: play", "endogenous: rulebook", "exogenous"] + [GL[g] for g in GL]
    ypos = {}
    k = 0
    for s in subs:
        for c in ("addition", "modification", "removal"):
            r = fit[(fit["subset"] == s) & (fit["class"] == c) & (fit.x_variable == xv)].iloc[0]
            if np.isfinite(r.exponent) and r.events >= 8:
                ax.errorbar(r.exponent, k, xerr=[[r.exponent - r.ci_low], [r.ci_high - r.exponent]], fmt="o", color=CC[c], capsize=2.5, ms=4.5)
            ypos[(s, c)] = k
            k += 1
        k += 0.6
    ax.set_yticks([ypos[(s, "modification")] for s in subs])
    ax.set_yticklabels(subs, fontsize=8)
    ax.invert_yaxis()
    ax.axvline(0, color=INK, lw=1)
    ax.axvline(ref, color=MUTED, lw=1, ls="--")
    ax.set_xlabel("exponent (95% CI); dots with fewer than 8 events omitted")
    ax.set_title(ttl, loc="left", fontsize=9.5)
    ax.grid(axis="y", visible=False)
for c in ("addition", "modification", "removal"):
    axs[0].plot([], [], "o", color=CC[c], label=c)
axs[0].legend(fontsize=8, loc="lower right")
fig.tight_layout()
fig.savefig(REPO / "rule_changes/figures/forces/f15_density_by_operation.png", dpi=170)
plt.close(fig)
print(pd.read_csv(D / "operation_class_counts.csv").to_string())
print(fit[fit.events >= 8].round(2).to_string())
