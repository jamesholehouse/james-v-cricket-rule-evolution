"""23_dynamics_groups.py - group rule-content changes by the exploration dynamic that prompted them.

    .venv/bin/python rule_changes/scripts/23_dynamics_groups.py

Groups are DERIVED from driver_subtype (and origin for ground_and_pitch) by the editable table below; nothing is hand-labelled.
  G1 holes found through play and innovation   G2 conflict inside the rulebook   G3 norms, fairness and tuning of established practice
  G4 pressure from outside the game            G5 rulebook maintenance and articulation   U unclassified (no cause stated)
ALT_MAP lists the alternative placements used for the mapping-sensitivity check.
Outputs: data/final/dynamics_groups.csv (event_id -> group), dynamics_groups_by_era.csv, dynamics_groups_fits.csv, dynamics_groups_mapping_sensitivity.csv,
         figures/forces/f12_dynamics_groups.{png,pdf}
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent

GROUP_NAMES = {"G1": "G1 holes found through play and innovation", "G2": "G2 conflict inside the rulebook", "G3": "G3 norms, fairness, tuning of established practice",
               "G4": "G4 pressure from outside the game", "G5": "G5 rulebook maintenance and articulation", "U": "unclassified"}
GCOL = {"G1": "#2a78d6", "G2": "#8a6bd1", "G3": "#3aa17e", "G4": "#eb6834", "G5": "#a3a29b", "U": "#e1e0d9"}
MAP = {}
for s in ("gap_filling", "single_incident", "recurring_situation", "bowling_innovation", "tactic_abuse", "equipment_exploit"): MAP[s] = "G1"
for s in ("conflict_resolution", "consequential"): MAP[s] = "G2"
for s in ("fairness_spirit", "avoid_draws", "bowler_batsman_balance", "legislated_practice", "quality_of_play", "elasticity_for_conditions"): MAP[s] = "G3"
for s in ("equipment_manufacture", "medical_safety", "dress_fashion", "legal_social", "betting_stakes", "time_saving", "fixtures_scheduling", "professionalism"): MAP[s] = "G4"
for s in ("clarification_umpire_workability", "codification_definition", "notes_revision", "drafting_omission", "consolidation", "documentary_first_appearance", "reorganisation"): MAP[s] = "G5"
MAP["no_cause_stated"] = "U"
# ground_and_pitch is split by origin: exogenous (rain, wet ground) -> G4; endogenous_play (rolling, mowing and similar norms of pitch preparation) -> G3


def group_of(sub, origin, mp=None):
    mp = mp or MAP
    if sub == "ground_and_pitch":
        return "G4" if origin == "exogenous" else mp.get("ground_and_pitch_play", "G3")
    return mp.get(sub, "U")


ALT_MAP = {"baseline": {},
           "tactic_abuse -> G3 (unfair tactic)": {"tactic_abuse": "G3"},
           "legislated_practice -> G1": {"legislated_practice": "G1"},
           "play-origin ground_and_pitch -> G1": {"ground_and_pitch_play": "G1"},
           "time_saving, betting_stakes -> G3 (norms of the game)": {"time_saving": "G3", "betting_stakes": "G3"},
           "clarification_umpire_workability -> G1 (hole found by umpires)": {"clarification_umpire_workability": "G1"},
           "avoid_draws, quality_of_play, elasticity -> G4/G5": {"avoid_draws": "G4", "quality_of_play": "G5", "elasticity_for_conditions": "G5"}}

SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "axes.axisbelow": True, "legend.frameon": False, "font.size": 9})

ev = pd.read_csv(REPO / "rule_changes/data/final/substantive_changes.csv", dtype=str, keep_default_na=False)
ev = ev[(ev.event_type != "renumbering") & (ev.form == "rule_content")].copy()
ev["end"] = ev.pair.str.split("_").str[1].astype(int)
ev["new_scheme"] = ev.axes_label_source != "mapped from v0.4 labels"
ev["group"] = [group_of(s, o) for s, o in zip(ev.driver_subtype, ev.origin)]
ev[["event_id", "pair", "driver_subtype", "origin", "group", "axes_label_source"]].to_csv(REPO / "rule_changes/data/final/dynamics_groups.csv", index=False)

years = sorted(int(p.name.split("_")[0]) for p in (REPO / "data/datasets/rule_texts/processed").glob("*_processed.txt"))
words = {y: len((REPO / f"data/datasets/rule_texts/processed/{y}_processed.txt").read_text(errors="ignore").split()) for y in years}
mt = pd.read_csv(REPO / "rule_changes/../data/datasets/num_matches/cumulative_matches_played.csv")
mt.columns = ["year", "cum"]
cm = lambda y: float(np.interp(y, mt.year, mt.cum)) if y >= mt.year.min() else np.nan
gaps = pd.DataFrame({"start": years[:-1], "end": years[1:]})
gaps["years"] = gaps.end - gaps.start
gaps["pair"] = gaps.start.astype(str) + "_" + gaps.end.astype(str)
gaps["words_start"] = gaps.start.map(words)
gaps["cum_start"] = gaps.start.map(cm)
gaps["cum_end"] = gaps.end.map(cm)
gaps["matches"] = gaps.cum_end - gaps.cum_start
G = ["G1", "G2", "G3", "G4", "G5"]
for g in G:
    gaps["n_" + g] = gaps.pair.map(ev[ev.group == g].groupby("pair").size()).fillna(0)
    gaps["ns_" + g] = gaps.pair.map(ev[(ev.group == g) & ev.new_scheme].groupby("pair").size()).fillna(0)
gaps["n_all"] = gaps.pair.map(ev.groupby("pair").size()).fillna(0)
gm = gaps[gaps.matches.notna() & (gaps.matches > 0)].copy()

bins = [(1744, 1830), (1830, 1884), (1884, 1932), (1932, 1980), (1980, 2000), (2000, 2020)]
rows = []
for lo, hi in bins:
    e = ev[(ev.end > lo) & (ev.end <= hi)]
    en = e[e.new_scheme]
    for g in G + ["U"]:
        rows.append({"era": f"{lo + 1}-{hi}", "group": g, "events": len(e), "in_group": int((e.group == g).sum()), "share": (e.group == g).mean(),
                     "events_v1_labelled": len(en), "share_v1_labelled": (en.group == g).mean() if len(en) else np.nan})
era = pd.DataFrame(rows)
era.to_csv(REPO / "rule_changes/data/final/dynamics_groups_by_era.csv", index=False)


def poisson(y, x, yrs):
    X = pd.DataFrame({"const": 1.0, "lx": np.log(np.asarray(x, float))})
    m = sm.GLM(np.asarray(y, float), X, family=sm.families.Poisson(), offset=np.log(np.asarray(yrs, float))).fit(cov_type="HC1")
    ci = m.conf_int().loc["lx"]
    return m.params["lx"], ci[0], ci[1]


fits = []
for g in G:
    e, lo, hi = poisson(gaps["n_" + g], gaps.words_start, gaps.years)
    fits.append((g, "rulebook size (words), per year, 43 gaps", int(gaps["n_" + g].sum()), e, lo, hi))
    e, lo, hi = poisson(gm["n_" + g], gm.cum_start.clip(lower=1), gm.matches)
    fits.append((g, "cumulative matches, per match, 26 gaps", int(gm["n_" + g].sum()), e, lo, hi))
    if gm["ns_" + g].sum() > 5:
        e, lo, hi = poisson(gm["ns_" + g], gm.cum_start.clip(lower=1), gm.matches)
        fits.append((g, "cumulative matches, per match, v1.0-labelled events only", int(gm["ns_" + g].sum()), e, lo, hi))
fit = pd.DataFrame(fits, columns=["group", "x_variable", "events", "exponent", "ci_low", "ci_high"])
fit.to_csv(REPO / "rule_changes/data/final/dynamics_groups_fits.csv", index=False)

sens = []
for name, alt in ALT_MAP.items():
    mp = dict(MAP)
    mp.update(alt)
    gg = pd.Series([group_of(s, o, mp) for s, o in zip(ev.driver_subtype, ev.origin)])
    sens.append({"mapping": name, **{g: round(float((gg == g).mean()), 3) for g in G}})
sens = pd.DataFrame(sens)
sens.to_csv(REPO / "rule_changes/data/final/dynamics_groups_mapping_sensitivity.csv", index=False)

fig, axs = plt.subplots(2, 2, figsize=(13, 9.5))
ax = axs[0, 0]
x = np.arange(len(bins))
bottom = np.zeros(len(bins))
for g in G:
    d = era[era.group == g]
    ax.bar(x, d.share, bottom=bottom, color=GCOL[g], label=GROUP_NAMES[g], width=0.7)
    bottom += d.share.to_numpy()
ax.set_xticks(x)
ax.set_xticklabels([f"{lo + 1}-{hi}" for lo, hi in bins])
ax.set_ylim(0, 1.0 + 0.0)
ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2)
ax.set_ylabel("share of rule-content changes (unclassified omitted: 6)")
ax.set_title("a. What kind of exploration prompted rule change, by era", loc="left", fontsize=9.5)
ax.grid(axis="x", visible=False)

ax = axs[0, 1]
for g in G:
    cu = gm["n_" + g].cumsum().where(lambda v: v > 0)
    ok = cu.notna()
    s, _ = np.polyfit(np.log(gm.cum_end[ok]), np.log(cu[ok]), 1)
    ax.plot(gm.cum_end, cu, color=GCOL[g], lw=2, marker="o", ms=3, label=f"{g} (~M^{s:.2f})")
ax.set_xscale("log")
ax.set_yscale("log")
ax.legend(fontsize=7.5, loc="upper left")
ax.set_xlabel("cumulative men's matches played (log)")
ax.set_ylabel("cumulative changes since 1877 (log)")
ax.set_title("b. Accumulation of each group with matches played", loc="left", fontsize=9.5)

ax = axs[1, 0]
for i, g in enumerate(G):
    r = (gm["n_" + g] / gm.matches * 1000).to_numpy()
    ok = r > 0
    ax.scatter(gm.cum_end[ok], r[ok], s=22, color=GCOL[g], alpha=0.85)
    f = fit[(fit.group == g) & fit.x_variable.str.startswith("cumulative matches, per match, 26")].iloc[0]
    ax.text(0.02, 0.04 + 0.065 * i, f"{g}: rate per match ~ M^{f.exponent:.2f} [{f.ci_low:.2f}, {f.ci_high:.2f}] ({int(f.events)} events)", transform=ax.transAxes, color=GCOL[g], fontsize=7.8)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("cumulative men's matches at the later edition (log)")
ax.set_ylabel("changes per 1000 matches played (log)")
ax.set_title("c. Rate per match played", loc="left", fontsize=9.5)

ax = axs[1, 1]
w = 0.16
for i, g in enumerate(G):
    d = era[era.group == g]
    ax.bar(x + (i - 2) * w, d.share_v1_labelled, width=w, color=GCOL[g], label=g)
ax.set_xticks(x)
ax.set_xticklabels([f"{lo + 1}-{hi}" for lo, hi in bins])
n = era[era.group == "G1"].events_v1_labelled.to_numpy()
ax.set_ylabel("share of v1.0-labelled events only")
ax.set_title("d. Same shares using only events labelled under v1.0\n(n = " + ", ".join(str(int(v)) for v in n) + "; avoids the old-label vocabulary confound)", loc="left", fontsize=9.5)
ax.set_ylim(0, 0.68)
ax.legend(fontsize=7.5, ncol=5, loc="upper left")
ax.grid(axis="x", visible=False)
fig.tight_layout()
fig.savefig(REPO / "rule_changes/figures/forces/f12_dynamics_groups.png", dpi=170)
plt.close(fig)

print(ev.group.value_counts().to_dict())
print(era.pivot(index="group", columns="era", values="share").round(2).to_string())
print(era.pivot(index="group", columns="era", values="share_v1_labelled").round(2).to_string(), list(era[era.group == "G1"].events_v1_labelled))
print(fit.round(2).to_string())
print(sens.to_string())
