"""15_lbw_annotated_tree.py - annotated PDF of the evolved L.B.W. tree (all nodes that ever existed, coloured by year of introduction).
The short labels below are hand-written summaries of data/aspects/lbw/{nodes,changes}.csv; the tree structure and years come from the data."""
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
n = pd.read_csv(ROOT / "data/aspects/lbw/nodes.csv").set_index("node_id")
t = pd.read_csv(ROOT / "data/aspects/lbw/tree_by_edition.csv")
parent = t.sort_values("edition").groupby("node_id").parent_id.last()
plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})

# node -> (title, what the change did, cause note number or None)
L = {
 "LBW": ("LEG BEFORE WICKET", "", None),
 "C01": ("Which part of the batsman", "", None), "C02": ("Line and pitch of the ball", "", None), "C05": ("Bat first / first contact", "", None),
 "C06": ("Umpire's judgement", "", None), "C07": ("Relation to other calls", "", None),
 "P01": ("The dismissal itself", "Out for stopping the ball with the body. Named 'leg before wicket' 1884; tied to stroke offered 1980.", None),
 "P23": ("Intent required", "Leg had to be put there 'with a design to stop the ball'. Dropped 1788: accidental stops now out.", None),
 "P02": ("Leg, then whole body", "1774 leg; 1788 foot or leg; 1823 any part of the person.", 1),
 "P05": ("Dress and equipment count", "Clothing, later equipment as worn, is part of the 'person'. 2000: detached items are not.", None),
 "P04": ("Only the bat-holding hand", "A free hand counts as the person, so a hit on it can be out.", None),
 "P03": ("Hand excluded", "A ball hitting the hand cannot give L.B.W. From 1980 the bat-holding hand counts as bat.", None),
 "P06": ("Hat deflection (note)", "A fallen hat deflecting the ball could give L.B.W.", None),
 "P07": ("Ball in line", "1788 pitched in line; 1823 delivered in line; c.1839 pitched in line again.", 2),
 "P08": ("Off-side pitching", "A ball pitching outside off can now give L.B.W.", 3),
 "P09": ("Full toss", "A ball intercepted before pitching can give L.B.W.", 4),
 "P10": ("Off side set by stance", "Changing stance mid-delivery does not move the off side.", None),
 "P11": ("Round the wicket (note)", "Bowling round the wicket can still give L.B.W.", 5),
 "P12": ("Break immaterial (note)", "It does not matter whether the ball turns.", 5),
 "P13": ("Impact in line", "Batsman must be struck between wicket and wicket: limits the off-side extension.", 3),
 "P14": ("Above bail height", "Impact may be above the bails if the ball would still hit.", 4),
 "P15": ("No stroke offered", "Without a genuine attempt to play, impact outside off can be out.", 6),
 "P16": ("Would have hit the wicket", "1774 leg prevented it; 1788 'would have hit': the umpire's hypothetical.", None),
 "P17": ("Path assumed to continue", "Umpire may not assume a full toss would turn or bounce over.", None),
 "P18": ("Bat or hand first: not out", "An edge or glove on to the pad is not L.B.W.", None),
 "P19": ("First interception only", "Only the first contact with the striker is judged.", None),
 "P20": ("Bat and pad together", "Simultaneous contact counts as bat first: not out.", None),
 "P21": ("Umpire's opinion", "Bowler's-end umpire decides. Dropped 2000 (covered by general umpire Laws).", None),
 "P22": ("Umpire's checklist (note)", "Questions to answer before giving out; absorbed into the Law 1980.", None),
 "P24": ("Fair ball only", "No-ball cannot give L.B.W. (older rule, now stated here).", None),
 "P25": ("Bowled takes precedence", "Off the body on to the stumps is Bowled, not L.B.W.", None),
 "P26": ("Hand is part of bat (note)", "Bat-holding hand treated as bat for catch, run-out and L.B.W.", None),
}
CAUSES = [
 (1, "1823", "stated", "Any part of the body: an extension in the bowler's favour (effect stated by a source)."),
 (2, "1823, c.1839", "stated", "Line of delivery: Rait Kerr says it was 'certainly designed to assist the bowler'; the pitching test later returned."),
 (3, "1937 (in 1939 edition)", "stated", "Rait Kerr: end of a reform campaign against pad play, made possible by improved pitches; trialled from the late 1920s."),
 (4, "1947", "stated", "Rait Kerr records closer definition in the 1947 Code (ball above the bails; wording on pitching)."),
 (5, "1902-1947", "inferred", "Explanatory notes to umpires; dropped in 1947 when the interpretations moved into the Law (no change in play)."),
 (6, "1972 (in 1980 edition)", "inferred", "Pad-play controversy; rests on web sources (Wikipedia and a cricket history site), not a primary source."),
]
ERAS = [(1774, "1774", "#7f3b08"), (1788, "1788", "#c66a0a"), (1902, "1902-1932 notes", "#d9a400"), (1939, "1939 (1937 reform)", "#2f8f46"),
        (1947, "1947-1962", "#12807f"), (1980, "1980", "#2a68c8"), (2000, "2000-2017", "#7b3fb0")]
era = lambda y: [c for s, _, c in ERAS if y >= s][-1]
key = lambda i: "LBW" if i == "LBW" else i.split(".")[1]

ids = list(n.index)
kids = {i: [k for k in ids if parent.get(k) == i] for i in ids}
for i in kids:
    kids[i].sort(key=lambda k: (n.first_edition[k], k))
pos, depth, row = {}, {}, [0.0]
def place(i, d):
    depth[i] = d
    if not kids[i]:
        pos[i] = row[0]; row[0] += 1
    else:
        for k in kids[i]:
            place(k, d + 1)
        pos[i] = (pos[kids[i][0]] + pos[kids[i][-1]]) / 2
    if d == 1:
        row[0] += 0.35
place("LBW", 0)
assert len(pos) == len(ids)

X = {0: 0.0, 1: 2.35, 2: 6.4, 3: 10.6, 4: 14.8}
W = {0: 2.0, 1: 3.7, 2: 3.8, 3: 3.8, 4: 3.8}
H = 0.86
total = row[0]
fig = plt.figure(figsize=(18, 17))
ax = fig.add_axes([0.01, 0.01, 0.98, 0.91])
ax.set_xlim(-0.1, 14.5); ax.set_ylim(total + 0.2, -0.8); ax.axis("off")
for i in ids:
    for k in kids[i]:
        x0, y0, x1, y1 = X[depth[i]] + W[depth[i]], pos[i], X[depth[k]], pos[k]
        xm = x1 - 0.18
        ax.add_patch(PathPatch(MPath([(x0, y0), (xm, y0), (xm, y1), (x1, y1)], [1, 2, 2, 2]), fill=False, ec="#a8a8a0", lw=1))
for i in ids:
    r = n.loc[i]
    title, text, cause = L[key(i)]
    y0, d = pos[i], depth[i]
    col = era(int(r.first_edition))
    gone = pd.notna(r.last_edition)
    concept = r.kind != "provision"
    h = H if not concept else 0.6
    ax.add_patch(FancyBboxPatch((X[d], y0 - h / 2), W[d], h, boxstyle="round,pad=0.0,rounding_size=0.08",
                                fc="#ffffff" if gone else (col if concept else matplotlib.colors.to_rgba(col, 0.13)),
                                ec=col, lw=1.8, ls="--" if gone else "-"))
    tc = "#ffffff" if concept and not gone else "#111111"
    span = f"{int(r.first_edition)}" + (f" to {int(r.last_edition)}, gone" if gone else "")
    mark = f"  [{cause}]" if cause else ""
    if concept:
        ax.text(X[d] + W[d] / 2, y0 - 0.09, title, ha="center", va="center", fontsize=9.5, fontweight="bold", color=tc)
        ax.text(X[d] + W[d] / 2, y0 + 0.17, "from " + span, ha="center", va="center", fontsize=7.5, color=tc)
    else:
        ax.text(X[d] + 0.1, y0 - 0.27, title + mark, va="center", fontsize=9, fontweight="bold", color=tc)
        ax.text(X[d] + W[d] - 0.1, y0 - 0.27, span if gone else str(int(r.first_edition)), ha="right", va="center", fontsize=8, fontweight="bold", color=col)
        ax.text(X[d] + 0.1, y0 - 0.12, textwrap.fill(text, 62), va="top", fontsize=8.2, color="#222222", linespacing=1.15)
fig.text(0.015, 0.985, "The evolved L.B.W. tree, 1774 to 2019", fontsize=22, fontweight="bold", va="top")
fig.text(0.015, 0.958, "Every rule that has ever been part of leg before wicket, placed by what it is about. Colour = edition in which it first appears. Dashed boxes no longer exist.\n"
                       "Numbers in [ ] point to the recorded reason (page 2); a box without a number has no recorded reason. Position is under the node's most recent parent.", fontsize=10.5, va="top", color="#333333")
fig.legend(handles=[Patch(color=c, label=l) for _, l, c in ERAS], loc="upper right", ncol=4, fontsize=10, frameon=False, bbox_to_anchor=(0.99, 0.99), title="First appears in")
out = ROOT / "figures/aspects/lbw_tree_annotated.pdf"
with PdfPages(out) as pdf:
    pdf.savefig(fig)
    fig.savefig(out.with_suffix(".png"), dpi=150)
    p2 = plt.figure(figsize=(18, 9))
    p2.text(0.04, 0.95, "Why the rules changed: the recorded reasons", fontsize=18, fontweight="bold", va="top")
    y = 0.85
    for num, when, basis, txt in CAUSES:
        p2.text(0.04, y, f"[{num}]", fontsize=13, fontweight="bold", va="top")
        p2.text(0.08, y, when, fontsize=12, va="top")
        p2.text(0.25, y, "stated by a source" if basis == "stated" else "inferred", fontsize=12, va="top", color="#2f6b45" if basis == "stated" else "#a05000")
        p2.text(0.39, y, textwrap.fill(txt, 95), fontsize=12, va="top")
        y -= 0.095
    p2.text(0.04, y - 0.02, textwrap.fill(
        "How to read this. Years are the first dataset edition that prints a rule, which can lag the decision (the 1937 reform shows in 1939, the 1972 change in 1980). "
        "The grouping into branches is an analytical choice, not the MCC's. The editions of 1806, 1809 and 1830 are unreliable printings. Short labels are summaries; the exact "
        "wording, sources and practical effect of each change are in data/aspects/lbw/ and in the tree viewer. These labels were drafted by an AI and have not been checked by a person.", 165),
        fontsize=11.5, va="top", color="#333333")
    pdf.savefig(p2)
print(out, len(ids), "nodes")
