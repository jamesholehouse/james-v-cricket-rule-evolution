"""22_novel_situations.py - rules that respond to novel or unlegislated situations: how large a share of rule change, and how they grow with matches played.

    .venv/bin/python rule_changes/scripts/22_novel_situations.py

"Novel or unlegislated situation" categories (driver subtypes of rule_content events; tiers are cumulative):
  A core (owner's list)     gap_filling, single_incident, recurring_situation
  B + new player behaviour  bowling_innovation, tactic_abuse, equipment_exploit
  C + new outside conditions equipment_manufacture, medical_safety, dress_fashion
The tiers are proposals; TIERS below is the only place to change them.
Outputs: figures/forces/f11_novel_situations.{png,pdf}; data/final/novel_situations_by_era.csv, novel_situations_fits.csv.
Matches axis: cumulative men's matches (1877 on), so 26 of the 43 edition gaps; time axis: all 43 gaps.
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

TIERS = {
    "A: gap filling, single incident, recurring situation": ["gap_filling", "single_incident", "recurring_situation"],
    "B: A + new player behaviour (innovation, tactic abuse, equipment exploit)": ["gap_filling", "single_incident", "recurring_situation", "bowling_innovation", "tactic_abuse", "equipment_exploit"],
    "C: B + new outside conditions (equipment, medical, dress)": ["gap_filling", "single_incident", "recurring_situation", "bowling_innovation", "tactic_abuse", "equipment_exploit",
                                                                "equipment_manufacture", "medical_safety", "dress_fashion"],
}
TCOL = {"A": "#2a78d6", "B": "#3aa17e", "C": "#eb6834"}
SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "axes.axisbelow": True, "legend.frameon": False, "font.size": 9})

ev = pd.read_csv(REPO / "rule_changes/data/final/substantive_changes.csv", dtype=str, keep_default_na=False)
ev = ev[(ev.event_type != "renumbering") & (ev.form == "rule_content")].copy()
ev["end"] = ev.pair.str.split("_").str[1].astype(int)
ev["birth"] = ev.event_type.isin(["new_law", "new_provision"])
ev["new_scheme"] = ev.axes_label_source != "mapped from v0.4 labels"   # labelled under taxonomy v1.0 (owner or batch) rather than mapped from the older v0.4 labels
years = sorted(int(p.name.split("_")[0]) for p in (REPO / "data/datasets/rule_texts/processed").glob("*_processed.txt"))
words = {y: len((REPO / f"data/datasets/rule_texts/processed/{y}_processed.txt").read_text(errors="ignore").split()) for y in years}
mt = pd.read_csv(REPO / "data/datasets/num_matches/cumulative_matches_played.csv")
mt.columns = ["year", "cum"]
cm = lambda y: float(np.interp(y, mt.year, mt.cum)) if y >= mt.year.min() else np.nan
gaps = pd.DataFrame({"start": years[:-1], "end": years[1:]})
gaps["years"] = gaps.end - gaps.start
gaps["pair"] = gaps.start.astype(str) + "_" + gaps.end.astype(str)
gaps["words_start"] = gaps.start.map(words)
gaps["cum_start"] = gaps.start.map(cm)
gaps["cum_end"] = gaps.end.map(cm)
gaps["matches"] = gaps.cum_end - gaps.cum_start
gaps["n_all"] = gaps.pair.map(ev.groupby("pair").size()).fillna(0)
for key, subs in TIERS.items():
    t = key[0]
    sel = ev[ev.driver_subtype.isin(subs)]
    gaps["n_" + t] = gaps.pair.map(sel.groupby("pair").size()).fillna(0)
    gaps["rest_" + t] = gaps.n_all - gaps["n_" + t]
ns = ev[ev.new_scheme]
gaps["n_all_ns"] = gaps.pair.map(ns.groupby("pair").size()).fillna(0)
gaps["n_A_ns"] = gaps.pair.map(ns[ns.driver_subtype.isin(TIERS[list(TIERS)[0]])].groupby("pair").size()).fillna(0)
gm = gaps[gaps.matches.notna() & (gaps.matches > 0)].copy()

# ---------------------------------------------------------------- tables
bins = [(1744, 1830), (1830, 1884), (1884, 1932), (1932, 1980), (1980, 2000), (2000, 2020)]
rows = []
for lo, hi in bins:
    g = ev[(ev.end > lo) & (ev.end <= hi)]
    for key, subs in TIERS.items():
        k = int(g.driver_subtype.isin(subs).sum())
        b = g[g.birth]
        kb = int(b.driver_subtype.isin(subs).sum())
        gn = g[g.new_scheme]
        rows.append({"era": f"{lo + 1}-{hi}", "tier": key[0], "rule_content_events": len(g), "in_tier": k, "share": k / len(g) if len(g) else np.nan,
                     "events_new_scheme": len(gn), "share_new_scheme": gn.driver_subtype.isin(subs).mean() if len(gn) else np.nan,
                     "additions": len(b), "additions_in_tier": kb, "additions_share": kb / len(b) if len(b) else np.nan})
era_tab = pd.DataFrame(rows)
era_tab.to_csv(REPO / "rule_changes/data/final/novel_situations_by_era.csv", index=False)


def poisson(y, x, yrs):
    X = pd.DataFrame({"const": 1.0, "lx": np.log(np.asarray(x, float))})
    m = sm.GLM(np.asarray(y, float), X, family=sm.families.Poisson(), offset=np.log(np.asarray(yrs, float))).fit(cov_type="HC1")
    ci = m.conf_int().loc["lx"]
    return m.params["lx"], ci[0], ci[1]


fits = []
for key in TIERS:
    t = key[0]
    for name, col in ((f"tier {t}", "n_" + t), (f"not tier {t}", "rest_" + t)):
        e, lo, hi = poisson(gaps[col], gaps.words_start, gaps.years)
        fits.append((name, "rulebook size (words), 43 gaps", int(gaps[col].sum()), e, lo, hi))
        e, lo, hi = poisson(gm[col], gm.cum_start.clip(lower=1), gm.matches)
        fits.append((name, "cumulative matches at start, per match played, 26 gaps", int(gm[col].sum()), e, lo, hi))
fit_tab = pd.DataFrame(fits, columns=["group", "x_variable", "events", "exponent", "ci_low", "ci_high"])
fit_tab.to_csv(REPO / "rule_changes/data/final/novel_situations_fits.csv", index=False)

# ---------------------------------------------------------------- figure
fig, axs = plt.subplots(2, 2, figsize=(13, 9.5))
ax = axs[0, 0]
w = 0.26
for i, key in enumerate(TIERS):
    t = key[0]
    d = era_tab[era_tab.tier == t]
    ax.bar(np.arange(len(bins)) + (i - 1) * w, d.share, width=w, color=TCOL[t], label={"A": "A: gap filling, single incident, recurring situation", "B": "B: A + player innovation, tactic abuse, equipment exploit", "C": "C: B + equipment, medical, dress"}[key[0]])
    if t == "A":
        for j, r in enumerate(d.itertuples()):
            ax.text(j + (i - 1) * w, r.share + 0.01, f"{r.in_tier}/{r.rule_content_events}", ha="center", fontsize=6.5, color=INK2)
tot = {key[0]: ev.driver_subtype.isin(subs).mean() for key, subs in TIERS.items()}
dA = era_tab[era_tab.tier == "A"]
ax.scatter(np.arange(len(bins)) - w, dA.share_new_scheme, marker="D", s=26, color=INK, zorder=4, label="tier A among events labelled under v1.0 only (n per era in table)")
ax.set_xticks(range(len(bins)))
ax.set_xticklabels([f"{lo + 1}-{hi}" for lo, hi in bins])
ax.legend(fontsize=6.8, loc="upper left")
ax.set_ylabel("share of rule-content changes")
ax.set_title(f"a. Share of rule change that responds to novel situations\n(whole period: A {tot['A']:.0%}, B {tot['B']:.0%}, C {tot['C']:.0%}; labels: tier A count / events)", loc="left", fontsize=9.5)
ax.grid(axis="x", visible=False)

ax = axs[0, 1]
for key in TIERS:
    t = key[0]
    cu = gm["n_" + t].cumsum()
    cu = cu.where(cu > 0)
    ok = cu.notna()
    ax.plot(gm.cum_end, cu, color=TCOL[t], lw=2, marker="o", ms=3, label=f"tier {t}")
    s, b = np.polyfit(np.log(gm.cum_end[ok]), np.log(cu[ok]), 1)
    ax.text(gm.cum_end.iloc[-1] * 1.08, cu.iloc[-1], f"~M^{s:.2f}", color=TCOL[t], fontsize=8, va="center")
cr = gm.n_all.cumsum()
s, b = np.polyfit(np.log(gm.cum_end), np.log(cr.where(cr > 0).fillna(1)), 1)
ax.plot(gm.cum_end, cr, color=MUTED, lw=1.4, ls="--", label="all rule-content changes")
ax.text(gm.cum_end.iloc[-1] * 1.08, cr.iloc[-1], f"~M^{s:.2f}", color=MUTED, fontsize=8, va="center")
for col, c_, lab in (("n_A_ns", TCOL["A"], "tier A, v1.0-labelled events only"), ("n_all_ns", INK, "all rule-content, v1.0-labelled events only")):
    cu = gm[col].cumsum().where(lambda v: v > 0)
    ok = cu.notna()
    sl, _ = np.polyfit(np.log(gm.cum_end[ok]), np.log(cu[ok]), 1)
    ax.plot(gm.cum_end, cu, color=c_, lw=1.2, ls=":", label=f"{lab} (~M^{sl:.2f})")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(None, gm.cum_end.max() * 3)
ax.legend(fontsize=7, loc="upper left")
ax.set_xlabel("cumulative men's matches played (log)")
ax.set_ylabel("cumulative changes since 1877 (log)")
ax.set_title("b. How novel-situation rules accumulate with matches played", loc="left", fontsize=9.5)

ax = axs[1, 0]
for key in TIERS:
    t = key[0]
    r = (gm["n_" + t] / gm.matches * 1000).to_numpy()
    ok = r > 0
    ax.scatter(gm.cum_end[ok], r[ok], s=26, color=TCOL[t], alpha=0.85, label=f"tier {t}")
    ex = fit_tab[(fit_tab.group == f"tier {t}") & (fit_tab.x_variable.str.startswith("cumulative"))].iloc[0]
    ax.text(0.02, 0.06 + 0.07 * "ABC".index(t), f"tier {t}: rate per match ~ M^{ex.exponent:.2f} [{ex.ci_low:.2f}, {ex.ci_high:.2f}] (Poisson, {int(ex.events)} events)", transform=ax.transAxes, color=TCOL[t], fontsize=8)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("cumulative men's matches at the later edition (log)")
ax.set_ylabel("changes per 1000 matches played in the gap (log)")
ax.set_title("c. Rate of novel-situation rules per match played", loc="left", fontsize=9.5)
ax.legend(fontsize=8, loc="upper right")

ax = axs[1, 1]
core = ["gap_filling", "recurring_situation", "single_incident", "tactic_abuse", "bowling_innovation", "equipment_exploit", "equipment_manufacture", "medical_safety"]
cmap = plt.get_cmap("tab10")
yr = np.array(years)
for i, sname in enumerate(core):
    c = ev[ev.driver_subtype == sname].groupby("end").size().reindex(years, fill_value=0).cumsum()
    ax.plot(yr, c.to_numpy(), color=cmap(i), lw=1.8, label=f"{sname} ({int(c.iloc[-1])})")
ax.legend(fontsize=7, ncol=2, loc="upper left")
ax.set_xlabel("year")
ax.set_ylabel("cumulative changes")
ax.set_title("d. The individual categories through time", loc="left", fontsize=9.5)
fig.tight_layout()
fig.savefig(REPO / "rule_changes/figures/forces/f11_novel_situations.png", dpi=170)
plt.close(fig)

print(era_tab[era_tab.tier == "A"].round(2).to_string())
print({k[0]: round(v, 3) for k, v in zip(TIERS, [ev.driver_subtype.isin(s).mean() for s in TIERS.values()])})
print(fit_tab.round(2).to_string())
print("tier A events:", int(gaps.n_A.sum()), "B:", int(gaps.n_B.sum()), "C:", int(gaps.n_C.sum()), "| additions in tier A:", int(ev[ev.birth].driver_subtype.isin(TIERS[list(TIERS)[0]]).sum()), "of", int(ev.birth.sum()))
for col in ["n_A", "n_B", "n_C", "n_all", "n_A_ns", "n_all_ns"]:
    cu = gm[col].cumsum().where(lambda v: v > 0)
    ok = cu.notna()
    sl, _ = np.polyfit(np.log(gm.cum_end[ok]), np.log(cu[ok]), 1)
    print("cumulative scaling vs matches", col, round(sl, 2), "events since 1877:", int(gm[col].sum()))
