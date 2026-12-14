"""
11_aspect_trees.py - tree metrics and figures for the aspect trees in data/aspects/<aspect>/.

    python3 rule_changes/scripts/11_aspect_trees.py

Outputs (rule_changes/figures/aspects/ and data/aspects/<aspect>/):
  metrics_by_edition.csv      per edition: nodes, provisions, internal nodes, leaves, depth, mean/max branching, distinct printed locations
  branching_distribution.csv  pooled over all editions and for the latest edition: how many internal nodes have k children
  <aspect>_tree_evolution.png small multiples of the tree at selected editions
  <aspect>_branching.png      branching-factor distribution (pooled and latest) and its mean over time
  aspects_branching_compare.png, aspects_growth_dispersion.png   the three aspects side by side
Branching factor = number of children of an internal node (a node with at least one child), root included.
"""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import _figsave  # noqa: F401  (also writes vector PDFs, PNG at >= 300 dpi)
import numpy as np

csv.field_size_limit(sys.maxsize)
ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "data/aspects"
FIG = ROOT / "figures/aspects"
FIG.mkdir(parents=True, exist_ok=True)
SURF, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300"
plt.rcParams.update({"figure.facecolor": SURF, "axes.facecolor": SURF, "savefig.facecolor": SURF, "text.color": INK, "axes.labelcolor": INK2,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": AXIS, "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
                     "legend.frameon": False, "font.family": "DejaVu Sans"})
ASPECTS = [("lbw", "L.B.W.", BLUE), ("noball", "No-ball", ORANGE), ("followon", "Follow-on", AQUA), ("wide", "Wide ball", MAGENTA), ("declare", "Declaration", YELLOW)]
# dataset editions that are unreliable printings (DATA_INTEGRITY_FINDINGS.md) or that the aspect builders flagged: excluded from the 'reliable' pooled statistics
UNRELIABLE = {"lbw": {1806, 1809, 1830}, "noball": {1806, 1809, 1828, 1830, 1835, 1857}, "followon": {1857, 1884, 1890, 1900},
              "wide": {1806, 1809, 1830, 1828, 1835, 1857}, "declare": {1890, 1900}}


def load(a):
    nodes = {r["node_id"]: r for r in csv.DictReader(open(A / a / "nodes.csv", encoding="utf-8"))}
    tree = defaultdict(dict)
    for r in csv.DictReader(open(A / a / "tree_by_edition.csv", encoding="utf-8")):
        tree[int(r["edition"])][r["node_id"]] = r
    return nodes, dict(sorted(tree.items()))


def children(rows):
    kids = defaultdict(list)
    for k, r in rows.items():
        if r["parent_id"]:
            kids[r["parent_id"]].append(k)
    return {k: sorted(v) for k, v in kids.items()}


def contract(nodes, kids, root):
    """Splice out concept nodes that have exactly one child (they carry no branching information)."""
    kids = {k: list(v) for k, v in kids.items()}
    changed = True
    while changed:
        changed = False
        for p, cs in list(kids.items()):
            for i, c in enumerate(cs):
                if nodes[c]["kind"] == "concept" and len(kids.get(c, [])) == 1:
                    cs[i] = kids.pop(c)[0]
                    changed = True
    return kids


def metrics(nodes, tree):
    out = {}
    for y, rows in tree.items():
        kids = children(rows)
        root = next(k for k in rows if nodes[k]["kind"] == "root")
        depth, stack, d = {root: 0}, [root], 0
        while stack:
            u = stack.pop()
            for c in kids.get(u, []):
                depth[c] = depth[u] + 1
                stack.append(c)
        bf = Counter(len(v) for v in kids.values())
        kc = contract(nodes, kids, root)
        bfc = Counter(len(v) for v in kc.values())
        out[y] = dict(bfc=bfc, edition=y, nodes=len(rows), provisions=sum(1 for k in rows if nodes[k]["kind"] == "provision"), internal=len(kids),
                      leaves=sum(1 for k in rows if k not in kids), depth=max(depth.values()),
                      mean_branching=round(sum(len(v) for v in kids.values()) / max(1, len(kids)), 3), max_branching=max(bf) if bf else 0,
                      locations=len({r["printed_location"] for k, r in rows.items() if nodes[k]["kind"] == "provision"}), bf=bf)
    return out


def layout(rows, kids, root):
    pos, ctr = {}, [0]

    def rec(u, d):
        cs = kids.get(u, [])
        if not cs:
            pos[u] = (d, ctr[0])
            ctr[0] += 1
        else:
            for c in cs:
                rec(c, d + 1)
            pos[u] = (d, float(np.mean([pos[c][1] for c in cs])))
    rec(root, 0)
    return pos


def pick(tree, n=8):
    eds = list(tree)
    sig = {y: frozenset((k, r["parent_id"]) for k, r in tree[y].items()) for y in eds}
    changed = [y for i, y in enumerate(eds) if i == 0 or sig[y] != sig[eds[i - 1]]]
    if len(changed) <= n:
        return changed
    idx = np.unique(np.round(np.linspace(0, len(changed) - 1, n)).astype(int))
    return [changed[i] for i in idx]


def draw_trees(a, label, color, nodes, tree, met):
    eds = pick(tree, 8)
    ncol = 4
    nrow = -(-len(eds) // ncol)
    fig, axs = plt.subplots(nrow, ncol, figsize=(4.2 * ncol, 3.6 * nrow), squeeze=False)
    gmax = max(met[y]["nodes"] for y in eds)
    for ax in axs.ravel():
        ax.axis("off")
    prev = None
    for ax, y in zip(axs.ravel(), eds):
        rows = tree[y]
        kids = children(rows)
        root = next(k for k in rows if nodes[k]["kind"] == "root")
        pos = layout(rows, kids, root)
        for u, cs in kids.items():
            for c in cs:
                ax.plot([pos[u][0], pos[c][0]], [pos[u][1], pos[c][1]], color=AXIS, lw=0.8, zorder=1)
        for k, (x, yy) in pos.items():
            kind = nodes[k]["kind"]
            new = prev is None or k not in tree[prev] or rows[k]["status"] in ("new",)
            ax.scatter([x], [yy], s=70 if kind == "root" else 46 if kind == "concept" else 24, color=INK2 if kind == "root" else (color if kind == "concept" else (ORANGE if new else MUTED)),
                       edgecolor=SURF, linewidth=0.8, zorder=2, marker="s" if kind == "concept" else "o")
        ax.set_title(f"{y}: {met[y]['nodes']} nodes, depth {met[y]['depth']}, mean branching {met[y]['mean_branching']}", fontsize=9, loc="left")
        ax.invert_yaxis()
        ax.axis("off")
        prev = y
    fig.suptitle(f"{label}: the tree of its rules, by content, at {len(eds)} editions where its structure changed", x=0.01, ha="left", fontsize=13, fontweight="bold")
    fig.text(0.01, 0.005, "Root grey, concept squares, provisions dots; orange dots are provisions new in that edition's tree. Root on the left; each level to the right is one step deeper.", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 0.96))
    fig.savefig(FIG / f"{a}_tree_evolution.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def pooled(met, only=None, key="bf", skip=()):
    c = Counter()
    for y, m in met.items():
        if (only is None or y == only) and y not in skip:
            c.update(m[key])
    return c


data = {}
for a, label, color in ASPECTS:
    nodes, tree = load(a)
    met = metrics(nodes, tree)
    data[a] = (label, color, nodes, tree, met)
    with open(A / a / "metrics_by_edition.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["edition", "nodes", "provisions", "internal", "leaves", "depth", "mean_branching", "max_branching", "printed_locations"])
        for y, m in met.items():
            w.writerow([y, m["nodes"], m["provisions"], m["internal"], m["leaves"], m["depth"], m["mean_branching"], m["max_branching"], m["locations"]])
    last = max(met)
    skip = UNRELIABLE[a]
    cols = {"raw_all_editions": pooled(met), "raw_reliable_editions": pooled(met, skip=skip), "contracted_all_editions": pooled(met, key="bfc"),
            "contracted_reliable_editions": pooled(met, key="bfc", skip=skip), f"raw_{last}": pooled(met, last), f"contracted_{last}": pooled(met, last, key="bfc")}
    kmax = max(k for c in cols.values() for k in c)
    with open(A / a / "branching_distribution.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["k_children"] + list(cols))
        for k in range(1, kmax + 1):
            w.writerow([k] + [c.get(k, 0) for c in cols.values()])
    pl, ll = pooled(met, skip=skip), pooled(met, last)
    draw_trees(a, label, color, nodes, tree, met)
    # per-aspect branching figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 4.6))
    ks = np.arange(1, max(pl) + 1)
    tot = sum(pl.values())
    ax1.bar(ks - 0.2, [pl.get(k, 0) / tot for k in ks], 0.4, color=color, edgecolor=SURF, label=f"Reliable editions pooled ({tot} internal nodes)")
    totl = sum(ll.values())
    ax1.bar(ks + 0.2, [ll.get(k, 0) / totl for k in ks], 0.4, color=MUTED, edgecolor=SURF, label=f"{last} only ({totl} internal nodes)")
    ax1.set_yscale("log")
    ax1.set_xlabel("Children of an internal node (branching factor)")
    ax1.set_ylabel("Share of internal nodes (log scale)")
    ax1.set_xticks(ks)
    ax1.legend(fontsize=8.5)
    ax1.set_title("Branching-factor distribution", loc="left", fontsize=11, fontweight="bold")
    ys = list(met)
    ax2.plot(ys, [met[y]["mean_branching"] for y in ys], color=color, lw=2, marker="o", ms=4, markeredgecolor=SURF, label="mean branching")
    ax2.plot(ys, [met[y]["max_branching"] for y in ys], color=MUTED, lw=1.5, marker="s", ms=3.5, markeredgecolor=SURF, label="largest branching")
    ax2.set_xlabel("Edition year")
    ax2.set_ylabel("Children per internal node")
    ax2.legend(fontsize=8.5)
    ax2.set_title("Branching over time", loc="left", fontsize=11, fontweight="bold")
    fig.suptitle(f"{label}: branching factor of the content tree", x=0.01, ha="left", fontsize=13, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(FIG / f"{a}_branching.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(a, "raw reliable", dict(sorted(pl.items())), "| contracted reliable", dict(sorted(cols["contracted_reliable_editions"].items())), "| latest", last, dict(sorted(ll.items())))

# comparison figures
fig, axs = plt.subplots(1, 3, figsize=(16, 4.6))
w = 0.8 / len(ASPECTS)
maxk = max(max(pooled(d[4], skip=UNRELIABLE[a_])) for a_, d in data.items())
ks = np.arange(1, maxk + 1)
for j, (key, ttl) in enumerate((("bf", "All nodes"), ("bfc", "single-child concepts removed"))):
    for i, (a_, (label, color, nodes, tree, met)) in enumerate(data.items()):
        pl = pooled(met, key=key, skip=UNRELIABLE[a_])
        tot = sum(pl.values())
        axs[j].bar(ks + (i - (len(ASPECTS) - 1) / 2) * w, [pl.get(k, 0) / tot for k in ks], w, color=color, edgecolor=SURF, label=f"{label} (n={tot})")
    axs[j].set_yscale("log")
    axs[j].set_xticks(ks)
    axs[j].set_xlabel("Children of an internal node")
    axs[j].set_ylabel("Share of internal nodes (log scale)")
    axs[j].legend(fontsize=8.5)
    axs[j].set_title(f"Branching factor: {ttl}", loc="left", fontsize=10.5, fontweight="bold")
for a_, (label, color, nodes, tree, met) in data.items():
    ys = [y for y in met if y not in UNRELIABLE[a_]]
    axs[2].plot(ys, [met[y]["mean_branching"] for y in ys], color=color, lw=2, marker="o", ms=3.5, markeredgecolor=SURF, label=label)
axs[2].set_xlabel("Edition year")
axs[2].set_ylabel("Mean children per internal node")
axs[2].legend(fontsize=8.5)
axs[2].set_title("Mean branching over time", loc="left", fontsize=10.5, fontweight="bold")
fig.suptitle("Branching factor of the five aspect trees: reliable editions only, with and without single-child concepts", x=0.01, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(FIG / "aspects_branching_compare.png", dpi=150, bbox_inches="tight")
plt.close(fig)

fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
for a, (label, color, nodes, tree, met) in data.items():
    ys = list(met)
    axs[0].plot(ys, [met[y]["provisions"] for y in ys], color=color, lw=2, label=label)
    axs[1].plot(ys, [met[y]["depth"] for y in ys], color=color, lw=2, label=label)
    axs[2].plot(ys, [met[y]["locations"] for y in ys], color=color, lw=2, label=label)
for ax, t in zip(axs, ("Provisions in the tree", "Depth of the tree", "Distinct printed locations")):
    ax.set_title(t, loc="left", fontsize=11, fontweight="bold")
    ax.set_xlabel("Edition year")
    for y in (1884, 1939, 1947, 1980, 2000, 2017):
        ax.axvline(y, color=AXIS, lw=0.7, ls=(0, (3, 3)), zorder=0)
axs[0].legend(fontsize=8.5)
fig.suptitle("Growth and scatter of each aspect: how many rules, how deep, and in how many places they are printed", x=0.01, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.92))
fig.savefig(FIG / "aspects_growth_dispersion.png", dpi=150, bbox_inches="tight")
plt.close(fig)
# branching evolution: for every aspect, the number of internal nodes with each branching factor in every edition (hatched = unreliable printing)
allys = sorted({y for d in data.values() for y in d[4]})
fig, axs = plt.subplots(len(data), 1, figsize=(13, 3.3 * len(data)))
kpal = {1: "#c9d9ee", 2: "#8db4e2", 3: "#2a78d6", 4: "#eda100", 5: "#eb6834", 6: "#e87ba4", 7: "#008300", 8: "#52514e", 9: "#0b0b0b", 10: "#0b0b0b"}
for ax, (a_, (label, color, nodes, tree, met)) in zip(axs, data.items()):
    ys = list(met)
    xs = np.array([allys.index(y) for y in ys])
    bottom = np.zeros(len(ys))
    for k in range(1, max(max(m["bf"]) for m in met.values()) + 1):
        h = np.array([met[y]["bf"].get(k, 0) for y in ys], float)
        if h.sum() == 0:
            continue
        bars = ax.bar(xs, h, 0.8, bottom=bottom, color=kpal.get(k, "#0b0b0b"), edgecolor=SURF, linewidth=0.4, label=f"{k} child" + ("ren" if k > 1 else ""))
        for b, y in zip(bars, ys):
            if y in UNRELIABLE[a_]:
                b.set_hatch("///")
        bottom += h
    ax.set_xticks(range(len(allys)))
    ax.set_xticklabels([str(y) for y in allys], rotation=90, fontsize=7)
    ax.set_xlim(-0.7, len(allys) - 0.3)
    ax.set_ylabel("Internal nodes")
    ax.set_title(label, loc="left", fontsize=11, fontweight="bold")
    ax.legend(ncol=10, fontsize=7.5, loc="lower left", bbox_to_anchor=(0.12, 1.0), frameon=False, handlelength=1)
    ax.grid(axis="x", visible=False)
fig.suptitle("Branching evolution: internal nodes by number of children, in every edition (hatched = unreliable printing)", x=0.01, ha="left", fontsize=13, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.97), h_pad=2.2)
fig.savefig(FIG / "aspects_branching_evolution.png", dpi=130, bbox_inches="tight")
plt.close(fig)

print("done")
