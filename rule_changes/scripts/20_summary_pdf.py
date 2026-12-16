"""20_summary_pdf.py - render PROJECT_SUMMARY.md to rule_changes/PROJECT_SUMMARY.pdf (matplotlib only).

    .venv/bin/python rule_changes/scripts/20_summary_pdf.py

A small markdown renderer: headings, paragraphs, bullet and numbered lists, pipe tables, fenced code and images (paths relative to rule_changes/).
Inline markup (**bold**, `code`) is shown as plain text. Check the result with pdftoppm and pdftotext (see the verification notes in HANDOFF.md).
"""
import re
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties

ROOT = Path(__file__).resolve().parents[1]
import sys
DOCS = [sys.argv[1]] if len(sys.argv) > 1 else ["PROJECT_SUMMARY.md"]   # optional argument: another markdown file under rule_changes/
OUT = ROOT / (Path(DOCS[0]).stem + ".pdf")

W, H = 8.27, 11.69
ML, MR, MT, MB = 0.75, 0.75, 0.7, 0.75
TW = W - ML - MR
INK, MUTED, RULE, HEADBG = "#0b0b0b", "#6b6a66", "#c3c2b7", "#eeede7"
FP = {"body": FontProperties(family="DejaVu Sans", size=8.6), "bold": FontProperties(family="DejaVu Sans", size=8.6, weight="bold"),
      "mono": FontProperties(family="DejaVu Sans Mono", size=7.2)}
SIZES = {1: 17, 2: 12.5, 3: 10}

fig0 = plt.figure(figsize=(W, H), dpi=72)
RENDERER = fig0.canvas.get_renderer()


def text_w(s, fp):
    return RENDERER.get_text_width_height_descent(s, fp, False)[0] / 72.0


def wrap(s, width, fp):
    out, line = [], ""
    for word in s.split():
        t = (line + " " + word).strip()
        if text_w(t, fp) <= width or not line:
            line = t
        else:
            out.append(line)
            line = word
    if line:
        out.append(line)
    return out or [""]


def clean(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)
    return s.replace("~", "~")


class Doc:
    def __init__(self):
        self.pdf = PdfPages(OUT)
        self.n = 0
        self.fig = None
        self.new_page()

    def new_page(self):
        if self.fig is not None:
            self.close_page()
        self.fig = plt.figure(figsize=(W, H), dpi=72)
        self.fig.patch.set_facecolor("white")
        self.y = H - MT
        self.n += 1

    def close_page(self):
        self.fig.text(W / 2 / W, 0.4 / H, f"Rule-change project summary  |  page {self.n}", ha="center", va="center", fontsize=7, color=MUTED)
        self.pdf.savefig(self.fig)
        plt.close(self.fig)

    def need(self, h):
        if self.y - h < MB:
            self.new_page()

    def put(self, x, s, fp, size=None, color=INK, y=None):
        self.fig.text(x / W, (y if y is not None else self.y) / H, s, fontproperties=fp, fontsize=size or fp.get_size(), color=color, va="top", ha="left")

    def lines(self, s, fp, x=ML, width=TW, lead=1.42, color=INK, size=None, bullet=None):
        size = size or fp.get_size()
        f2 = fp.copy()
        f2.set_size(size)
        ls = wrap(s, width - (0.16 if bullet else 0), f2)
        lh = size * lead / 72
        for i, l in enumerate(ls):
            self.need(lh)
            if i == 0 and bullet:
                self.put(x, bullet, f2, color=color)
            self.put(x + (0.16 if bullet else 0), l, f2, color=color)
            self.y -= lh

    def heading(self, level, s):
        size = SIZES[level]
        self.need(size * 2.6 / 72 + 1.0)
        self.y -= {1: 0.12, 2: 0.14, 3: 0.08}[level]
        fp = FP["bold"].copy()
        fp.set_size(size)
        for l in wrap(clean(s), TW, fp):
            self.put(ML, l, fp)
            self.y -= size * 1.35 / 72
        if level <= 2:
            self.fig.add_artist(plt.Line2D([ML / W, (W - MR) / W], [(self.y + 0.03) / H] * 2, color=RULE, lw=0.8))
        self.y -= 0.06

    def table(self, rows):
        ncol = max(len(r) for r in rows)
        rows = [r + [""] * (ncol - len(r)) for r in rows]
        mx = [max(len(clean(r[c])) for r in rows) for c in range(ncol)]
        wts = [max(min(m, 60) ** 0.75, 4) for m in mx]
        fpm = FP["bold"].copy()
        fpm.set_size(7.4)
        minw = [max(text_w(wd, fpm) for r in rows for wd in clean(r[c]).split() or [""]) + 0.2 for c in range(ncol)]
        cw = [TW * w / sum(wts) for w in wts]
        cw = [max(c, m) for c, m in zip(cw, minw)]
        extra = sum(cw) - TW
        if extra > 0:
            free = [i for i in range(ncol) if cw[i] > minw[i] + 0.05]
            tot = sum(cw[i] - minw[i] for i in free) or 1
            cw = [c - (extra * (c - m) / tot if i in free else 0) for i, (c, m) in enumerate(zip(cw, minw))]
        fp = FP["body"].copy()
        fp.set_size(7.4)
        fpb = FP["bold"].copy()
        fpb.set_size(7.4)
        lh = 7.4 * 1.38 / 72
        for ri, r in enumerate(rows):
            cells = [wrap(clean(c), cw[ci] - 0.26, fpb if ri == 0 else fp) for ci, c in enumerate(r)]
            h = max(len(c) for c in cells) * lh + 0.08
            self.need(h)
            if ri == 0:
                self.fig.add_artist(plt.Rectangle((ML / W, (self.y - h) / H), TW / W, h / H, facecolor=HEADBG, edgecolor="none"))
            x = ML
            for ci, cell in enumerate(cells):
                yy = self.y - 0.04
                for l in cell:
                    self.put(x + 0.05, l, fpb if ri == 0 else fp, y=yy)
                    yy -= lh
                x += cw[ci]
            self.fig.add_artist(plt.Line2D([ML / W, (W - MR) / W], [(self.y - h) / H] * 2, color=RULE, lw=0.5))
            self.y -= h
        self.y -= 0.1

    def image(self, path, alt):
        p = (ROOT / path).resolve()
        if not p.exists():
            self.lines(f"[missing image: {path}]", FP["body"], color="red")
            return
        img = plt.imread(p)
        ih, iw = img.shape[:2]
        w = TW
        h = w * ih / iw
        maxh = H - MT - MB - 0.2
        if h > maxh:
            h, w = maxh, maxh * iw / ih
        self.need(h + 0.1)
        ax = self.fig.add_axes([ML / W, (self.y - h) / H, w / W, h / H])
        ax.imshow(img, interpolation="none")
        ax.axis("off")
        self.y -= h + 0.12

    def code(self, lines):
        fp = FP["mono"]
        lh = 7.2 * 1.35 / 72
        for l in lines:
            for piece in textwrap.wrap(l, 105, subsequent_indent="    ") or [""]:
                self.need(lh)
                self.put(ML + 0.1, piece, fp, color="#333333")
                self.y -= lh
        self.y -= 0.08

    def finish(self):
        self.close_page()
        self.pdf.close()


def render(doc, md, first):
    if not first:
        doc.new_page()
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            doc.y -= 0.06
            i += 1
            continue
        m = re.match(r"^(#{1,3})\s+(.*)", ln)
        if m:
            doc.heading(len(m.group(1)), m.group(2))
            i += 1
            continue
        if ln.startswith("```"):
            j = i + 1
            blk = []
            while j < len(lines) and not lines[j].startswith("```"):
                blk.append(lines[j])
                j += 1
            doc.code(blk)
            i = j + 1
            continue
        m = re.match(r"^!\[(.*?)\]\((.*?)\)", ln)
        if m:
            doc.image(m.group(2), m.group(1))
            i += 1
            continue
        if ln.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            doc.table(rows)
            continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", ln)
        if m:
            indent = len(m.group(1)) // 2
            txt = m.group(3)
            j = i + 1
            while j < len(lines) and lines[j].startswith("  ") and not re.match(r"^\s*([-*]|\d+\.)\s+", lines[j]) and lines[j].strip():
                txt += " " + lines[j].strip()
                j += 1
            b = "•" if m.group(2) in "-*" else m.group(2)
            doc.lines(clean(txt), FP["body"], x=ML + 0.15 * indent, width=TW - 0.15 * indent, bullet=b)
            doc.y -= 0.03
            i = j
            continue
        txt = ln.strip()
        j = i + 1
        while j < len(lines) and lines[j].strip() and not re.match(r"^(#{1,3}\s|\s*([-*]|\d+\.)\s|\||```|!\[)", lines[j]):
            txt += " " + lines[j].strip()
            j += 1
        doc.lines(clean(txt), FP["body"])
        doc.y -= 0.05
        i = j


doc = Doc()
for k, name in enumerate(DOCS):
    render(doc, (ROOT / name).read_text(), first=(k == 0))
doc.finish()
print("wrote", OUT, "pages:", doc.n)
