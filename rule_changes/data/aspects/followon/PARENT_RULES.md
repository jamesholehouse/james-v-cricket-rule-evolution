# Follow-on tree: parent rules

These rules decide each provision's parent so that the tree can be rebuilt the same way. They apply the general policy in
`rule_changes/ASPECT_TREES_SPEC.md`: a qualification of a provision is its child, and otherwise a provision sits under the
most specific concept.

## Concepts (children of the root FOLLOWON)
- **C01 Required margin by match length**: every figure for how far ahead (or behind) a side must be.
- **C02 Enforcement: compulsory or optional**: whether the follow-on is automatic or at the leading side's choice, and how
  that choice is exercised.
- **C03 Days lost at the start of the match**: rules that substitute the margin of a shorter match when the first day or
  days produce no play.

## Provisions
| Node | Parent | Rule |
|---|---|---|
| P01 single margin (1835-1892; 1900 pamphlet) | C01 | A run figure with no match length. |
| P02 three-day / 3+ / 3-4 day margin | C01 | Figure tied to the longest ordinary match length. |
| P03 two-day margin | C01 | Figure for two-day matches. |
| P04 one-day margin | C01 | Figure for one-day matches, wherever it is printed (One Day Matches Law 1 until 1939, then the main Law). |
| P05 five-day-plus margin | C01 | Figure for matches of five days or more. |
| P06 Australian 200-run margin | P02 | A local exception to the 3+ day figure (rule 1: exception is a child of the provision it modifies). |
| P07 compulsory follow-on | C02 | 'shall follow their innings'. |
| P08 leading side's option | C02 | 'shall have the option of requiring ...'. |
| P18 two-innings scope | P08 | 'In a two innings match ...' limits where the option and the follow-on exist at all. It qualifies the follow-on itself, not a margin. |
| P09 notification | P08 | Procedure for exercising the option (rule 1). |
| P10 decision irrevocable | P09 | Qualifies the notification. |
| P11 rolling-time pointer (2000-2010) | P09 | Printed inside the Notification clause and triggered by the notified enforcement. Child of P08 would also be defensible. |
| P12, P13, P14 Law 55 cases (1914-1939) | C03 | Case-by-case lost-day rules. |
| P15 general lost-day rule (1947-2019) | C03 | Margin by days remaining. |
| P16 first day of play counts as a whole day | P15 | Clarification of P15 (rule 1). |
| P17 play has taken place once the first over starts | P15 | Clarification of the term P15 relies on (rule 1). |

## Other conventions
- One printed sentence may yield two provisions when it carries two independent rules: the figure (C01) and the
  compulsion or option (C02).
- A provision quotes only its own words. The shared 2000-2019 lead-in ('The same option shall be available ... minimum
  (required) leads as follows') is not quoted, so wording edits to it do not change any node's status.
- Status `modified` is used only when the reading changes. Re-wordings without a change of reading are `unchanged`, or
  `moved` when the Law or clause number changes.
- The 2000 'at least' / 'minimum' rows for P02-P05 are marked `modified` as a clarification. Do not count them as
  substantive.
- Cross-references to other Laws (alternate innings, declarations, forfeiture, rolling, start of an over, result) are
  recorded in links.csv, not in the tree. A bare pointer with no rule text, such as 1923's '(See special alterations which
  apply to cricket in Australia only.)', is a link only.

## Editions to flag or exclude from pooled statistics
- **1857** (Toronto reprint): pages 10-11 are missing from the scan. The dataset's Law 46 (follow-on) was filled in from
  the 1835 text, so this tree copies 1835 and does not show the 1854 change (80 runs; one-day 60).
- **1900** (Wright & Co. pamphlet): an unreliable paraphrase. It prints a single 150-run figure and the compulsory wording,
  while the official May 1900 Law was optional at 150 (three-day) / 100 (two-day) / 75 (one-day). The tree models what the
  pamphlet prints (P01, P07); the real rule first shows in 1902.
- **1890** (pocket reprint): its follow-on text repeats 1884/1892. The 1884→1890 'moved' rows are a Pile-numbering artefact
  (54→53), not a real change.
- **1884** (Pile printing): the Law is numbered 54, but it is 53 in the official 1884 Code. Content is fine; location only.
