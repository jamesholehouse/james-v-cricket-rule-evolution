"""16_annotated_trees.py - annotated PDF of the evolved rule tree for the no-ball, follow-on, wide-ball and declaration aspects.
Same design as script 15 (L.B.W.), but box labels are the node labels and descriptions in data/aspects/<a>/nodes.csv, and the numbered reasons are
the cause labels (driver on_field_play, rule_interaction, economic or external) of the change events that added or modified the node."""
import re
import textwrap
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, Patch, PathPatch
from matplotlib.path import Path as MPath
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
ev = pd.read_csv(ROOT / "data/categories/event_labels_all.csv").drop_duplicates("event_id").set_index("event_id")
CAUSAL = {"on_field_play": "play on the field", "rule_interaction": "knock-on from another rule", "economic": "economy", "external": "external force"}
ERAS = [(0, "1752-1788", "#7f3b08"), (1789, "1803-1857", "#c66a0a"), (1858, "1884-1900", "#a8323e"), (1901, "1902-1932", "#d9a400"),
        (1933, "1939-1968", "#2f8f46"), (1969, "1980-1992", "#2a68c8"), (1993, "2000-2019", "#7b3fb0")]
era = lambda y: [c for s, _, c in ERAS if y >= s][-1]
ASPECTS = {"noball": ("no-ball", "No-ball", [1806, 1809, 1828, 1830, 1835, 1857]), "followon": ("follow-on", "Follow-on", [1857, 1884, 1890, 1900]),
           "wide": ("wide-ball", "Wide ball", [1806, 1809, 1828, 1830, 1835, 1857]), "declare": ("declaration and forfeiture", "Declaration", [1890, 1900])}


def short(text, limit=420):
    out = ""
    for s in re.split(r"(?<=[.])\s+(?=[A-Z'\"])", str(text)):
        if out and len(out) + len(s) > limit:
            break
        out = (out + " " + s).strip()
    return out


def build(a, name, title, unreliable):
    d = ROOT / "data/aspects" / a
    n = pd.read_csv(d / "nodes.csv").set_index("node_id")
    t = pd.read_csv(d / "tree_by_edition.csv")
    c = pd.read_csv(d / "changes.csv")
    parent = t.sort_values("edition", kind="stable").groupby("node_id").parent_id.last()
    ids = list(n.index)
    root = next(i for i in ids if n.kind[i] == "root")
    kids = {i: sorted([k for k in ids if parent.get(k) == i], key=lambda k: (n.first_edition[k], k)) for i in ids}
    # numbered reasons
    causes, node_causes = [], {}
    for r in c[c.change_type.isin(["add", "modify"])].sort_values("edition_to").itertuples():
        if n.kind[r.node_id] != "provision" or not isinstance(r.event_ids, str):
            continue
        for e in [x.strip() for x in r.event_ids.split(";")]:
            if e in ev.index and ev.driver[e] in CAUSAL:
                key = short(ev.rationale[e])
                found = next((k for k, x in enumerate(causes) if x[3] == key), None)
                if found is None:
                    causes.append((int(r.edition_to), CAUSAL[ev.driver[e]], str(ev.basis[e]), key))
                    found = len(causes) - 1
                node_causes.setdefault(r.node_id, [])
                if found + 1 not in node_causes[r.node_id]:
                    node_causes[r.node_id].append(found + 1)
    WRAP = 60
    text, height = {}, {}
    for i in ids:
        if n.kind[i] == "provision":
            head = textwrap.wrap(n.label[i] + (" [" + ", ".join(map(str, node_causes[i])) + "]" if i in node_causes else ""), 34 if pd.notna(n.last_edition[i]) else 46)
            body = textwrap.wrap(str(n.description[i]), WRAP)
            text[i] = (head, body)
            height[i] = 0.14 + 0.17 * len(head) + 0.145 * len(body)  # inches
        else:
            head = textwrap.wrap(n.label[i], 40)
            text[i] = (head, [])
            height[i] = 0.28 + 0.19 * len(head)
    pos, depth, cur = {}, {}, [0.0]

    def place(i, dp):
        depth[i] = dp
        if not kids[i]:
            pos[i] = cur[0] + height[i] / 2
            cur[0] += height[i] + 0.1
            return
        start = cur[0]
        for k in kids[i]:
            place(k, dp + 1)
        pos[i] = (pos[kids[i][0]] + pos[kids[i][-1]]) / 2
        pos[i] = max(pos[i], start + height[i] / 2)
        cur[0] = max(cur[0], pos[i] + height[i] / 2 + 0.1)
        if dp == 1:
            cur[0] += 0.15

    place(root, 0)
    assert len(pos) == len(ids)
    maxd = max(depth.values())
    X = {0: 0.2}
    W = {0: 2.2}
    for dp in range(1, maxd + 1):
        X[dp] = X[dp - 1] + W[dp - 1] + 0.45
        W[dp] = 4.3
    width = X[maxd] + W[maxd] + 0.2
    width = max(width, 15.0)
    top = 1.75
    fh = top + cur[0] + 0.2
    fig = plt.figure(figsize=(width, fh))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width); ax.set_ylim(fh, 0); ax.axis("off")
    Y = lambda i: pos[i] + top
    for i in ids:
        for k in kids[i]:
            x0, x1 = X[depth[i]] + W[depth[i]], X[depth[k]]
            ax.add_patch(PathPatch(MPath([(x0, Y(i)), (x1 - 0.22, Y(i)), (x1 - 0.22, Y(k)), (x1, Y(k))], [1, 2, 2, 2]), fill=False, ec="#a8a8a0", lw=1))
    for i in ids:
        first = int(n.first_edition[i])
        col = era(first)
        gone = pd.notna(n.last_edition[i])
        prov = n.kind[i] == "provision"
        dp, h = depth[i], height[i]
        y0 = Y(i) - h / 2
        ax.add_patch(FancyBboxPatch((X[dp], y0), W[dp], h, boxstyle="round,pad=0,rounding_size=0.07", ls="--" if gone else "-", lw=1.6, ec=col,
                                    fc="#ffffff" if gone else (matplotlib.colors.to_rgba(col, 0.13) if prov else col)))
        span = f"{first} to {int(n.last_edition[i])}, gone" if gone else str(first)
        head, body = text[i]
        tc = "#111111" if prov or gone else "#ffffff"
        if prov:
            ax.text(X[dp] + 0.09, y0 + 0.06, "\n".join(head), va="top", fontsize=8.6, fontweight="bold", color=tc, linespacing=1.2)
            ax.text(X[dp] + W[dp] - 0.08, y0 + 0.06, span, va="top", ha="right", fontsize=7.6, fontweight="bold", color=col)
            ax.text(X[dp] + 0.09, y0 + 0.08 + 0.17 * len(head), "\n".join(body), va="top", fontsize=7.8, color="#222222", linespacing=1.15)
        else:
            ax.text(X[dp] + W[dp] / 2, y0 + 0.08, "\n".join(head), va="top", ha="center", fontsize=9.6, fontweight="bold", color=tc)
            ax.text(X[dp] + W[dp] / 2, y0 + h - 0.05, "from " + span, va="bottom", ha="center", fontsize=7.5, color=tc)
    ax.text(0.2, 0.2, f"The evolved {name} tree", fontsize=21, fontweight="bold", va="top")
    ax.text(0.2, 0.68, "Every rule that has ever been part of this aspect, placed by what it is about. Colour = edition in which it first appears. Dashed boxes no longer exist.\n"
                       "Numbers in [ ] point to a recorded reason (following pages); a box without a number has none. Position is under the node's most recent parent.", fontsize=10, va="top", color="#333333")
    fig.legend(handles=[Patch(color=col, label=lab) for _, lab, col in ERAS], loc="upper left", ncol=7, fontsize=9.5, frameon=False,
               bbox_to_anchor=(0.2 / width, 1 - 1.15 / fh), title="First appears in", alignment="left")
    out = ROOT / f"figures/aspects/{a}_tree_annotated.pdf"
    with PdfPages(out) as pdf:
        pdf.savefig(fig)
        fig.savefig(out.with_suffix(".png"), dpi=150)
        plt.close(fig)
        note = ("Each reason is the label of the whole Law change in which the rule was added or altered, so it can cover more than that one rule. Reasons were drafted by an AI and have not "
                "been checked by a person; 'stated' means a source states it, 'inferred' or 'conjecture' means it does not. Years are the first dataset edition that prints a rule, which can lag "
                f"the decision. Unreliable printings for this aspect: {', '.join(map(str, unreliable))}. The grouping into branches is an analytical choice, not the MCC's.")
        blocks = [(f"[{k + 1}]  {y}   {cat}   ({basis})", textwrap.wrap(txt, 135)) for k, (y, cat, basis, txt) in enumerate(causes)]
        page, y = None, 0
        H = 11.0

        def new_page(head):
            p = plt.figure(figsize=(15, H))
            p.text(0.04, 1 - 0.4 / H, head, fontsize=16, fontweight="bold", va="top")
            return p, 1.0

        page, y = new_page(f"{title}: recorded reasons")
        page.text(0.04, 1 - y / H, textwrap.fill(note, 150), fontsize=10.5, va="top", color="#333333")
        y += 1.1
        if not blocks:
            page.text(0.04, 1 - y / H, "No change in this aspect has a recorded causal reason.", fontsize=11, va="top")
        for head, lines in blocks:
            need = 0.3 + 0.2 * len(lines) + 0.18
            if y + need > H - 0.4:
                pdf.savefig(page); plt.close(page)
                page, y = new_page(f"{title}: recorded reasons (continued)")
            page.text(0.04, 1 - y / H, head, fontsize=11, fontweight="bold", va="top")
            page.text(0.06, 1 - (y + 0.28) / H, "\n".join(lines), fontsize=10, va="top", linespacing=1.3)
            y += need
        pdf.savefig(page); plt.close(page)
    print(a, "nodes", len(ids), "reasons", len(causes), "boxes with reason", len(node_causes), "page inches", round(width), round(fh))


for a, (name, title, unrel) in ASPECTS.items():
    build(a, name, title, unrel)
