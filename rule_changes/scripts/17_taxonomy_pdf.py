"""Render the v1.0 taxonomy as a PDF summary (rule_changes/TAXONOMY_v1.pdf).

Reads rule_changes/schema/taxonomy_v1.json for the subtype lists; the one-line
meanings are written here. Uses matplotlib only (no extra dependencies).
Run from the repo root:  .venv/bin/python rule_changes/scripts/17_taxonomy_pdf.py
"""
import json
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

T = json.load(open("rule_changes/schema/taxonomy_v1.json"))
OUT = "rule_changes/TAXONOMY_v1.pdf"
W, H = 8.27, 11.69          # A4 inches
MX, TOP, BOT = 0.6, 11.15, 0.7
INK, GREY, RULE, HEAD = "#1f2933", "#52606d", "#cbd2d9", "#e4e7eb"


def subs(axis, value):
    v = T["axes"][axis]["values"][value]
    s = v.get("subtypes", [])
    return ", ".join(s) if isinstance(s, list) else ", ".join(s.keys())


FORM = [
    ("not_a_change", "Differs only through transcription, OCR, clean-up or edition artefacts. Not a change to the Laws."),
    ("wording", "Rewording that need not change what the rule requires, but may change how it is read or enforced."),
    ("restructure", "Material is merged, split, moved or re-ordered; the rule is unchanged."),
    ("rule_content", "A provision is added, removed or altered so that what is required or permitted may change."),
    ("baseline", "The starting position (Rait Kerr serials 1-21); not a change."),
]
DRIVER = [
    ("on_field_play", "The game as played: innovations, abuses, balance, fairness, recurring situations."),
    ("rule_interaction", "Another provision changed or disagrees, so this one must follow or be reconciled."),
    ("external", "A force from outside the game: equipment, ground and pitch, medicine and safety, law and society, dress."),
    ("economic", "Betting, time per match, fixtures, professionalism, cost."),
    ("editorial", "Housekeeping of the Laws themselves, with no new policy."),
    ("unknown", "A real change with no stated or implied cause; left unexplained rather than guessed."),
    ("N/A", "No driver applies (artefacts and baseline)."),
]
ORIGIN = [
    ("endogenous_play", "Arises from play on the field, deliberate or accidental.", "on_field_play"),
    ("endogenous_rulebook", "Arises from the rulebook's own logic.", "rule_interaction, editorial"),
    ("exogenous", "Cultural, technological, medical, social or commercial forces.", "external, economic"),
    ("mixed", "Both; only by override, with a written reason.", "override only"),
    ("unknown", "Undetermined.", "unknown driver; also avoid_draws, quality_of_play, elasticity_for_conditions"),
    ("N/A", "No origin applies.", "N/A driver"),
]
BASIS = [
    ("stated", "A registered source states the cause of this specific change."),
    ("attributed", "Recollection or claim attributed to a named person or body."),
    ("inferred", "Cause inferred from context; a preface stating the aim of a whole revision counts here."),
    ("conjecture", "The source's own guess."),
    ("derived", "Established mechanically from the text itself (artefacts)."),
    ("none", "No cause given, so the driver is unknown."),
]
CONVENTIONS = [
    "Form: rule_content if a rewording could change how the game is officiated; wording only for pure rewording, renaming or tidying.",
    "When an event does several things, the highest-ranked form is primary (rule_content > restructure > wording > not_a_change); the other goes in a secondary slot (one per axis).",
    "legislated_practice is a deliberate, standing practice the Laws already address. single_incident needs a documented incident.",
    "Origin follows where the cause arises, not the driver subtype: a hazard created by players (e.g. deliveries over head height) is endogenous_play even under external / medical_safety; environmental hazards (weather, light) are exogenous. ground_and_pitch defaults to endogenous_play (the pitch is part of the game); weather and light cases are overridden to exogenous. Overriding the derived origin needs a written reason.",
    "rule_interaction is used only when the other provision can be named: consequential = this provision must follow a change elsewhere; conflict_resolution = two provisions clashed; gap_filling = nothing covered the case (the default for a new ruling on an uncovered case; no incident in play need be documented, origin endogenous_rulebook).",
    "recurring_situation is used only when the change is plainly about something routine in play, or the owner says so (origin endogenous_play).",
    "tactic_abuse = exploiting or breaking the Laws for advantage; legislated_practice = a deliberate, standing practice the Laws already address.",
    "Groundskeeping rules go under external / ground_and_pitch. Codification and clarification go under editorial.",
    "basis = stated only when a registered source states the cause of that specific change. Prefaces stating the aim of a whole revision give inferred.",
    "An unknown driver must have basis none; not_a_change must have basis derived.",
]


class Doc:
    def __init__(self, pdf):
        self.pdf, self.n = pdf, 0
        self.new_page()

    def new_page(self):
        if getattr(self, "fig", None) is not None:
            self.footer()
            self.pdf.savefig(self.fig)
            plt.close(self.fig)
        self.n += 1
        self.fig = plt.figure(figsize=(W, H))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, W)
        self.ax.set_ylim(0, H)
        self.ax.axis("off")
        self.y = TOP

    def footer(self):
        self.ax.text(MX, 0.4, "Laws of Cricket rule-change dataset - taxonomy v1.0", fontsize=7, color=GREY)
        self.ax.text(W - MX, 0.4, f"page {self.n}", fontsize=7, color=GREY, ha="right")

    def need(self, h):
        if self.y - h < BOT:
            self.new_page()

    def title(self, text, size=15):
        self.need(2.2 if size < 15 else 0.5)   # keep a heading with its table
        self.ax.text(MX, self.y, text, fontsize=size, fontweight="bold", color=INK, va="top")
        self.y -= 0.42 if size >= 15 else 0.34

    def para(self, text, size=8.5, color=INK, width=118, indent=0.0, bullet=False):
        lines = textwrap.wrap(text, width=width) or [""]
        h = 0.155 * len(lines) + 0.07
        self.need(h)
        for i, ln in enumerate(lines):
            x = MX + indent + (0.18 if bullet else 0)
            if bullet and i == 0:
                self.ax.text(MX + indent, self.y, "-", fontsize=size, color=color, va="top")
            self.ax.text(x, self.y, ln, fontsize=size, color=color, va="top")
            self.y -= 0.155
        self.y -= 0.07

    def table(self, header, rows, fracs, wraps, size=7.8):
        total = W - 2 * MX
        xs = [MX]
        for f in fracs:
            xs.append(xs[-1] + f * total)

        def cell_lines(r):
            return [textwrap.wrap(str(c), width=w) or [""] for c, w in zip(r, wraps)]

        def draw(r, head=False):
            cl = cell_lines(r)
            nl = max(len(c) for c in cl)
            h = 0.145 * nl + 0.12
            self.need(h + 0.05)
            top = self.y
            if head:
                self.ax.add_patch(plt.Rectangle((MX, top - h), total, h, color=HEAD, lw=0))
            for i, lines in enumerate(cl):
                for j, ln in enumerate(lines):
                    self.ax.text(xs[i] + 0.06, top - 0.07 - 0.145 * j, ln, fontsize=size, va="top",
                                 color=INK, fontweight="bold" if (head or i == 0) else "normal",
                                 family="monospace" if (i == 0 and not head) else None)
            self.y -= h
            self.ax.plot([MX, MX + total], [self.y, self.y], color=RULE, lw=0.5)

        self.need(1.4)   # keep the header with its first rows
        draw(header, head=True)
        for r in rows:
            draw(r)
        self.y -= 0.22


with PdfPages(OUT) as pdf:
    d = Doc(pdf)
    d.title("Taxonomy for rule changes in the Laws of Cricket", 17)
    d.para("Version 1.0, in use from 2026-12-11. Every change event between consecutive editions (1752-2019) gets three labels - form, driver and origin - plus an evidence layer (basis and confidence). Source of truth: rule_changes/schema/taxonomy_v1.json.", color=GREY)
    d.y -= 0.1

    d.title("Axis 1: form - what happened to the text of the Laws?", 12)
    d.table(["Value", "Meaning", "Subtypes"],
            [(v, m, subs("form", v)) for v, m in FORM], [0.16, 0.39, 0.45], [17, 44, 52])

    d.title("Axis 2: driver - what prompted the change?", 12)
    d.table(["Value", "Meaning", "Subtypes"],
            [(v, m, subs("driver", v)) for v, m in DRIVER], [0.18, 0.29, 0.53], [18, 32, 62])
    d.para("A second component of an event goes in driver_secondary (one secondary slot per axis).", color=GREY)

    d.title("Axis 3: origin - is the cause endogenous or exogenous to cricket?", 12)
    d.table(["Value", "Meaning", "Derived from driver"],
            [(v, m, f) for v, m, f in ORIGIN], [0.19, 0.38, 0.43], [20, 42, 48])
    d.para("Origin is derived from the driver and can be overridden. It stays unknown for three driver subtypes whose origin is a judgement call (avoid_draws, quality_of_play, elasticity_for_conditions) - an open decision. fairness_spirit is endogenous_play: the Spirit of the Game is a norm governing how players behave in a match.", color=GREY)

    d.title("Evidence layer (separate from the axes)", 12)
    d.table(["basis", "Meaning"], BASIS, [0.15, 0.85], [16, 110])
    d.para("confidence: high, medium or low.", color=GREY)

    d.title("Working conventions", 12)
    for c in CONVENTIONS:
        d.para(c, bullet=True)
    d.footer()
    d.pdf.savefig(d.fig)
    plt.close(d.fig)
print("wrote", OUT)
