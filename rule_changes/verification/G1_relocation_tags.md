# G1: verification of the RELOCATION tags (relocations_a..e.json)

Independent, read-only review. Every one of the 139 tags was checked against the event's change records
(`data/changes`, `data/events`), the node files (`data/nodes/<year>.jsonl`) and the processed edition texts
(`data/datasets/rule_texts/processed/`), plus Rait Kerr ch. 6 for 1884. No project file other than this report was touched.

## 0. Systemic finding (read first): 54 of the 88 secondary tags never reach `secondary_category`

`scripts/08_build_labels.py::apply_relocation` writes `secondary_category = RELOCATION` only when the slot is empty. When the label
already has a secondary category (usually `UNCATEGORISED/no_cause_stated` or `STRUCTURAL/...`), the relocation goes into `notes` only
("Also a relocation (...)"). Result in `data/categories/event_labels_all.csv`:

| | tags | visible as RELOCATION in the CSV |
|---|---|---|
| primary | 51 | 51 (`category`) |
| secondary | 88 | **34** (`secondary_category`); 54 only in `notes` |

Affected (54): 1755_1774 E002 E003 E012; 1857_1884 E001 E019 E023 E033 E038 E056 E057 E068; 1923_1932 E002; 1932_1939 E001 E008 E013
E026 E038 E040 E041 E043 E044 E047 E056; 1939_1947 E004 E009 E019 E023 E024 E026 E028 E032 E034 E040 E048 E051 E054 E062 E064 E068 E070;
1968_1980 E009 E013 E017 E028 E029 E032 E036 E041 E055 E056; 1992_2000 E049; 2010_2017 E003 E052 E053.
Any count of relocations by `secondary_category` (and `substantive_change`, which tests `secondary_category`) therefore undercounts.
Fix: a dedicated `relocation_role`/`relocation_subtype` column, or let RELOCATION displace an `UNCATEGORISED/no_cause_stated` secondary.

All 139 tags match their event `sig`; none was skipped by the builder.

## 1. Verdict table

| tags checked | correct | minor problem | wrong |
|---|---|---|---|
| 139 (51 primary, 88 secondary) | 120 | 13 | 6 |

By pair: 1755_1774 6 (1 minor); 1786_1788 2; 1788_1803 1; 1803_1806 3; 1820_1823 1; 1857_1884 32 (1 minor, 1 wrong); 1923_1932 2;
1932_1939 18; 1939_1947 40 (5 minor, 5 wrong); 1968_1980 23 (5 minor); 1992_2000 3; 2010_2017 7; 2017_2019 1.

Common to the wrong tags: they call a Law that only **changed its number/position** (1884, 1947 whole-Code renumbering) a
relocation. The task definition puts plain renumbering in RENUMBERING, out of scope here. A Law whose own Notes are re-lettered, or whose Note is
promoted into its own body, has not moved between Laws ("Law Notes count as ordinary parts of the Laws").

## 2. Problem tags

### Wrong (6)

| event | what is wrong | evidence | fix |
|---|---|---|---|
| 1857_1884_E056 (sec, pure_relocation) | Wicket-keeper Law only renumbered 35 -> 42 (all 1884 Laws were renumbered). Nothing moves in or out of it; the why says so itself ("is renumbered from old Law 35 to new Law 42"). | OLD L35 "The wicket-keeper shall not take the ball for the purpose of stumping until it has passed the wicket; ..." / NEW L42 "If he shall take the ball for the purpose of stumping before it has passed the wicket, ..." | remove (RENUMBERING row) |
| 1939_1947_E017 (PRIMARY, pure_relocation) | Old Law 55 is renumbered to 16 and **rewritten** as a general rule. No material moves between Laws. The new text also widens the rule (any weather-delayed start, not just a lost first day). Calling it a pure relocation hides a rewording that may change the rule. | OLD L55 "Where there is no play on the first day of a three day match Laws 53 and 54 shall apply as if the match were a two day match ..." / NEW L16 "When the start of play is delayed by weather Laws 14 and 15 shall apply in accordance with the number of days' play remaining" | remove; restore the previous label (STRUCTURAL) or SEMANTIC_WORDING/clarifying_rewrite with a scope note |
| 1939_1947_E040 (sec, pure_relocation) | Bye/Leg-bye Law renumbered 17 -> 30. Its only Note stays in the same Law. | OLD L17 note "If the striker kicks the ball wilfully, no runs shall be scored." / NEW L30 note "If the striker wilfully deflects the ball with any part of his person, no runs are scored ..." | remove |
| 1939_1947_E048 (sec, pure_relocation) | Bowled Law renumbered 21 -> 34. A Note is dropped, nothing is moved. The why's "the dismissal Laws are regrouped" is order/renumbering only. | OLD L21 "If the wicket be bowled down, even if the ball first touch the Striker's bat or person;—'Bowled.'" / NEW L34 "The Striker is out 'Bowled'—If the wicket be bowled down ..." | remove |
| 1939_1947_E051 (sec, pure_relocation) | The why's only basis is "moves from old Law 27 to new Law 37" (renumbering). The one internal shift turns the 1939 L27 Note (c) into a body clause, and that turns an entitlement into a prohibition (a rule change, not a move). | OLD L27 note "If the ball has been lawfully struck twice and an overthrow is made, the striker is entitled to the runs which follow." / NEW L37 "No runs except those which result from an overthrow shall be scored from a ball lawfully struck twice." | remove |
| 1939_1947_E053 (PRIMARY, pure_relocation) | Hit wicket renumbered 25 -> 38. Its own Notes (a)-(d) are re-listed as (i)-(iii) inside the same Law, and 'or dress' is dropped because of a **new** general definition in Law 31 Note 5 ("the term 'person' includes a player's dress and equipment"). Nothing moved between Laws. | OLD L25 "... with his bat or any part of his person or dress;—'Hit Wicket.'" / NEW L38 "... with his bat or any part of his person." | remove; restore previous STRUCTURAL/reorganisation |

### Minor (13)

| event | problem | fix |
|---|---|---|
| 1755_1774_E003 (sec, merge) | "Combines [the jointly/separately sub-lists] into one Umpires Law" overstates it: most of the 1755 'separately' items ('Each Umpire is the sole Judge of all Nips and Catches', 'call over') are dropped, not combined. The real relocation here is the no-ball call arriving from the Bowlers' Laws, already tagged as E012. | subtype pure_relocation (no-ball arrival), or reword why; keep secondary |
| 1857_1884_E031 (sec, split) | "split out of old Law 17 (and from the wicket-keeper Law)": nothing of old Law 35 goes into new Law 23; the stumping-before-the-wicket rule stays with the wicket-keeper (new Law 42). | drop "and from the wicket-keeper Law" |
| 1939_1947_E010 (PRIMARY, split) | The split is real (old Law 9 + Note (d) -> new Law 12), but it carries small scope changes. 'nor the batsmen nor bowler from using sawdust' -> 'Players may secure their footholds'. The Note's 'filled up with sawdust' is dropped. 'provided Law 46 be not thereby contravened' is added. | demote to secondary under a SEMANTIC_WORDING/qualifier_scope (or UNCATEGORISED) primary, or say why these are judged trivial |
| 1939_1947_E016 (sec) | The why leads with the renumbering 54 -> 15. The genuine relocation is the Notes going to Law 10 Note 3 (verified: "The time allowed for rolling shall be taken out ... if a captain declare an innings closed") and Law 22. | reword why around the Note moves |
| 1939_1947_E025 (PRIMARY) | Same: 34 -> 21 is renumbering. The real moves are the 'Dead' clause to Law 25 and the lost-ball Note to Law 5 (verified: "Any ball substituted for one lost ... should have had similar wear"). Primary is acceptable; only the why needs correcting. | reword why |
| 1939_1947_E054 (sec) | 24 -> 39 is renumbering. The other basis is a Note of the **same** Law promoted into its body ('first touched his bat or hand'). Under "Notes count as ordinary parts of the Laws" that is within-Law, and it is not applied elsewhere: 1968_1980 folds Notes into Law text in almost every Law (e.g. E010 Forfeiture) and none of those is tagged. | decide the policy for within-Law Note -> body promotion; under the stated definition, remove |
| 1939_1947_E061 (sec) | The why leads with 42 -> 43. The real move is noise/motion to Law 46 Note 4 (verified 1947 l.465). | reword why |
| 1939_1947_E062 (sec) | The why leads with 41 -> 44. The real move is the 'Dead' clause to Law 25. | reword why |
| 1968_1980_E032 (sec) | "The Appeals Law moves from the end of the Code (Law 47) to Law 27" is renumbering. The genuine relocation is the signal code and scorer Notes leaving it (destinations E038, E052). | reword why |
| 1968_1980_E012, E031, E044, E057 (PRIMARY) | Stale factual claim in why: "The receiving Law ... record is event E009/E028/E017/E036, which is not on the candidate list". All four receiving events **are** tagged (relocations_e.json). | delete that sentence |

### Correct but borderline (no change requested)
- 1857_1884_E038: Handled the ball moves from the 'striker is out' run to the new 'Either batsman is out' group. That is a regrouping between sections, so it is accepted, though it sits close to renumbering.
- 1803_1806_E002: the 'choice-of-innings provision' is **replaced** (a toss replaces the visitors' choice) rather than moved. As secondary on the dissolution of the 'From Home' Law it is defensible.
- 1857_1884_E001: the 1857 dataset (Toronto reprint, Laws 44-47 imputed from 1835) has no one-day Laws, so the move cannot be seen in the data. It rests on Rait Kerr's 1884 entry ("Three Laws dealing with one-day cricket were removed from the general code and shown separately"), which I confirmed in the text.
- 1803_1806_E005 was earlier labelled NOT_A_CHANGE/segmentation_artefact. The texts support a real move: in 1803 the ground-alteration rule follows 'THE PARTY WHICH GOES FROM HOME'. In '1806' that heading is gone and the rule sits under 'THE WICKETS', which also takes the 30-yard clause. The '1806' text is Bailey's c.1809-11 printing (a dating issue only).

Checks that passed and are worth recording: 1932_1939 E013 and E014 are **different** sentences (1932 L21 note "The striker would be out under this Law if any part of either bail is 'struck off'" vs the "justified in ruling that part of a bail had been 'struck off'" note), so they are not duplicates. All 1932_1939 tags that move material from the 1932 instruction sections (Umpires, The Batsman, The Bowlers, The Boundary, Signalling) were confirmed against the 1932 text. They are real moves, not artefacts: the sections exist in the book but are not segmented. 2010_2017_E068 is a real move (27.9 -> 2.12), and the why correctly flags the Law 2/3 digitisation boundary. 2017_2019_E058 is confirmed: 2017 '41.19 Unfair actions' -> 2019 '41.2 Unfair actions'.

## 3. Missed relocations (sample of untagged candidates)

I listed every untagged event in 1857_1884, 1939_1947, 1968_1980 and 2010_2017 that is a new Law, a removed Law, a move record,
moved_text/found_elsewhere > 0, or has a changed Law number: 193 events. I read 40 of them against the texts:

- 1857_1884: E002-E009 (Single Wicket: the 1857 segmentation glues the section into Law 47, so artefact; correctly untagged), E011, E014 (destination of the Wide split, source tagged E013), E025, E027 (source of the old Law 15 split, destination tagged E028), E040, E041, E044, E047, E059 (toss source, destination tagged E010), E062, E063 (source, E057 tagged), E064 (mis-pairing), E075. No missed transfer. Note: **E062** (old Law 47 removed) is labelled NOT_A_CHANGE/segmentation_artefact although its first sentence really moves into new Law 18 (tagged on E023). The label understates it, but the transfer is counted.
- 1939_1947: E001, E002, E005, E008, E013, E015, E039, E041, E043, E046, E047, E052, E057, E063, E069, E079, E080, E083, E088 (removal records of absorbed Laws/sections), E012, E033, E072, E073, E074, E076, E078 (cross-reference, list-label and re-segmentation artefacts inside the Notes for Scorers), E081, E089 (Notes kept in the same Law).
- 1968_1980: E007, E027, E034, E058 (removal records), E010, E015, E022-E026, E035.
- 2010_2017: E066, E067, E069, E070, E090 (Law 2/3 boundary artefact and scorers' Law renumbered 4 -> 3), E103, E105 (Law 5 side of the Appendix B move, covered by E003), E110, E111 (the 'Insufficient time to complete rolling' provision is **deleted**, not moved: absent from the 2017 text), E089, E047, E050, E057.

Verdict: **no transfer that was missed on both sides.** Every real move found is tagged on its source or its destination event. Two
policy gaps follow from this:

1. **Inconsistent source-side tagging.** When a Law is absorbed elsewhere, its law_removed event is tagged PRIMARY merge in 1857_1884
   (E022 E026 E029 E035 E039 E045 E053 E073), 1968_1980 (E012 E031 E044 E057), 1992_2000 (E010) and 2010_2017 (E078). The equivalent
   removal events are **not** tagged in 1939_1947 (19 events: E001 E002 E005 E008 E013 E015 E039 E041 E043 E046 E047 E052 E057 E063
   E069 E079 E080 E083 E088, all labelled STRUCTURAL/consolidation_merge with text such as "removed; the sentence is moved verbatim
   into new Law 41"), nor in 1968_1980 (E007 E027 E034 E058). So per-pair RELOCATION counts measure tagging policy, not the book.
   Either tag these source events too (primary merge, since they are labelled STRUCTURAL with no rule change), or untag the source
   events elsewhere and count transfers on the destination side only. (E084 is the source side of 1939_1947_E017. Under my verdict
   on E017 it is renumbering plus rewrite, so it should not be tagged.)
2. **Within-Law Note -> body promotion** (see E054). If it counts, 1968_1980 has many missed cases (e.g. E010: the 1968 Law 15 Note
   "A captain may forfeit his second innings" becomes the 1980 Law 14.2 body clause 'Forfeiture of Second Innings').

## 4. Duplicates (same transfer tagged in several events)

Defensible (source record + destination record(s), or several destination Laws of one split):
1755_1774 E002/E008/E009/E011 (one opening paragraph split into four headed Laws) and E003+E012 (no-ball call from Bowlers to Umpires);
1786_1788 E009+E010; 1803_1806 E005+E002+E007 (one dissolution, three pieces); 1857_1884 E022+E029+E033 (Hit wicket),
E026+E045+E036 (Hit the ball twice), E039+E073 (two sources into Law 6), E058+E068+E016 (old Law 44), E015+E019+E021 (old Law 13),
E020+E024+E031+E037 (old Law 17); 1939_1947 E004+E011, E009+E010, E019+E020, E028+E029+E030, E035+E037, E070+E071, E086+E087,
E022+E055 (scorers sentence); 1968_1980 E012+E009, E031+E028, E044+E017, E057+E036, E011+E013+E041+E042 (old Law 17 split),
E032+E038/E052, E037/E039/E055/E056 (old Law 46 dissolved); 2010_2017 E052+E053.

Questionable (the same transfer counted twice as **primary**):
- 1857_1884 **E035 + E043**: old Law 27 into new Law 32 is primary on both the removal event and the destination event. One should be secondary.
- 1857_1884 **E012 + E053**: the old Law 40 foot-fault No-ball moving into new Law 11 is primary on E053 and also part of E012's primary basis. Acceptable only because E012 also carries the over/change-of-ends split. Say so, or make E053 secondary.
- 1968_1980 **E055 + E056**: both describe old Law 46 Notes -> new Law 42 (one is the new_law record, one the move record). Both are secondary, so no double primary, but the transfer is counted twice.

If relocations are to be counted as *transfers*, the counting unit should be (source Law, destination Law), not the event.

## 5. Other observations
- Several primary tags replaced labels that were already non-causal (STRUCTURAL/consolidation_merge, reorganisation). That is fine. But for
  1939_1947_E017 and E053 (above) the overwrite removes a description of a rewording that may change the rule.
- Several secondary tags sit under a STRUCTURAL/consolidation_merge primary (e.g. 1857_1884 E016, E023, E033, E036; 1939_1947 E019,
  E028, E032, E058). The tag guide says the *rule-change* category stays primary. In these events the rule change (e.g. 1884 Law 13
  now also excludes No-balls from the over) is described only in the why/notes, while the primary is itself a restructure label.
  Consider making the primary the rule-change category (UNCATEGORISED/no_cause_stated if no cause is known), as the
  LABELLING_GUIDE requires ("A restructure/merge label must not hide a policy change").
- 1968_1980_E004's only change record pairs an unrelated 1968 Law 10 Note (rolling after rain) with the new footholds clause. The tag is
  right (old Law 12 -> Law 10), but the event's OLD text does not show the moved material. The removal event E007 does.
- Unreliable printings: none of the 139 tags depends on an artefact listed in DATA_INTEGRITY_FINDINGS. The 1774/1786/'1806'/1857
  issues touch E009-E012 (1755_1774), E009-E010 (1786_1788), E002-E007 (1803_1806) and E001/E058 (1857_1884). In each case the move is
  also present in the genuine code (or is stated by Rait Kerr), so these are dating caveats only. No tag rests on the 2017/2019 Law 2/3 boundary
  artefact (E068 handles it explicitly).
