# Hand-over to a new Claude Code session on another machine

Written 2026-12-08. The original laptop stays in the office for about a month, so this repository is the only thing you can count on having.
Read this file, then `CLAUDE.md`, then `rule_changes/README.md`. Where an older note (`CLAUDE.md`, `rule_changes/CONTINUATION.md`) disagrees with
this file about the state of the work, this file is newer.

## 1. Setup

```bash
git clone https://github.com/jamesholehouse/james-v-cricket-rule-evolution.git cricket-rule-evolution
```

```bash
cd cricket-rule-evolution
```

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -r rule_changes/requirements.txt
```

- `rule_changes/requirements.txt` covers the `rule_changes/` work. The root `requirements.txt` belongs to the manuscript figures and is separate.
- The new requirements file has not been tested on a clean install. On the old laptop, scripts 10-16 ran under the system Python 3.11, not the venv.
- `pdftotext` (poppler-utils) is needed only to re-read PDFs.
- Run scripts from the repo root. The review UI is `.venv/bin/python rule_changes/review_app/server.py`, then http://127.0.0.1:8765.
- Pushing needs credentials set up on the new machine (the owner does this). The old laptop pushed over SSH.
- Add the upstream remote if needed: `ZaniuSchiaaa/cricket-rule-evolution`.

**Not in git (the owner must copy these separately if wanted):**
- `schulz-papers/` (about 11 MB, 9 copyrighted PDFs). Needed to re-check the organisation-theory reading. Do not commit them.
- `s41586-026-11310-z.pdf` at the repo root. Not part of this work; leave it untracked.
- The earlier approved plan file mentioned in older notes no longer exists. Ignore references to it.

## 2. How the owner wants you to work

- The owner is James Holehouse, a co-author of the cricket paper. Quality over efficiency.
- Do not commit or push unless asked.
- Ask about small judgement calls (their example: whether "may" becoming "must" counts as a significant change).
- Earlier work was checked by independent Opus agents at the owner's request. Ask before spawning agents again.
- No claim without evidence. `basis = stated` only when a source states the cause of that specific change.
- In the desktop app, files outside the session folder cannot be downloaded, so open the session in this repository.

## 3. The project

Dataset of year-to-year changes across 44 editions (1752-2019) of the Laws of Cricket, plus per-aspect rule trees and a developing
organisation-theory direction. The underlying paper is described in `CLAUDE.md` (`cricket_PNAS_format-6.pdf` is a 0-byte failed copy and has never
been read; ask for a good copy).

### Change dataset
- 1,506 events, all labelled (category, cause, evidence basis, confidence): `rule_changes/data/categories/event_labels_all.csv`, final tables in
  `rule_changes/data/final/`. Relocation and renumbering are their own categories. Stated causes: `rule_changes/STATED_CAUSES.md`.
- Several verification rounds (`rule_changes/verification/`) found about nine in ten labels fully correct; stated-cause claims fared worst.
- **Human review has barely started** (`rule_changes/data/review/verdicts.jsonl`, 8 lines; about 750 rows queued). See `REVIEW_GUIDE.md`.
- Known data hazard: the AI clean-up of the digitised texts invented numbers where OCR was illegible (`DATA_INTEGRITY_FINDINGS.md`).

### Aspect trees
- Five built: L.B.W., no-ball, follow-on, wide ball, declaration (`rule_changes/data/aspects/<aspect>/`, spec in `ASPECT_TREES_SPEC.md`,
  checker `scripts/check_aspect.py`). Candidates for more: `ASPECT_CANDIDATES.md`.
- Each was rebuilt blind by an independent reviewer (`verification/H1`-`H5`). Some wide-ball (H4) items remain open.
- Figures: `scripts/11_aspect_trees.py`. Interactive viewer: `scripts/14_rule_tree_viewer.py` -> `review_app/trees.html`.
- Annotated PDFs: `figures/aspects/<aspect>_tree_annotated.pdf`. `scripts/15_lbw_annotated_tree.py` (L.B.W., hand-written labels);
  `scripts/16_annotated_trees.py` (other four, labels from `nodes.csv`, reasons pulled automatically from whole-Law cause labels, so a reason may
  cover more than the box that carries its number). The year colour bands differ between the two scripts. The wide and declaration PDFs and
  the reason pages have not been visually checked.

### Density dependence of rule births (after Schulz 1998)
Full write-up: `rule_changes/DENSITY_DEPENDENCE.md`; scripts 12 and 13.
- Pooled density exponent about +0.1 (interval spans zero); negative-binomial check about -0.4, also not significant.
- Strong "rules breed rules" (exponent 1) is ruled out. Schulz's negative dependence is not reproduced overall, though follow-on and
  declaration show it. Births rise with suspensions (possibly partly mechanical).
- Density and time correlate at 0.7-0.9, so they cannot be separated. Describe the result as inconclusive, not a failed replication.
- Whole code, log-log births against year: rate slope +0.15 (all editions) or +0.43 (reliable).

### Organisation theory
- Reading notes: `ORG_THEORY_NOTES_A.md`, `ORG_THEORY_NOTES_B.md` (ranked analyses at the end of each).
- *The Dynamics of Rules* (March, Schulz & Zhou 2000) was not read; its notes come from web sources and are unverified.
- Suggested next analysis (not yet requested): provision lifetimes, with revision and removal as competing risks and age as the clock.

### Possible journal submission
European Journal of Risk Regulation special issue "Regulating Complex Adaptive Systems": abstracts due 15 April 2027, full paper 1 September 2027.
https://www.cambridge.org/core/journals/european-journal-of-risk-regulation/announcements/call-for-papers/regulating-complex-adaptive-systems

Advice already given to the owner (nothing drafted yet):
1. Lead: how a rulebook adapts, patching versus periodic restructuring (e.g. the no-ball tree contracts at the 1947 Code, 44 to 32 nodes, then
   regrows to 58 by 2019). Stress-test with the rule-lifetime analysis.
2. Also lead: a measurement method (edition diff plus cause taxonomy) that applies to any versioned legal text.
3. Empirical backbone after human review: causes and codification lag.
4. Speculative: whether rules about rules grow faster than the game (not run).
- Weak point: the call favours AI, platforms and data, so cricket must be framed as a long-run natural experiment.
- Gaps: human review, sensitivity to the tree parent policy, more aspects, ideally a legal-scholar co-author.

## 4. Open items
- Human review of queued rows.
- How to count absorbed-Law removal events (19 in 1939-1947, 4 in 1968-1980).
- 1902-1932 instruction sections are not segmented.
- Label `1992_2000_E024` is wrong.
- Remaining wide-ball items in `verification/H4_wide_tree.md`.
- Whether to build more aspects; whether to run the lifetime analysis; abstract for the special issue.

## 5. Pages already published (private, visible under the owner's claude.ai account)
- Figure gallery: https://claude.ai/artifact/9teVRa8s5LqSREnQFvszP4
- Rule-tree viewer: https://claude.ai/artifact/8VSffXwMShNZLv2G2gDsmc (its JavaScript was never previewed or syntax-checked)

To update either from a new session, read the artifact first, then publish with its `url`.

## 6. Caveats to carry into anything written
Labels and trees are AI-drafted and not human-reviewed. Many practical effects are inferred. Branching statistics depend on how provisions were
split and parented. Edition lag makes timing coarse.

## Related but separate
The old laptop's session was opened in `jamesholehouse`'s Regulatory-Proteome-Scaling project, a different study. Nothing there is needed for
the cricket work.
