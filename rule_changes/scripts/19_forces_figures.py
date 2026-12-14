"""19_forces_figures.py - what drove the evolution of the Laws, on a time axis and a matches axis (taxonomy v1.0: form, driver, origin).

    .venv/bin/python rule_changes/scripts/19_forces_figures.py

Inputs : data/final/substantive_changes.csv (labelled events), data/datasets/rule_texts/processed/<year>_processed.txt (edition sizes),
         data/datasets/num_matches/cumulative_matches_played.csv (cumulative men's matches, from 1877).
Outputs: figures/forces/f1..f7 *.png and data/final/forces_by_era.csv, forces_by_gap.csv, forces_fits.csv.
Unit: one edition gap (pair). An event is plotted at the later edition's year; rates are per year of gap, or per 1000 matches played in the gap
(only for gaps that end in 1877 or later, so 28 editions have a matches axis). "Forces" = rule_content events only (restructures and
wording events change the text without changing what the rules require; law renumbering rows are excluded).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401  (also writes vector PDFs, PNG at >= 300 dpi)
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
OUT = ROOT / "figures/forces"
OUT.mkdir(parents=True, exist_ok=True)

SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": AXIS, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "legend.frameon": False, "font.size": 9})

ORIGINS = ["endogenous_play", "endogenous_rulebook", "exogenous", "unknown"]
OCOL = {"endogenous_play": "#2a78d6", "endogenous_rulebook": "#9b9a93", "exogenous": "#eb6834", "unknown": "#dcdad2"}
OLAB = {"endogenous_play": "endogenous: play", "endogenous_rulebook": "endogenous: rulebook", "exogenous": "exogenous", "unknown": "unknown"}
DRIVERS = ["on_field_play", "rule_interaction", "editorial", "external", "economic", "unknown"]
DCOL = {"on_field_play": "#2a78d6", "rule_interaction": "#3aa17e", "editorial": "#9b9a93", "external": "#eb6834", "economic": "#c9a227", "unknown": "#dcdad2"}
DLAB = {"on_field_play": "on-field play", "rule_interaction": "rule interaction", "editorial": "editorial", "external": "external force",
        "economic": "economic", "unknown": "unknown"}


# ---------------------------------------------------------------- data
ev = pd.read_csv(REPO / "rule_changes/data/final/substantive_changes.csv", dtype=str, keep_default_na=False)
ev = ev[ev.event_type != "renumbering"].copy()
ev["start"] = ev.pair.str.split("_").str[0].astype(int)
ev["end"] = ev.pair.str.split("_").str[1].astype(int)
ev["years"] = ev.end - ev.start

years = sorted(int(p.name.split("_")[0]) for p in (REPO / "data/datasets/rule_texts/processed").glob("*_processed.txt"))
words = {y: len((REPO / f"data/datasets/rule_texts/processed/{y}_processed.txt").read_text(errors="ignore").split()) for y in years}
mt = pd.read_csv(REPO / "data/datasets/num_matches/cumulative_matches_played.csv")
mt.columns = ["year", "cum"]


def cum_matches(y):
    return float(np.interp(y, mt.year, mt.cum)) if y >= mt.year.min() else np.nan


gaps = pd.DataFrame({"start": years[:-1], "end": years[1:]})
gaps["years"] = gaps.end - gaps.start
gaps["words_start"] = gaps.start.map(words)
gaps["words_end"] = gaps.end.map(words)
gaps["cum_start"] = gaps.start.map(cum_matches)
gaps["cum_end"] = gaps.end.map(cum_matches)
gaps["matches"] = gaps.cum_end - gaps.cum_start
gaps["pair"] = gaps.start.astype(str) + "_" + gaps.end.astype(str)
rc = ev[ev.form == "rule_content"]
for o in ORIGINS:
    gaps["n_" + o] = gaps.pair.map(rc[rc.origin == o].groupby("pair").size()).fillna(0).astype(int)
for d in DRIVERS:
    gaps["d_" + d] = gaps.pair.map(rc[rc.driver == d].groupby("pair").size()).fillna(0).astype(int)
gaps["n_rule_content"] = gaps[["n_" + o for o in ORIGINS]].sum(axis=1)
births = rc[rc.event_type.isin(["new_law", "new_provision"])]
gaps["n_births"] = gaps.pair.map(births.groupby("pair").size()).fillna(0).astype(int)
for f in ("restructure", "wording"):
    gaps["n_" + f] = gaps.pair.map(ev[ev.form == f].groupby("pair").size()).fillna(0).astype(int)
gaps.to_csv(REPO / "rule_changes/data/final/forces_by_gap.csv", index=False)


def style(ax, xl, yl, title=None):
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    if title:
        ax.set_title(title, loc="left", fontsize=10, color=INK)


# ---------------------------------------------------------------- f1: forces through time
fig, axs = plt.subplots(2, 1, figsize=(11, 7.5), gridspec_kw={"height_ratios": [1.3, 1]})
ax = axs[0]
bottom = np.zeros(len(gaps))
wid = np.maximum(gaps.years * 0.8, 1.2)
for o in ORIGINS:
    v = (gaps["n_" + o] / gaps.years).to_numpy()
    ax.bar(gaps.end, v, bottom=bottom, width=wid, color=OCOL[o], label=OLAB[o], linewidth=0)
    bottom += v
ax.legend(ncol=4, loc="upper left")
style(ax, "year of the later edition", "rule-content changes per year", "Rule-content changes per year of gap, by origin")
for y, t in [(1884, "1884"), (1947, "1947"), (1980, "1980"), (2000, "2000"), (2017, "2017")]:
    ax.axvline(y, color=AXIS, lw=0.8, ls=":")
bins = [(1744, 1800), (1800, 1850), (1850, 1900), (1900, 1950), (1950, 1980), (1980, 2000), (2000, 2020)]
shares = np.array([[(rc[(rc.end >= lo) & (rc.end < hi)].origin == o).sum() for o in ORIGINS] for lo, hi in bins], float)
tot = shares.sum(axis=1, keepdims=True)
ax = axs[1]
bottom = np.zeros(len(bins))
for i, o in enumerate(ORIGINS):
    v = shares[:, i] / tot[:, 0]
    ax.bar(range(len(bins)), v, bottom=bottom, color=OCOL[o], label=OLAB[o], width=0.7)
    for j, (vv, bb) in enumerate(zip(v, bottom)):
        if vv > 0.07:
            ax.text(j, bb + vv / 2, f"{int(shares[j, i])}", ha="center", va="center", fontsize=7, color="white" if o == "endogenous_play" else INK)
    bottom += v
ax.set_xticks(range(len(bins)))
ax.set_xticklabels([f"{lo}-{hi - 1}\nn={int(t)}" for (lo, hi), t in zip(bins, tot[:, 0])])
style(ax, "", "share of rule-content changes", "Where the cause lies, by era (counts in bars)")
ax.grid(False)
fig.tight_layout()
fig.savefig(OUT / "f1_origin_through_time.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- f2: forces vs matches
gm = gaps[gaps.matches.notna() & (gaps.matches > 0)].copy()
fig, axs = plt.subplots(1, 3, figsize=(14, 4.6))
ax = axs[0]
for o in ORIGINS[:3]:
    r = (gm["n_" + o] / gm.matches * 1000).to_numpy()
    k = r > 0
    ax.scatter(gm.cum_end[k], r[k], s=22, color=OCOL[o], alpha=0.85, label=OLAB[o])
rt = (gm.n_rule_content / gm.matches * 1000).to_numpy()
ax.plot(gm.cum_end[rt > 0], rt[rt > 0], color=INK2, lw=1, alpha=0.6, label="all rule-content")
ax.set_xscale("log")
ax.set_yscale("log")
ax.legend(fontsize=7, loc="upper right")
style(ax, "cumulative men's matches at the later edition (log)", "changes per 1000 matches played in the gap (log)", "a. Rate of change per match played")
ax = axs[1]
for o in ORIGINS[:3]:
    cu = gm["n_" + o].cumsum()
    cu = cu.where(cu > 0)
    ax.plot(gm.cum_end, cu, color=OCOL[o], lw=2, marker="o", ms=3, label=OLAB[o])
    ok = cu.notna()
    s, b = np.polyfit(np.log(gm.cum_end[ok]), np.log(cu[ok]), 1)
    ax.text(gm.cum_end.iloc[-1] * 1.08, cu.iloc[-1], f"~M^{s:.2f}", color=OCOL[o], fontsize=8, va="center")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(None, gm.cum_end.max() * 3)
ax.legend(fontsize=7, loc="upper left")
style(ax, "cumulative men's matches played (log)", "cumulative rule-content changes since 1877 (log)", "b. Accumulation against matches")
ax = axs[2]
ax.plot(gaps.end, gaps.words_end, color=INK2, lw=2, marker="o", ms=3)
ax2 = ax.twinx()
ax2.plot(gaps.end, gaps.n_rule_content.cumsum(), color="#2a78d6", lw=2)
ax2.grid(False)
ax2.spines["right"].set_visible(True)
ax2.set_ylabel("cumulative rule-content changes (blue)", color="#2a78d6")
style(ax, "year", "words in the edition (grey)", "c. Rulebook size and cumulative change on a time axis")
fig.tight_layout()
fig.savefig(OUT / "f2_forces_vs_matches.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- f3: what the forces are (driver subtypes)
sub = rc[rc.driver != "unknown"].groupby(["driver", "driver_subtype"]).size().reset_index(name="n")
sub["rank"] = sub.driver.map({d: i for i, d in enumerate(DRIVERS)})
sub = sub.sort_values(["rank", "n"], ascending=[True, False]).reset_index(drop=True)
fig, ax = plt.subplots(figsize=(10, 8.5))
ypos = np.arange(len(sub))[::-1]
for y, r in zip(ypos, sub.itertuples()):
    mix = rc[(rc.driver == r.driver) & (rc.driver_subtype == r.driver_subtype)].origin.value_counts()
    left = 0
    for o in ORIGINS:
        k = int(mix.get(o, 0))
        if k:
            ax.barh(y, k, left=left, color=OCOL[o], height=0.72, linewidth=0)
            left += k
    ax.text(left + 1.5, y, str(r.n), va="center", fontsize=8, color=INK2)
ax.set_yticks(ypos)
ax.set_yticklabels([f"{DLAB[r.driver]}: {r.driver_subtype}" for r in sub.itertuples()], fontsize=8)
ax.legend([plt.Rectangle((0, 0), 1, 1, color=OCOL[o]) for o in ORIGINS], [OLAB[o] for o in ORIGINS], loc="lower right")
ax.grid(axis="y", visible=False)
style(ax, "number of rule-content changes", "", f"What prompted {int(sub.n.sum())} rule-content changes: driver subtype, shaded by origin")
fig.tight_layout()
fig.savefig(OUT / "f3_driver_subtypes.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- f4: driver heat map by era
eras = [(1744, 1830), (1830, 1884), (1884, 1932), (1932, 1980), (1980, 2000), (2000, 2020)]
subs = list(sub[["driver", "driver_subtype"]].itertuples(index=False, name=None))
M = np.zeros((len(subs), len(eras)))
for j, (lo, hi) in enumerate(eras):
    g = rc[(rc.end > lo) & (rc.end <= hi)]
    for i, (d, s) in enumerate(subs):
        M[i, j] = ((g.driver == d) & (g.driver_subtype == s)).sum()
fig, ax = plt.subplots(figsize=(8.5, 8.5))
ax.imshow(M, cmap="Blues", aspect="auto")
ax.set_xticks(range(len(eras)))
ax.set_xticklabels([f"{lo + 1}-{hi}" for lo, hi in eras])
ax.set_yticks(range(len(subs)))
ax.set_yticklabels([f"{DLAB[d]}: {s}" for d, s in subs], fontsize=7.5)
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        if M[i, j]:
            ax.text(j, i, int(M[i, j]), ha="center", va="center", fontsize=7, color="white" if M[i, j] > M.max() * 0.5 else INK)
ax.grid(False)
ax.set_title("Which forces acted when: rule-content changes by driver subtype and era (counts)", loc="left", fontsize=10)
fig.tight_layout()
fig.savefig(OUT / "f4_driver_by_era.png", dpi=170)
plt.close(fig)


# ---------------------------------------------------------------- f5: Schulz-style density dependence by origin
def poisson(y, dens, yrs):
    X = pd.DataFrame({"const": 1.0, "logdens": np.log(np.asarray(dens, float))})
    m = sm.GLM(np.asarray(y, float), X, family=sm.families.Poisson(), offset=np.log(np.asarray(yrs, float))).fit(cov_type="HC1")
    ci = m.conf_int().loc["logdens"]
    return m.params["logdens"], ci[0], ci[1], m.pvalues["logdens"]


rows = []
groups = {"all rule-content": "n_rule_content", "births (new Law or provision)": "n_births", "endogenous: play": "n_endogenous_play",
          "endogenous: rulebook": "n_endogenous_rulebook", "exogenous": "n_exogenous"}
for name, col in groups.items():
    s, lo, hi, p = poisson(gaps[col], gaps.words_start, gaps.years)
    rows.append((name, "words in previous edition", len(gaps), int(gaps[col].sum()), s, lo, hi, p))
    if gm[col].sum() > 0:
        s2, lo2, hi2, p2 = poisson(gm[col], gm.cum_start.clip(lower=1), gm.years)
        rows.append((name, "cumulative matches at start", len(gm), int(gm[col].sum()), s2, lo2, hi2, p2))
fits = pd.DataFrame(rows, columns=["outcome", "x_variable", "gaps", "events", "exponent", "ci_low", "ci_high", "p"])
fits.to_csv(REPO / "rule_changes/data/final/forces_fits.csv", index=False)
fig, axs = plt.subplots(1, 3, figsize=(14, 4.8))
ax = axs[0]
for o in ORIGINS[:3]:
    rr = (gaps["n_" + o] / gaps.years).to_numpy()
    ax.scatter(gaps.words_start[rr > 0], rr[rr > 0], s=18, color=OCOL[o], alpha=0.75, label=OLAB[o])
ax.set_xscale("log")
ax.set_yscale("log")
ax.legend(fontsize=7)
style(ax, "words in the previous edition (log)", "changes per year (log; gaps with none omitted)", "a. Rate of change vs size of the rulebook")
for ax, xv, ttl, xl in ((axs[1], "words in previous edition", "b. Schulz-style exponent on rulebook size\n0 = constant rate, 1 = proportional to size", "density exponent (95% CI)"),
                        (axs[2], "cumulative matches at start", "c. Same, against cumulative matches\n(1877 on)", "exponent on matches played (95% CI)")):
    sel = fits[fits.x_variable == xv].reset_index(drop=True)
    ypos = np.arange(len(sel))[::-1]
    ax.errorbar(sel.exponent, ypos, xerr=[sel.exponent - sel.ci_low, sel.ci_high - sel.exponent], fmt="o", color=INK2, capsize=3)
    ax.axvline(0, color=AXIS, lw=1)
    ax.set_yticks(ypos)
    ax.set_yticklabels([f"{r.outcome}\n(n={r.events})" for r in sel.itertuples()], fontsize=7.5)
    ax.grid(axis="y", visible=False)
    style(ax, xl, "", ttl)
fig.tight_layout()
fig.savefig(OUT / "f5_density_by_origin.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- f6: model-system regularities
fig, axs = plt.subplots(2, 2, figsize=(11.5, 8))
yy = np.array(years)
ww = np.array([words[y] for y in years], float)
ax = axs[0, 0]
ax.plot(yy, ww, "o-", color=INK2, ms=3)
gt, bt = np.polyfit(yy, np.log(ww), 1)
ax.plot(yy, np.exp(bt + gt * yy), color="#eb6834", lw=1.2, ls="--", label=f"exponential, doubling time {np.log(2) / gt:.0f} years")
ax.set_yscale("log")
ax.legend(fontsize=8)
style(ax, "year", "words in the rulebook (log)", "a. The rulebook grows exponentially in time")
ax = axs[0, 1]
cm_all = np.array([cum_matches(y) for y in years])
ok = ~np.isnan(cm_all)
ax.loglog(cm_all[ok], ww[ok], "o-", color=INK2, ms=3)
s2, b2 = np.polyfit(np.log(cm_all[ok]), np.log(ww[ok]), 1)
ax.loglog(cm_all[ok], np.exp(b2) * cm_all[ok] ** s2, color="#eb6834", lw=1.2, ls="--", label=f"power law, words ~ matches^{s2:.2f}")
ax.legend(fontsize=8)
style(ax, "cumulative men's matches (log)", "words (log)", "b. ... and a sublinear power law in matches played")
ax = axs[1, 0]
ax.plot(gaps.end, gaps.n_rule_content.cumsum(), color=INK, lw=2, label="all rule-content changes")
for o in ORIGINS[:3]:
    ax.plot(gaps.end, gaps["n_" + o].cumsum(), color=OCOL[o], lw=1.6, label=OLAB[o])
ax.legend(fontsize=8)
style(ax, "year", "cumulative events", "c. Most change is endogenous; the exogenous share is small")
ax = axs[1, 1]
rate = (gaps.n_rule_content / gaps.years).to_numpy()
ax.scatter(gaps.words_start, rate, s=22, color="#2a78d6", alpha=0.8)
pos = rate > 0
s3, b3 = np.polyfit(np.log(gaps.words_start[pos]), np.log(rate[pos]), 1)
xs = np.linspace(gaps.words_start.min(), gaps.words_start.max(), 50)
ax.plot(xs, np.exp(b3) * xs ** s3, color="#eb6834", lw=1.2, ls="--", label=f"log-log slope {s3:.2f} (descriptive; Poisson fits in f5)")
ax.legend(fontsize=8)
ax.set_xscale("log")
ax.set_yscale("log")
style(ax, "words in the previous edition (log)", "rule-content changes per year (log)", "d. Rate of rule change against size of the rulebook")
fig.tight_layout()
fig.savefig(OUT / "f6_model_system_regularities.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- f7: forms through time
fig, ax = plt.subplots(figsize=(11, 4.6))
bottom = np.zeros(len(gaps))
for f, c in (("rule_content", "#2a78d6"), ("restructure", "#9b9a93"), ("wording", "#dcdad2")):
    v = (gaps["n_" + f] / gaps.years).to_numpy()
    ax.bar(gaps.end, v, bottom=bottom, width=wid, color=c, label=f.replace("_", " "), linewidth=0)
    bottom += v
ax.legend()
style(ax, "year of the later edition", "events per year of gap", "What the changes are: substantive rules, re-organisation, or rewording")
fig.tight_layout()
fig.savefig(OUT / "f7_forms_through_time.png", dpi=170)
plt.close(fig)

# ---------------------------------------------------------------- f8: what contributes new Laws and provisions (additions only)
for o in ORIGINS:
    gaps["b_" + o] = gaps.pair.map(births[births.origin == o].groupby("pair").size()).fillna(0).astype(int)
gm = gaps[gaps.matches.notna() & (gaps.matches > 0)].copy()
fig, axs = plt.subplots(2, 2, figsize=(13, 9))
ax = axs[0, 0]
bottom = np.zeros(len(gaps))
for o in ORIGINS:
    v = (gaps["b_" + o] / gaps.years).to_numpy()
    ax.bar(gaps.end, v, bottom=bottom, width=wid, color=OCOL[o], label=OLAB[o], linewidth=0)
    bottom += v
ax.legend(fontsize=8)
style(ax, "year of the later edition", "new Laws and provisions per year", "a. Additions per year, by origin")
ax = axs[0, 1]
for o in ORIGINS[:3]:
    ax.plot(gaps.end, gaps["b_" + o].cumsum(), color=OCOL[o], lw=2, label=OLAB[o])
ax.plot(gaps.end, gaps.n_births.cumsum(), color=INK, lw=2, label="all additions")
ax.legend(fontsize=8)
style(ax, "year", "cumulative new Laws and provisions", f"b. Cumulative additions ({int(gaps.n_births.sum())} in all)")
ax = axs[1, 0]
for o in ORIGINS[:3]:
    cu = gm["b_" + o].cumsum()
    cu = cu.where(cu > 0)
    ax.plot(gm.cum_end, cu, color=OCOL[o], lw=2, marker="o", ms=3, label=OLAB[o])
    ok = cu.notna()
    if ok.sum() > 3:
        sl, _ = np.polyfit(np.log(gm.cum_end[ok]), np.log(cu[ok]), 1)
        ax.text(gm.cum_end.iloc[-1] * 1.08, cu.iloc[-1], f"~M^{sl:.2f}", color=OCOL[o], fontsize=8, va="center")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(None, gm.cum_end.max() * 3)
ax.legend(fontsize=8, loc="upper left")
style(ax, "cumulative men's matches played (log)", "cumulative additions since 1877 (log)", "c. Additions against matches played")
ax = axs[1, 1]
bsub = births[births.driver != "unknown"].copy()
bsub["era"] = pd.cut(bsub.end, bins=[1743, 1830, 1884, 1932, 1980, 2000, 2020], labels=[f"{a + 1}-{b}" for a, b in zip([1743, 1830, 1884, 1932, 1980, 2000], [1830, 1884, 1932, 1980, 2000, 2019])])
tab_b = bsub.groupby(["era", "driver_subtype"], observed=False).size().unstack(fill_value=0)
order_cols = tab_b.sum().sort_values(ascending=False).index.tolist()
top = order_cols[:8]
tab_b["other"] = tab_b[order_cols[8:]].sum(axis=1) if len(order_cols) > 8 else 0
cols = top + ["other"]
cmap = plt.get_cmap("tab10")
bottom = np.zeros(len(tab_b))
for i, c in enumerate(cols):
    ax.bar(range(len(tab_b)), tab_b[c], bottom=bottom, color="#c9c8c0" if c == "other" else cmap(i), label=c, width=0.7, linewidth=0)
    bottom += tab_b[c].to_numpy()
ax.set_xticks(range(len(tab_b)))
ax.set_xticklabels(tab_b.index.tolist(), fontsize=8)
ax.set_ylim(0, bottom.max() * 1.4)
ax.legend(fontsize=7, ncol=3, loc="upper left")
style(ax, "", "new Laws and provisions", "d. What the additions were prompted by (driver subtype), by era")
fig.tight_layout()
fig.savefig(OUT / "f8_additions_by_origin.png", dpi=170)
plt.close(fig)
btab = births.groupby(["origin", "driver", "driver_subtype", "event_type"]).size().reset_index(name="n")
btab.to_csv(REPO / "rule_changes/data/final/additions_by_cause.csv", index=False)

# ---------------------------------------------------------------- f9: what prompted GROWTH (net characters added, by cause)
import json
chars = {}
for f in (REPO / "rule_changes/data/events").glob("*.jsonl"):
    for line in open(f):
        e = json.loads(line)
        chars[e["event_id"]] = (e.get("chars_new") or 0) - (e.get("chars_old") or 0)
ev["net_chars"] = ev.event_id.map(chars).fillna(0)
rcg = ev[ev.form == "rule_content"].copy()
for o in ORIGINS:
    gaps["g_" + o] = gaps.pair.map(rcg[rcg.origin == o].groupby("pair").net_chars.sum()).fillna(0)
gaps["g_other_forms"] = gaps.pair.map(ev[ev.form != "rule_content"].groupby("pair").net_chars.sum()).fillna(0)
gm = gaps[gaps.matches.notna() & (gaps.matches > 0)].copy()
fig, axs = plt.subplots(2, 2, figsize=(13, 9))
ax = axs[0, 0]
for o in ORIGINS[:3]:
    ax.plot(gaps.end, gaps["g_" + o].cumsum(), color=OCOL[o], lw=2, label=OLAB[o])
ax.plot(gaps.end, gaps.g_other_forms.cumsum(), color=MUTED, lw=1.2, ls="--", label="restructures, rewordings, artefacts")
ax.legend(fontsize=8)
style(ax, "year", "cumulative net characters added", "a. Growth of the rulebook, by what prompted it")
ax = axs[0, 1]
gb = [(lo, hi) for lo, hi in bins]
vals = np.array([[gaps.loc[(gaps.end >= lo) & (gaps.end < hi), "g_" + o].sum() for o in ORIGINS] for lo, hi in gb])
vals = np.clip(vals, 0, None)
tot = vals.sum(axis=1, keepdims=True)
bottom = np.zeros(len(gb))
for i, o in enumerate(ORIGINS):
    v = vals[:, i] / tot[:, 0]
    ax.bar(range(len(gb)), v, bottom=bottom, color=OCOL[o], label=OLAB[o], width=0.7)
    bottom += v
ax.set_xticks(range(len(gb)))
ax.set_xticklabels([f"{lo}-{str(hi - 1)[2:]}\n{t / 1000:.0f}k" for (lo, hi), t in zip(gb, tot[:, 0])], fontsize=8)
ax.legend(fontsize=7, loc="lower right")
ax.grid(False)
style(ax, "", "share of net growth", "b. Share of net growth by origin, by era\n(x labels: era and total net characters added)")
ax = axs[1, 0]
for o in ORIGINS[:3]:
    cu = gm["g_" + o].cumsum()
    cu = cu.where(cu > 0)
    ax.plot(gm.cum_end, cu, color=OCOL[o], lw=2, marker="o", ms=3, label=OLAB[o])
    ok = cu.notna()
    if ok.sum() > 3:
        sl, _ = np.polyfit(np.log(gm.cum_end[ok]), np.log(cu[ok]), 1)
        ax.text(gm.cum_end.iloc[-1] * 1.08, cu.iloc[-1], f"~M^{sl:.2f}", color=OCOL[o], fontsize=8, va="center")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(None, gm.cum_end.max() * 3)
ax.legend(fontsize=8, loc="upper left")
style(ax, "cumulative men's matches played (log)", "cumulative net characters since 1877 (log)", "c. Growth against matches played")
ax = axs[1, 1]
gs = rcg[rcg.driver != "unknown"].groupby(["driver", "driver_subtype"]).net_chars.sum().sort_values(ascending=False)
gs = gs[gs > 0].head(14)
ypos = np.arange(len(gs))[::-1]
cols_ = [DCOL[d] for d, _ in gs.index]
ax.barh(ypos, gs.to_numpy(), color=cols_, height=0.7)
ax.set_yticks(ypos)
ax.set_yticklabels([f"{DLAB[d]}: {sname}" for d, sname in gs.index], fontsize=7.5)
ax.grid(axis="y", visible=False)
style(ax, "net characters added, 1752-2019", "", "d. Largest contributors to growth, by driver subtype")
fig.tight_layout()
fig.savefig(OUT / "f9_growth_by_cause.png", dpi=170)
plt.close(fig)
gtab = rcg.groupby(["origin", "driver", "driver_subtype"]).net_chars.agg(["sum", "count"]).reset_index().rename(columns={"sum": "net_chars", "count": "events"})
gtab.to_csv(REPO / "rule_changes/data/final/growth_by_cause.csv", index=False)
print("net chars by origin (rule_content):", rcg.groupby("origin").net_chars.sum().to_dict(), "| other forms:", ev[ev.form != "rule_content"].net_chars.sum())

# ---------------------------------------------------------------- table for the agent-based model
rows = []
for lo, hi in eras:
    g = rc[(rc.end > lo) & (rc.end <= hi)]
    gg = gaps[(gaps.end > lo) & (gaps.end <= hi)]
    yrs = int(gg.years.sum())
    mm = gg.matches.sum() if gg.matches.notna().all() and len(gg) else np.nan
    for (d, s), grp in g.groupby(["driver", "driver_subtype"]):
        n = len(grp)
        rows.append((f"{lo + 1}-{hi}", d, s, grp.origin.mode().iat[0], n, yrs, round(n / yrs, 4), None if np.isnan(mm) else round(n / mm * 1000, 4),
                     int(gg.words_start.mean())))
tab = pd.DataFrame(rows, columns=["era", "driver", "driver_subtype", "modal_origin", "events", "years_in_era", "events_per_year",
                                  "events_per_1000_matches", "mean_words_at_gap_start"])
tab.to_csv(REPO / "rule_changes/data/final/forces_by_era.csv", index=False)
print("rule_content events:", len(rc), "| gaps:", len(gaps), "| gaps with a matches axis:", len(gm))
print(fits.round(3).to_string())
print("origin totals:", rc.origin.value_counts().to_dict())
print("exponential fit words~time doubling:", round(np.log(2) / gt, 1), "yr; words~matches exponent", round(s2, 2))
