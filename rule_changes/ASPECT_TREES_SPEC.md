# Aspect trees: how one aspect of the game evolved (spec)

Goal: for one aspect of the game (L.B.W.; no-ball; follow-on) reconstruct, for every edition in which it exists, the **tree of its rules as
organised by content** (not as printed), follow it through time, say what each change meant **in practice**, and from the trees extract the
**branching-factor distribution** (children per internal node) per edition and pooled.

"Information content" (owner's definition): the history of additions of new rules as they relate to other rules, together with what the rules
actually mean in practice.

Output folder: `rule_changes/data/aspects/<aspect>/` with four CSV files. Validate with
`.venv/bin/python rule_changes/scripts/check_aspect.py rule_changes/data/aspects/<aspect>` (must report PROBLEMS: 0).

## Tools
- `scripts/aspect_grep.py "regex" --from Y --to Y [--gold] [--labels]`: every unit (sentence/clause/note) of every edition matching a pattern, with its
  section, Law number and unit index; `--gold` also searches Rait Kerr's chronology, `--labels` our change-event labels. Edition texts are also in
  `data/datasets/rule_texts/processed/<year>_processed.txt` (use these for sections that the units do not capture, e.g. 1902-1932 instruction sections).
- `scripts/show_events.py <PAIR>`: old/new text of every change event of a pair; `data/categories/event_labels_all.csv`: our labels (what_changed,
  rationale, summary, evidence). `data/evidence/sources.csv`: registered sources (ids like S16 = Rait Kerr 1950; text in `data/evidence/text/`; Rait Kerr:
  `the_laws_of_cricket_rait_kerr_1950/the_laws_of_cricket_rait_kerr_1950.txt`, chapters 2-5 explain causes; gold chronology `data/gold/raitkerr_chronology.csv`).
- Read `DATA_INTEGRITY_FINDINGS.md`: several dataset editions are wrong or unreliable printings, the processed texts contain OCR errors and AI clean-up
  inventions (numbers!). Do not trust a number without checking `data/datasets/rule_texts/raw/<year>_raw.txt` or an independent source. If a provision
  rests on an unreliable edition, say so in `printed_location`/notes and treat it as present in that edition only as printed.

## Files
### nodes.csv  (one row per node that ever exists)
`node_id, label, kind, first_edition, last_edition, description`
- `kind`: `root` (exactly one: the aspect itself, id = ASPECT code, e.g. `LBW`), `concept` (a sub-topic that groups provisions, e.g. `LBW.C03`), `provision`
  (an actual rule statement, e.g. `LBW.P12`).
- `label`: short human name (3-8 words). `description`: one plain sentence saying what the node means. `last_edition` blank if still present in 2019.

### tree_by_edition.csv  (the evolving tree: one row per node PRESENT in each edition)
`edition, node_id, parent_id, printed_location, quote, status`
- A node is present in an edition iff that edition's text contains it (provisions) or it has at least one present provision below it (concepts, root).
  The root is present in every edition where the aspect has any provision; `parent_id` blank for the root.
- `parent_id`: the parent **by content** in THAT edition (it may change between editions: that is a re-parenting). Parent policy (apply consistently):
  1. An exception, proviso, qualification, clarification, penalty or consequence of another provision is a **child of that provision**.
  2. Any other provision is a child of the most specific **concept** node whose subject it addresses.
  3. Concept nodes are sub-topics that carry >= 2 provisions at some time or are a natural grouping a cricketer would recognise; keep the concept scaffold
     stable across editions so trees are comparable (a concept node simply is absent in editions where nothing falls under it). Concepts may nest.
  4. A definition that other provisions rely on is a child of the concept it defines; record the reliance in links.csv, not in the tree.
  5. Do not pad: no concept node with one provision unless it will gain more or already had more; a provision directly under the root is allowed.
  Print location does NOT decide the parent (the tree is by content), but is recorded in `printed_location`.
- `printed_location`: where this provision is printed in that edition: e.g. `Law 24 (L.B.W.)`, `Notes to Law 24`, `Instructions to Umpires`, `Law 10 note`, `One-day Matches Law 1`.
- `quote`: for provisions, an EXACT quotation (<= 250 characters) copied from that edition's processed text; to skip text use `...`. The checker verifies each fragment
  exists in the edition text (case, punctuation and spacing ignored). Copy OCR errors as they are; do not correct them. Blank for concept/root rows.
- `status` vs the previous edition in which the node was present: `new` (first appearance, or re-appearance after absence), `unchanged` (same rule, wording differences
  only in capitalisation/punctuation/spelling), `modified` (the rule's substance or reading changed), `moved` (same provision printed in a different Law/section), `reparented`
  (content parent changed). If both modified and moved, use `modified` and describe the move in changes.csv.

### changes.csv  (what changed and what it meant)
`change_id, edition_from, edition_to, node_id, change_type, what_changed, practical_effect, effect_basis, confidence, evidence, event_ids, notes`
- One row per node per edition step at which it was `new`, `modified`, `moved`, `reparented`, or removed (`remove`: the node was present in edition_from and is
  absent in edition_to). `change_type`: add|remove|modify|move|reparent|merge|split. `edition_from` is the previous edition in the dataset (or the previous edition
  in which the node was present), `edition_to` the edition where the change shows. Mind **edition lag**: Rait Kerr may date a change earlier than the first dataset
  edition showing it; say so in notes.
- `what_changed`: concrete, quoting key old/new words. `practical_effect`: 1-3 sentences on what it meant **in play** (who gains or loses, what is now out / not out,
  no-ball / not, runs, tactics, umpire's task). `effect_basis`: `stated` (a source says this about THIS change), `inferred` (your reasoning from the text; say so),
  `conjecture`, or `none` (the effect is not documented and not inferable). **No claim without evidence**: any practical effect other than `none` needs `evidence`
  (source ids from sources.csv, with page/section, e.g. `S16 ch.4 p.62`); if you add a new source (WebSearch/WebFetch allowed for good primary or secondary sources,
  Wikipedia last), append it to `rule_changes/data/evidence/new_sources_asp<ASPECT>.csv` (same header as sources.csv, ids `S5<n>-NN`, e.g. S51-01) and cite it.
- `event_ids`: our change-event ids from `event_labels_all.csv` that cover this change (semicolon separated), if any.

### links.csv (optional but wanted: the relations to other rules)
`edition, node_id, relation, target, quote`
- `relation`: `cross_reference` (the text points to another rule), `depends_on` (needs a definition or rule elsewhere), `interacts` (changes how another rule works),
  `exception_to`. `target`: free text (`Law 16 (Wide ball)`, `no-ball: LBW.P03`, `Law 21 (Run out)`). `quote`: exact text if there is one.

## Scope rules for each aspect
- **LBW (`LBW`)**: leg-before-wicket dismissal: when the striker is out for the ball being stopped by the person, pitching, point of impact, line, 'offering a stroke',
  hand exclusion, bowling round the wicket, umpire's judgement, notes and instructions about it. Not the 'obstructing' or 'hit wicket' rules.
- **No-ball (`NOBALL`)**: everything about the no-ball call: what makes a delivery a no-ball (thrown/jerked, underhand/over-arm limits, bowler's foot/crease position,
  fielding restrictions, dangerous/unfair deliveries, etc.), the call and signal, and the consequences (penalty run, scoring, which dismissals remain, free hit if any,
  batsman's options). The **wide ball** is a separate aspect: record it only as a link.
- **Follow-on (`FOLLOWON`)**: the rule on making the side batting second follow its innings: the required lead by match length, optional vs compulsory, one-day match
  provisions, special cases (no play on the first day; weather), notes. **Declaration and forfeiture** are separate aspects: record only links.
- **Wide ball (`WIDE`)**: the wide-ball rule: what makes a delivery a wide (out of reach of the batsman / above head / down leg, 'standing in the normal guard position',
  wide-line markings, umpire's judgement, differences by match type), the call and signal, the penalty (runs, how scored, whether they count to the bowler), what
  the batsman and fielders may do (stumping, run out, hit wicket, runs off a wide, ball not counting in the over), notes, instructions and one-day provisions.
  The **no-ball** is a separate (done) aspect: record only links, e.g. delivery both wide and no-ball.
- **Declaration and forfeiture (`DECLARE`)**: the closure of an innings by the batting side's captain before ten wickets fall or time is up: the right to declare,
  when it may be done (any time / restricted by match length or day), who decides, how communicated, effect on the over/ball in progress, **forfeiture of an
  innings** (a whole innings given up), the 'closure' wording, and one-day/limited-overs provisions about declaring. **Follow-on** is a separate (done) aspect: record
  only links.

## Quality expectations
Cover **every** edition in the dataset (44 editions, 1752-2019; editions.csv) where the aspect exists, including provisions printed in Notes, Instructions to Umpires
or One-day/Single-wicket sections. Search broadly (aspect_grep with several patterns, scan the Laws of the relevant Law number in every edition) and check that
every non-NOT_A_CHANGE change event about the aspect (aspect_grep --labels) is represented in changes.csv. Accuracy over speed: every quote verbatim, every dating
checked against Rait Kerr/ACS where possible.
