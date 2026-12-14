"""21_sensitivity.py - how much do the headline results depend on our definitions and conventions?

    .venv/bin/python rule_changes/scripts/21_sensitivity.py

Each scenario changes ONE convention (how origin is derived from driver, which events count as rule content, which labels are trusted, which gaps are used)
and recomputes the headline quantities. The baseline is the dataset as committed. Outputs:
  data/final/sensitivity_scenarios.csv   one row per scenario (counts and shares by origin, exogenous share of known origin, play:exogenous ratio,
                                         density exponents on rulebook size for play and exogenous changes, share of net text growth by origin)
  data/final/sensitivity_noise.csv       Monte Carlo: random misclassification of the batch labels
  figures/forces/f10_sensitivity.{png,pdf}
Scenarios are PROPOSALS for the owner to accept, edit or drop; see the list in SCENARIOS and in NOVELTY_AND_NARRATIVES.md.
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

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
rng = np.random.default_rng(20261214)

ev = pd.read_csv(REPO / "rule_changes/data/final/substantive_changes.csv", dtype=str, keep_default_na=False)
ev = ev[ev.event_type != "renumbering"].copy()
ev["start"] = ev.pair.str.split("_").str[0].astype(int)
ev["end"] = ev.pair.str.split("_").str[1].astype(int)
chars = {}
for f in (REPO / "rule_changes/data/events").glob("*.jsonl"):
    for line in open(f):
        e = json.loads(line)
        chars[e["event_id"]] = (e.get("chars_new") or 0) - (e.get("chars_old") or 0)
ev["net_chars"] = ev.event_id.map(chars).fillna(0)
years = sorted(int(p.name.split("_")[0]) for p in (REPO / "data/datasets/rule_texts/processed").glob("*_processed.txt"))
words = {y: len((REPO / f"data/datasets/rule_texts/processed/{y}_processed.txt").read_text(errors="ignore").split()) for y in years}
gaps = pd.DataFrame({"start": years[:-1], "end": years[1:]})
gaps["years"] = gaps.end - gaps.start
gaps["words_start"] = gaps.start.map(words)
gaps["pair"] = gaps.start.astype(str) + "_" + gaps.end.astype(str)

ORIGINS = ["endogenous_play", "endogenous_rulebook", "exogenous", "unknown"]
RECODIFICATION_END = {1835, 1884, 1947, 1980, 2000, 2010, 2017}


# ---------------------------------------------------------------- origin conventions: functions (row -> origin)
def base(r):
    return r.origin


def make_override(cond, new):
    def f(r):
        return new if cond(r) else r.origin
    return f


is_ground = lambda r: r.driver_subtype == "ground_and_pitch"
is_authority = lambda r: r.driver_subtype == "fairness_spirit" and r.driver_secondary_subtype == "clarification_umpire_workability"

ORIGIN_SCENARIOS = {
    "baseline": base,
    "ground_and_pitch -> all exogenous (v1 default before 2026-12-13)": make_override(is_ground, "exogenous"),
    "ground_and_pitch -> all endogenous play (no weather exceptions)": make_override(is_ground, "endogenous_play"),
    "fairness_spirit -> unknown origin": make_override(lambda r: r.driver_subtype == "fairness_spirit", "unknown"),
    "authority transfers -> editorial (rulebook)": make_override(is_authority, "endogenous_rulebook"),
    "avoid_draws/quality_of_play/elasticity -> endogenous play": make_override(lambda r: r.driver_subtype in {"avoid_draws", "quality_of_play", "elasticity_for_conditions"}, "endogenous_play"),
    "avoid_draws/quality_of_play/elasticity -> exogenous": make_override(lambda r: r.driver_subtype in {"avoid_draws", "quality_of_play", "elasticity_for_conditions"}, "exogenous"),
    "economic drivers -> endogenous play": make_override(lambda r: r.driver == "economic", "endogenous_play"),
    "medical_safety -> all exogenous (no player-created exception)": make_override(lambda r: r.driver_subtype == "medical_safety", "exogenous"),
    "gap_filling -> endogenous play (gaps arise from play)": make_override(lambda r: r.driver_subtype == "gap_filling", "endogenous_play"),
    "consequential and conflict_resolution -> unknown": make_override(lambda r: r.driver_subtype in {"consequential", "conflict_resolution"}, "unknown"),
    "all unknown origins -> endogenous play (upper bound for play)": make_override(lambda r: r.origin == "unknown", "endogenous_play"),
    "all unknown origins -> exogenous (upper bound for exogenous)": make_override(lambda r: r.origin == "unknown", "exogenous"),
}

# ---------------------------------------------------------------- event-set scenarios (which events count as rule content) and trust scenarios
RC = ev[ev.form == "rule_content"]
SET_SCENARIOS = {
    "strict rule content: drop rewordings and relocations": lambda d: d[~d.event_type.isin(["rewording", "relocation"])],
    "drop recodification gaps (1835, 1884, 1947, 1980, 2000, 2010, 2017)": lambda d: d[~d.end.isin(RECODIFICATION_END)],
    "drop events with a 'suspect' integrity check (19)": lambda d: d[d.integrity != "suspect"],
    "trusted subset (owner-labelled or stated cause)": lambda d: d[d.axes_label_source.str.startswith("owner") | (d.basis == "stated")],
    "drop Claude batch labels (inferred_batch_*)": lambda d: d[~d.axes_label_source.str.startswith("inferred_batch")],
    "only events with confidence medium or high": lambda d: d[d.confidence.isin(["medium", "high"])],
    "causal core only (play, external, economic drivers)": lambda d: d[d.driver.isin(["on_field_play", "external", "economic"])],
}


def poisson_exp(counts_by_pair, y_mask=None):
    g = gaps.copy()
    g["n"] = g.pair.map(counts_by_pair).fillna(0)
    if g.n.sum() < 5:
        return np.nan, np.nan, np.nan
    X = pd.DataFrame({"const": 1.0, "logdens": np.log(g.words_start.astype(float))})
    try:
        m = sm.GLM(g.n.to_numpy(float), X, family=sm.families.Poisson(), offset=np.log(g.years.to_numpy(float))).fit(cov_type="HC1")
        ci = m.conf_int().loc["logdens"]
        return m.params["logdens"], ci[0], ci[1]
    except Exception:
        return np.nan, np.nan, np.nan


def summarise(d, origins):
    d = d.assign(o=origins)
    n = len(d)
    c = d.o.value_counts()
    known = n - c.get("unknown", 0)
    row = {"n_events": n}
    for o in ORIGINS:
        row["n_" + o] = int(c.get(o, 0))
        row["share_" + o] = c.get(o, 0) / n if n else np.nan
    row["exogenous_share_of_known"] = c.get("exogenous", 0) / known if known else np.nan
    row["play_to_exogenous"] = c.get("endogenous_play", 0) / c.get("exogenous", 1) if c.get("exogenous", 0) else np.nan
    pos = d[d.net_chars > 0]
    tot = pos.net_chars.sum()
    for o in ORIGINS[:3]:
        row["growth_share_" + o] = pos[pos.o == o].net_chars.sum() / tot if tot else np.nan
    for o, tag in (("endogenous_play", "play"), ("exogenous", "exogenous")):
        e, lo, hi = poisson_exp(d[d.o == o].groupby("pair").size())
        row[f"density_exp_{tag}"], row[f"density_lo_{tag}"], row[f"density_hi_{tag}"] = e, lo, hi
    e, lo, hi = poisson_exp(d.groupby("pair").size())
    row["density_exp_all"], row["density_lo_all"], row["density_hi_all"] = e, lo, hi
    return row


rows = []
for name, fn in ORIGIN_SCENARIOS.items():
    o = RC.apply(fn, axis=1)
    r = summarise(RC, o)
    r.update({"kind": "origin convention", "scenario": name})
    rows.append(r)
for name, fn in SET_SCENARIOS.items():
    sub = fn(RC)
    r = summarise(sub, sub.origin)
    r.update({"kind": "event set / trust", "scenario": name})
    rows.append(r)
tab = pd.DataFrame(rows)
front = ["kind", "scenario", "n_events"]
tab = tab[front + [c for c in tab.columns if c not in front]]
tab.to_csv(REPO / "rule_changes/data/final/sensitivity_scenarios.csv", index=False)

# ---------------------------------------------------------------- Monte Carlo: random misclassification of the batch labels
# NOTE: labels are re-drawn from the observed origin marginals, so this measures random error only. It cannot show systematic bias
# (e.g. a convention applied the same way to every event), which is what the scenarios above test.
batch = RC.axes_label_source.str.startswith("inferred_batch").to_numpy()
marg = RC.origin.value_counts(normalize=True).reindex(ORIGINS).fillna(0).to_numpy()
noise_rows = []
for p in (0.2, 0.35, 0.5):
    sims = []
    for _ in range(1000):
        o = RC.origin.to_numpy().copy()
        flip = batch & (rng.random(len(o)) < p)
        o[flip] = rng.choice(ORIGINS, size=flip.sum(), p=marg)
        c = pd.Series(o).value_counts()
        n = len(o)
        known = n - c.get("unknown", 0)
        sims.append([c.get(k, 0) / n for k in ORIGINS] + [c.get("exogenous", 0) / known, c.get("endogenous_play", 0) / max(c.get("exogenous", 1), 1)])
    sims = np.array(sims)
    for j, k in enumerate(ORIGINS + ["exogenous_share_of_known", "play_to_exogenous"]):
        noise_rows.append({"flip_probability_of_batch_labels": p, "quantity": k, "mean": sims[:, j].mean(), "lo95": np.percentile(sims[:, j], 2.5), "hi95": np.percentile(sims[:, j], 97.5)})
pd.DataFrame(noise_rows).to_csv(REPO / "rule_changes/data/final/sensitivity_noise.csv", index=False)

# ---------------------------------------------------------------- figure
SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
OCOL = {"endogenous_play": "#2a78d6", "endogenous_rulebook": "#9b9a93", "exogenous": "#eb6834", "unknown": "#dcdad2"}
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "axes.axisbelow": True, "font.size": 8.5})
t = tab.reset_index(drop=True)
fig, axs = plt.subplots(1, 3, figsize=(16, 7.4), gridspec_kw={"width_ratios": [1.7, 1, 1]})
ypos = np.arange(len(t))[::-1]
ax = axs[0]
for o in ORIGINS[:3]:
    ax.scatter(t["share_" + o], ypos, s=30, color=OCOL[o], label=o.replace("_", " "), zorder=3)
base_i = 0
for o in ORIGINS[:3]:
    ax.axvline(t.loc[base_i, "share_" + o], color=OCOL[o], lw=0.8, ls=":")
ax.set_yticks(ypos)
ax.set_yticklabels(list(t.scenario), fontsize=7.5)
h_, l_ = ax.get_legend_handles_labels()
fig.legend(h_, l_, loc="upper center", ncol=3, fontsize=9, frameon=False, bbox_to_anchor=(0.4, 1.0))
ax.set_xlabel("share of rule-content events")
ax.set_title("a. Origin shares under each scenario (dotted: baseline)", loc="left", fontsize=10)
ax.grid(axis="y", visible=False)
ax = axs[1]
ax.scatter(t.exogenous_share_of_known, ypos, s=30, color=OCOL["exogenous"], zorder=3)
ax.axvline(t.loc[base_i, "exogenous_share_of_known"], color=OCOL["exogenous"], lw=0.8, ls=":")
ax.set_yticks(ypos)
ax.set_yticklabels([])
ax.set_xlabel("exogenous share of known-origin events")
ax.set_title("b. Exogenous share", loc="left", fontsize=10)
ax.grid(axis="y", visible=False)
ax = axs[2]
for o, off in (("play", 0.15), ("exogenous", -0.15)):
    col = OCOL["endogenous_play" if o == "play" else "exogenous"]
    ok = t["density_exp_" + o].notna()
    ax.errorbar(t.loc[ok, "density_exp_" + o], ypos[ok.to_numpy()] + off, xerr=[t.loc[ok, "density_exp_" + o] - t.loc[ok, "density_lo_" + o], t.loc[ok, "density_hi_" + o] - t.loc[ok, "density_exp_" + o]],
                fmt="o", ms=3.5, color=col, lw=0.9, capsize=1.5, label=o)
ax.axvline(0, color=AXIS, lw=1)
ax.set_yticks(ypos)
ax.set_yticklabels([])
ax.legend(fontsize=7.5, loc="lower left")
ax.set_xlabel("density exponent on rulebook size (95% CI)")
ax.set_title("c. Rate of change vs rulebook size", loc="left", fontsize=10)
ax.grid(axis="y", visible=False)
fig.tight_layout(rect=(0, 0, 1, 0.96))
fig.savefig(REPO / "rule_changes/figures/forces/f10_sensitivity.png", dpi=170, bbox_inches="tight")
plt.close(fig)

pd.set_option("display.width", 250)
print(t[["scenario", "n_events", "share_endogenous_play", "share_endogenous_rulebook", "share_exogenous", "exogenous_share_of_known", "play_to_exogenous", "density_exp_all"]].round(3).to_string())
print(pd.DataFrame(noise_rows).round(3).to_string())
