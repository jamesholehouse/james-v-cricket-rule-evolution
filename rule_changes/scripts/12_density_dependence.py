"""
12_density_dependence.py - does the rate of rule births depend on the number of rules in force?  (after Schulz 1998, ASQ 43:845-876)

    python3 rule_changes/scripts/12_density_dependence.py

Schulz models the number of rules born per year as a Poisson count whose log-mean depends on lagged rule density (rules in force at the
start of the period), per subpopulation with its own baseline, with suspensions in the same period ("recycling") and revisions as controls.
Hypothesis 1 (bureaucratisation): births rise with density. Hypothesis 3 (absorption/sorting): births fall with density.

Here the unit of time is the gap between consecutive dataset editions (1 to 19 years), so births per period are modelled with the number of
years in the gap as exposure (offset). Two levels:
  A. five aspect trees (L.B.W., no-ball, follow-on, wide ball, declaration; data/aspects/<a>/changes.csv and tree_by_edition.csv):
     rule = provision. births = 'add', suspensions = 'remove', revisions = 'modify'/'move'/'reparent'/'merge'/'split'.
     density = provisions present in the previous edition's tree. Subpopulation = aspect (fixed baseline each).
  B. the whole code (data/final/substantive_changes.csv): birth = new_law or new_provision event that is not a relocation, suspension =
     law_removed or removed_provision that is not a relocation, revision = revision/numeric/rewording event; density = words in the previous
     edition (a size proxy; the code has no rule count that is comparable across the unsegmented editions).
Each is run on all editions and on 'reliable' editions only (pairs are merged across unreliable printings: events and years are summed, density
is taken at the start). Outputs: data/density/pair_table.csv, data/density/models.csv, figures/density/*.png
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401  (also writes vector PDFs, PNG at >= 300 dpi)
import numpy as np
import pandas as pd
import statsmodels.api as sm

csv.field_size_limit(sys.maxsize)
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/density"
FIG = ROOT / "figures/density"
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": AXIS, "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
                     "legend.frameon": False, "font.family": "DejaVu Sans"})
ASPECTS = [("lbw", "L.B.W.", BLUE), ("noball", "No-ball", ORANGE), ("followon", "Follow-on", AQUA), ("wide", "Wide ball", MAGENTA), ("declare", "Declaration", YELLOW)]
EDITIONS = pd.read_csv(ROOT / "data/editions.csv").year.tolist()
PREV = {b: a for a, b in zip(EDITIONS, EDITIONS[1:])}
# printings that DATA_INTEGRITY_FINDINGS.md / the aspect builders mark as unreliable for dating or content
UNRELIABLE = {1774, 1786, 1806, 1809, 1828, 1830, 1835, 1857, 1884, 1890, 1900}
RECODE = {1884, 1947, 1980, 2000, 2017}  # editions that are recodifications (an overhaul of the whole code)


def reliable_timeline():
    return [e for e in EDITIONS if e not in UNRELIABLE]


def merge_pairs(rows, timeline):
    """rows: dict edition_to -> dict of counts for the dataset pair (PREV[edition_to], edition_to).  Returns rows on `timeline`, summing the counts
    of every dataset pair that falls between two consecutive timeline editions; density at the start edition is supplied by the caller."""
    out = {}
    for a, b in zip(timeline, timeline[1:]):
        span = [e for e in EDITIONS if a < e <= b]
        out[b] = {"start": a, "years": b - a, "span": span}
    return out


# ------------------------------------------------------------------ data: aspect trees
def aspect_table(a):
    n = pd.read_csv(ROOT / f"data/aspects/{a}/nodes.csv").set_index("node_id")
    t = pd.read_csv(ROOT / f"data/aspects/{a}/tree_by_edition.csv")
    c = pd.read_csv(ROOT / f"data/aspects/{a}/changes.csv")
    prov = {e: set(g[g.node_id.map(n.kind) == "provision"].node_id) for e, g in t.groupby("edition")}
    c = c[c.node_id.map(n.kind) == "provision"]
    ev = defaultdict(Counter)
    for _, r in c.iterrows():
        k = {"add": "births", "remove": "suspensions"}.get(r.change_type, "revisions")
        ev[int(r.edition_to)][k] += 1
    return prov, ev


def aspect_rows(timeline):
    rows = []
    for a, label, _ in ASPECTS:
        prov, ev = aspect_table(a)
        first = min(prov)
        steps = merge_pairs(None, timeline)
        for b, s in steps.items():
            st = s["start"]
            if st < first or st not in prov:
                continue
            tot = Counter()
            for e in s["span"]:
                tot.update(ev.get(e, {}))
            rows.append(dict(level="aspect", unit=a, label=label, start=st, end=b, years=s["years"], density=len(prov[st]), births=tot["births"],
                             suspensions=tot["suspensions"], revisions=tot["revisions"], recode=int(any(e in RECODE for e in s["span"]))))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ data: whole code
def code_rows(timeline):
    d = pd.read_csv(ROOT / "data/final/substantive_changes.csv")
    d = d[~d.event_id.str.contains("_N")]
    d = d[(d.form != "restructure") & (d.form_secondary != "restructure")]   # moves, merges, splits and re-orderings are not births or revisions of a rule
    d["end"] = d.pair.str.split("_").str[1].astype(int)
    kind = {"new_law": "births", "new_provision": "births", "law_removed": "suspensions", "removed_provision": "suspensions"}
    d["k"] = d.event_type.map(kind).fillna("revisions")
    d = d[d.event_type != "relocation"]
    ev = defaultdict(Counter)
    for e, k in zip(d.end, d.k):
        ev[e][k] += 1
    words = {}
    for p in (ROOT / "data/nodes").glob("*.jsonl"):
        words[int(p.stem)] = sum(len(json.loads(l)["text"].split()) for l in open(p, encoding="utf-8"))
    rows = []
    for b, s in merge_pairs(None, timeline).items():
        tot = Counter()
        for e in s["span"]:
            tot.update(ev.get(e, {}))
        rows.append(dict(level="code", unit="code", label="Whole code", start=s["start"], end=b, years=s["years"], density=words[s["start"]], births=tot["births"],
                         suspensions=tot["suspensions"], revisions=tot["revisions"], recode=int(any(e in RECODE for e in s["span"]))))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ models
def fit(df, covs, offset=True, nb=False):
    X = df[covs].astype(float)
    if "unit" in df and df.unit.nunique() > 1:
        dm = pd.get_dummies(df.unit, drop_first=False).astype(float)
        X = pd.concat([X, dm], axis=1)
    else:
        X = sm.add_constant(X)
    y = df.births.astype(float)
    off = np.log(df.years.astype(float)) if offset else None
    m = sm.GLM(y, X, family=sm.families.Poisson(), offset=off).fit(cov_type="HC0")
    disp = float((m.resid_pearson ** 2).sum() / m.df_resid) if m.df_resid > 0 else np.nan
    return m, disp


def tidy(name, level, sample, df, m, disp, covs):
    rows = []
    for c in covs:
        b, se = m.params[c], m.bse[c]
        rows.append(dict(model=name, level=level, sample=sample, term=c, coef=b, se=se, lo=b - 1.96 * se, hi=b + 1.96 * se, p=m.pvalues[c], n=len(df),
                         births=int(df.births.sum()), dispersion=disp, loglik=m.llf))
    return rows


def run_models(df, level, sample):
    out = []
    df = df.copy()
    df["ldens"] = np.log(df.density)
    df["dens100"] = df.density / (100.0 if level == "code" else 10.0)  # linear density, scaled (per 10 provisions / per 100 words x 100)
    if level == "code":
        df["dens100"] = df.density / 10000.0
    first = df.groupby("unit").start.transform("min")
    df["age"] = (df.start - first) / 100.0  # time clock (Schulz: population age), in centuries since the aspect's first edition in the sample
    df["susp_rate"] = df.suspensions / df.years
    specs = {
        "M1 log-density": ["ldens"],
        "M2 + suspensions": ["ldens", "susp_rate"],
        "M3 + recodification": ["ldens", "susp_rate", "recode"],
        "M4 linear density (Schulz form)": ["dens100", "susp_rate", "recode"],
        "M5 + time clock": ["ldens", "susp_rate", "recode", "age"],
    }
    for name, covs in specs.items():
        try:
            m, disp = fit(df, covs)
            out += tidy(name, level, sample, df, m, disp, covs)
        except Exception as ex:  # pragma: no cover
            print("model failed", level, sample, name, ex)
    return out


def nb_model(df, level, sample):
    """Negative-binomial check on the main specification (the Poisson models are overdispersed)."""
    g = df.copy()
    g["ldens"] = np.log(g.density)
    g["susp_rate"] = g.suspensions / g.years
    covs = ["ldens", "susp_rate", "recode"]
    X = g[covs].astype(float)
    if g.unit.nunique() > 1:
        X = pd.concat([X, pd.get_dummies(g.unit).astype(float)], axis=1)
    else:
        X = sm.add_constant(X)
    m = sm.NegativeBinomial(g.births.astype(float), X, offset=np.log(g.years.astype(float))).fit(disp=0, maxiter=300)
    rows = []
    for c in ["ldens"]:
        b, se = m.params[c], m.bse[c]
        rows.append(dict(model="M3 negative binomial", level=level, sample=sample, term=c, coef=b, se=se, lo=b - 1.96 * se, hi=b + 1.96 * se, p=m.pvalues[c],
                         n=len(g), births=int(g.births.sum()), dispersion=float(m.params["alpha"]), loglik=m.llf))
    return rows


def per_unit(df, sample):
    out = []
    for u, g in df.groupby("unit"):
        g = g.copy()
        g["ldens"] = np.log(g.density)
        if len(g) < 8 or g.births.sum() < 5:
            continue
        m, disp = fit(g, ["ldens"])
        out += tidy("per-unit log-density", u, sample, g, m, disp, ["ldens"])
    return out


tl_all, tl_rel = EDITIONS, reliable_timeline()
tabs = {}
for sample, tl in (("all editions", tl_all), ("reliable editions", tl_rel)):
    A, C = aspect_rows(tl), code_rows(tl)
    A["sample"] = C["sample"] = sample
    tabs[sample] = (A, C)
pair_table = pd.concat([x for s in tabs.values() for x in s], ignore_index=True)
pair_table["birth_rate"] = pair_table.births / pair_table.years
pair_table.to_csv(OUT / "pair_table.csv", index=False)

rows = []
for sample, (A, C) in tabs.items():
    rows += run_models(A, "aspect", sample)
    rows += run_models(C, "code", sample)
    rows += nb_model(A, "aspect", sample)
    rows += nb_model(C, "code", sample)
    rows += per_unit(A, sample)
    rows += per_unit(C, sample)
models = pd.DataFrame(rows)
models.to_csv(OUT / "models.csv", index=False)
pd.set_option("display.width", 200)
print(models[models.term.isin(["ldens", "dens100"])][["model", "level", "sample", "term", "coef", "lo", "hi", "p", "n", "births", "dispersion"]].round(3).to_string())


# ------------------------------------------------------------------ figures
def curve(g, ax, color):
    g = g.copy()
    g["ldens"] = np.log(g.density)
    m, _ = fit(g, ["ldens"])
    xs = np.linspace(g.density.min(), g.density.max(), 60)
    X = sm.add_constant(pd.DataFrame({"ldens": np.log(xs)}), has_constant="add")
    X = X[m.params.index]
    eta = X.values @ m.params.values
    se = np.sqrt(np.einsum("ij,jk,ik->i", X.values, m.cov_params().values, X.values))
    ax.plot(xs, np.exp(eta), color=color, lw=2)
    ax.fill_between(xs, np.exp(eta - 1.96 * se), np.exp(eta + 1.96 * se), color=color, alpha=0.15, lw=0)
    return m.params["ldens"], m.bse["ldens"], m.pvalues["ldens"]


def scatter_panels(sample, fname, title):
    A, C = tabs[sample]
    units = [("code", "Whole code", INK2, C)] + [(a, l, c, A[A.unit == a]) for a, l, c in ASPECTS]
    fig, axs = plt.subplots(2, 3, figsize=(15, 8.6))
    for ax, (u, lab, col, g) in zip(axs.ravel(), units):
        g = g[g.births + g.suspensions + g.revisions >= 0]
        r = g.births / g.years
        rec = g.recode.astype(bool)
        ax.scatter(g.density[~rec], r[~rec], s=36, color=col, edgecolor=SURF, linewidth=0.7, zorder=3, label="ordinary edition gap")
        ax.scatter(g.density[rec], r[rec], s=60, marker="D", color=INK, edgecolor=SURF, linewidth=0.7, zorder=4, label="gap that contains a recodification")
        bf, se, p = curve(g, ax, col)
        ax.set_xscale("log")
        ax.set_ylim(-0.05 * max(r.max(), 0.5), max(r.max(), 0.5) * 1.12)
        ax.set_xlabel("Words in force at the start of the gap" if u == "code" else "Provisions in force at the start of the gap")
        ax.set_ylabel("Births per year" if u != "code" else "Birth events per year")
        ax.set_title(f"{lab}\nslope {bf:+.2f} (95% CI {bf - 1.96 * se:+.2f} to {bf + 1.96 * se:+.2f}); {len(g)} gaps, {int(g.births.sum())} births", loc="left", fontsize=9.5, fontweight="bold")
    h, l = axs.ravel()[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper right", ncol=2, fontsize=9, bbox_to_anchor=(0.99, 0.985))
    fig.suptitle(title, x=0.01, ha="left", fontsize=13, fontweight="bold")
    fig.text(0.01, 0.005, "Fitted line: Poisson regression of births on log density with the gap in years as exposure; slope is the exponent of births per year against density "
                          "(0 = constant rate, negative = births slow as the rulebook fills). Shaded band: 95% interval, robust errors.", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.03, 1, 0.94), h_pad=2.2)
    fig.savefig(FIG / fname, dpi=140, bbox_inches="tight")
    plt.close(fig)


scatter_panels("all editions", "d1_birth_rate_vs_density.png", "Births per year against rules in force, all editions")
scatter_panels("reliable editions", "d1b_birth_rate_vs_density_reliable.png", "Births per year against rules in force, reliable editions only (pairs merged across unreliable printings)")

# growth curves: density over time and increments (Schulz: 'expanded with decreasing increments')
fig, axs = plt.subplots(1, 3, figsize=(16, 4.8))
A, C = tabs["all editions"]
ax = axs[0]
for a, lab, col in ASPECTS:
    g = A[A.unit == a]
    ax.plot(g.end, g.density.shift(-1).fillna(g.density.iloc[-1]), color=col, lw=2, label=lab, marker="o", ms=3)
ax.set_xlabel("Edition year"); ax.set_ylabel("Provisions in force"); ax.set_title("Rules in force (provisions) by aspect", loc="left", fontsize=11, fontweight="bold"); ax.legend(fontsize=8)
ax = axs[1]
ax.plot(C.end, C.density.shift(-1).fillna(C.density.iloc[-1]), color=INK2, lw=2, marker="o", ms=3)
ax.set_xlabel("Edition year"); ax.set_ylabel("Words in the Laws"); ax.set_title("Rules in force (words), whole code", loc="left", fontsize=11, fontweight="bold")
ax = axs[2]
tot = A.groupby("end").agg(b=("births", "sum"), y=("years", "first"), d=("density", "sum"))
ax.bar(tot.index, tot.b / tot.y, width=2.2, color=BLUE)
ax.set_xlabel("Edition year"); ax.set_ylabel("Provision births per year, five aspects pooled")
ax.set_title("Births per year, five aspects pooled", loc="left", fontsize=11, fontweight="bold")
for y in sorted(RECODE):
    for x in axs:
        x.axvline(y, color=AXIS, lw=0.7, ls=(0, (3, 3)), zorder=0)
fig.suptitle("Growth of the rulebook and the pace of births (dashed: recodifications)", x=0.01, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(FIG / "d2_growth_and_births.png", dpi=140, bbox_inches="tight")
plt.close(fig)

# forest plot of the density coefficient
M = models[(models.term.isin(["ldens"]))].copy()
fig, axs = plt.subplots(1, 2, figsize=(15, 6.2), sharex=True)
for ax, sample in zip(axs, ("all editions", "reliable editions")):
    s = M[M["sample"] == sample]
    labs, ys = [], []
    i = 0
    for lvl in ("code", "aspect"):
        for mname in ["M1 log-density", "M2 + suspensions", "M3 + recodification", "M3 negative binomial", "M5 + time clock"]:
            r = s[(s.level == lvl) & (s.model == mname)]
            if r.empty: continue
            r = r.iloc[0]
            ax.errorbar(r.coef, i, xerr=[[r.coef - r.lo], [r.hi - r.coef]], fmt="o", color=INK2 if lvl == "code" else BLUE, capsize=3)
            labs.append(f"{'Whole code' if lvl == 'code' else 'Five aspects pooled'}: {mname}"); ys.append(i); i += 1
        i += 0.6
    for a, lab, col in ASPECTS:
        r = s[(s.model == "per-unit log-density") & (s.level == a)]
        if r.empty: continue
        r = r.iloc[0]
        ax.errorbar(r.coef, i, xerr=[[r.coef - r.lo], [r.hi - r.coef]], fmt="o", color=col, capsize=3)
        labs.append(f"{lab} alone"); ys.append(i); i += 1
    ax.axvline(0, color=INK, lw=1)
    ax.set_yticks(ys); ax.set_yticklabels(labs, fontsize=8.5); ax.invert_yaxis()
    ax.set_xlabel("Density exponent (below 0: births per year slow as rules accumulate)")
    ax.set_title(sample.capitalize(), loc="left", fontsize=11, fontweight="bold")
fig.suptitle("Density dependence of rule births: the density exponent under different models", x=0.01, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(FIG / "d3_density_coefficients.png", dpi=140, bbox_inches="tight")
plt.close(fig)

# sorting analogue (Schulz's Table 6): size of the rule documents born, by edition of birth
nodes = pd.read_csv(ROOT / "data/law_identity/law_nodes.csv")
lin = pd.read_csv(ROOT / "data/law_identity/law_lineage.csv")
lin = lin[lin.section == "main"]
sz = nodes[nodes.section == "main"].merge(lin[["canonical_id", "first_edition"]], on="canonical_id")
sz = sz[sz.edition == sz.first_edition]
sz = sz[~sz.edition.isin(UNRELIABLE | {1752, 1755, 1823})]
fig, ax = plt.subplots(figsize=(11, 4.8))
ax.scatter(sz.edition, sz.chars, s=40, color=BLUE, edgecolor=SURF, zorder=3)
ax.set_yscale("log"); ax.set_xlabel("Edition in which the Law first appears"); ax.set_ylabel("Characters in the Law when it first appears (log scale)")
ax.set_title(f"Size of newly born Laws by edition of birth ({len(sz)} Laws, reliable editions)", loc="left", fontsize=12, fontweight="bold")
for y in sorted(RECODE):
    ax.axvline(y, color=AXIS, lw=0.7, ls=(0, (3, 3)), zorder=0)
fig.text(0.01, -0.02, "A sorting process (Schulz 1998) predicts later births concern narrower, rarer problems and so shorter rules. Dashed lines: recodifications.", fontsize=8, color=MUTED)
fig.tight_layout()
fig.savefig(FIG / "d4_size_of_new_laws.png", dpi=140, bbox_inches="tight")
plt.close(fig)
sz[["canonical_id", "edition", "title", "chars"]].to_csv(OUT / "new_law_sizes.csv", index=False)
print("done")
