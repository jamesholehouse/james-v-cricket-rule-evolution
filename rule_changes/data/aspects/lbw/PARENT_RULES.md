# LBW aspect tree: parent and status rules

These are the rules used to build `tree_by_edition.csv` and `changes.csv` for the L.B.W. aspect. They apply the spec's parent policy
(ASPECT_TREES_SPEC.md) and were revised after the verification report `rule_changes/verification/H1_lbw_tree.md`.

## Parent rules

- **P0. Elements of the dismissal are not children of the core rule.** The L.B.W. Law is one sentence that lists conditions (body part,
  pitch, impact, would hit the wicket, umpire's opinion, intent). Each condition is a separate provision. It is a co-equal element of the
  dismissal, not a qualification of LBW.P01 ("striker out"). If every condition were placed under P01, the tree would collapse into one flat
  node. So each element goes under the concept for its subject (rule 2), or under the root when it has no concept (rule 5).
  - This is why **P23 "with a design to stop the ball" (1774-1786)** stays under the root and not under P01. It is the intent element, with no
    other provision on intent. (Rejected verifier suggestion.)
  - For the same reason, P13 (impact between wicket and wicket) and P16 (would have hit the wicket) sit under the root.
- **P1. An exception, alternative, proviso or clarification that relaxes or explains one element is a child of that element.**
  - P08 (pitched on the off side) is an alternative that relaxes P07's pitch requirement, so it is a child of P07. The same applies to P09
    (full toss). (Rejected verifier suggestion to make P08 a sibling: the off-side clause only exists as an exception to the pitch-in-line
    rule, and the 1939 text attaches it to that clause with "or".)
  - P15 (no stroke: impact outside the off stump allowed) relaxes P13, so it is a child of P13. P14 (impact above the bails) qualifies P13,
    so it is also a child of P13.
  - **P11 (bowling round the wicket) and P12 (break immaterial)** are notes clarifying the pitch-line condition, so both are children of P07.
    (Accepted. Before the revision, P11 sat under C02 and P12 under P11.)
  - P17 (projected path) clarifies P16, and P20 (simultaneous contact) clarifies P18; each is a child of the provision it clarifies.
- **P2. A provision is re-parented when its content changes subject.**
  - **P03 (hand)**, 1908-1968, is an exclusion from the person ("other than the hand", "except his hand"), so it is a child of P02.
  - From 1980, P03 is part of the bat-first condition ("not previously touched his bat or a hand holding the bat"; from 2000 Law 6.3/5.6,
    "regarded as the ball striking or touching the bat"). It is therefore a child of P18, with status `reparented` in 1980.
  - P26 (1947-1968 Law 36 Note 1: "A hand holding the bat is regarded as part of it for the purposes of Laws 36, 37 and 39") qualifies the
    "bat" of P18, so it is a child of P18. In 1980 its content merges into P03.
- **P3. A clarification of a definition is a child of that definition.**
  - P04 in 1962-1968 ("hand" means the hand holding the bat) clarifies P03, so it is a child of P03.
  - P04 in 2000-2019 is part of the Appendix D/A.12 definition of Person ("A hand ... not holding the bat is part of the batsman's person"), so
    it is a child of P05.
  - P04 is absent in 1980-1992 (its content is merged into P03), so the 2000 row has status `new` (re-appearance after absence), not
    `reparented`. (Accepted.)
- **P4. Definitions that other provisions rely on (P05 person, P10 off side) are children of their concept** (spec rule 4). The reliance is
  recorded in links.csv as `depends_on`.
- **P5. A concept must have two or more direct children in at least one edition.** Otherwise it only adds a branching-1 node.
  - On this rule, C03 (point of impact: only P13 directly) and C04 (would hit: only P16 directly) were removed.
  - The concepts kept are C01, C02, C05, C06 and C07. Each has two or more direct children at some time.

## Status rules

- **S1. `modified`** is used only when the rule's substance or reading changes in that edition's text. This includes edition artefacts that
  print a different rule (1830 booklet, 1835 = 1839 change); the notes say they are artefacts.
- **S2. Wording that matters but does not change the reading** keeps tree status `unchanged`. It gets a changes row with change_type `modify`,
  effect basis `none`, and notes starting "Wording-only". Examples:
  - the 1884 name "Leg before Wicket";
  - 1947 dropping "at the Bowler's wicket" from the opinion clause;
  - 1952 "dress as defined in Law 25, Note 4";
  - 1980 umpire's opinion confined to the no-stroke case;
  - 2000 redraft of the Law as a list of conditions;
  - 2000 explicit first-interception rule;
  - 2017 cross-reference to the new Appendix A.13 off-side definition.
- **S3. Pure grammar, tense, word order or cross-reference renumbering** keeps tree status `unchanged` and has no changes row. Events of
  this kind are deliberately not cited in changes.csv:
  - `1809_1816_E010`: 'shall have pitched' -> 'has pitched';
  - `1823_1828_E032`: 'stop' -> 'stops';
  - the 1902 'any part' -> 'part' (part of `1900_1902_E032`, which is cited for the 1902 notes);
  - `2008_2010_E079`: word order;
  - `2010_2017_E083` and `2010_2017_E084`: renumbering.
- **S4. `moved`** is used for the same provision printed in a different Law, Note or Appendix. This includes Law renumbering (24 -> 39 -> 36)
  and Note -> Law transfers that do not change the reading (P03 1939, P18 1947).
- **S5.** Printing variants that the project labelled NOT_A_CHANGE ("Legs" 1785, "shall pitch" 1820) are `unchanged`. The artefact is
  recorded in `printed_location`.
- **S6.** LBW.P24 (fair ball / not a No ball) is new in 1980 only as a condition printed in the L.B.W. Law itself. The rule that a striker
  cannot be out L.B.W. off a no-ball is part of the No-ball Law from the dataset's 1806 text onward ("shall not be put out, except by
  running out"). It belongs to the NOBALL aspect and is recorded here as links (1806-1992, and from 2008 via the wicket-keeper No ball).
