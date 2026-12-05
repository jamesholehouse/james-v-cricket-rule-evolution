# H5: independent verification of the declaration and forfeiture aspect tree (DECLARE)

Dataset: `rule_changes/data/aspects/declare/`. Before review: nodes.csv 36 nodes (root, 6 concepts, 29 provisions), tree_by_edition.csv
379 rows over 27 editions (1890-2019), changes.csv 92 rows, links.csv 74 rows, 2 new sources (S54-01, S54-02).
`check_aspect.py` gave PROBLEMS: 0 before review and still does after the fixes (now 90 changes).

**Verdict: sound.** The builder's tree is accurate and complete. Quotes are verbatim, the parents follow the spec, and dating and
edition lag are handled well. I found no high-severity problem. I applied one fix (a mislabelled 1920 'move') and list the rest as
low-severity recommendations.

## Method
1. **Blind step, done before opening the aspect folder.** `aspect_grep.py` with patterns `declar|forfeit|closure|innings clos|close.{0,20}innings`
   over 1752-2019, plus `--gold` and `--labels`. A direct `grep` of every processed text for `declar|forfeit|closure|at an end`, which catches
   the unsegmented 1902-1923 'Instructions to Umpires' sections. I then read the full Law and Note text in 1890, 1896, 1900, 1902, 1906, 1910,
   1914, 1918, 1920, 1923, 1932, 1939, 1947, 1962, 1968, 1980, 2000, 2010 and 2017 (rolling and interval Laws included), and Rait Kerr
   serials 110, 115, 118, 119, 121, 124, 126 and ch.4 p.55.
2. **Comparison** with nodes, tree, changes, links, PARENT_RULES and the new sources.
3. **Raw-text check of every quote.** A script normalised and matched all 256 quote fragments (242 provision rows) against `raw/<year>_raw.txt`
   (1939 = 1939a + 1939b). 231 matched exactly. I inspected the other 25 by hand.
4. **Sources opened**: S16 (Rait Kerr text and gold chronology), S08/S09/S10/S11 (ACS texts), S01, S02, S04, S54-01, S54-02. S36-08 and
   S36-09 were read via WebFetch (2026-12-05).

## Blind tree (written before opening the builder's files)
- **(a) Presence.** None before 1890: no edition from 1752 to 1884 mentions declaring or forfeiting. Declaration exists from 1890 (1 May 1889
  Law). Forfeiture exists from 1968.
- **(b) Provisions and parents.** Timing clauses by match length (last day, then three-day, two-day and one-day) sit under a timing concept.
  The 1906 two-day first-day cut-off (1 h 40 min) is a child of the two-day clause. From 1962 the single 'any time' rule replaces them, and
  from 2000 'when the ball is dead' is its child. Holder of the right; 2000 notification; 2017 'cannot be changed' (child of notification).
  Lost-day rules: Law 55 1914-1939, Law 16 1947-1952. 1902-1939 Notes: a first-innings declaration keeps the second innings; a declared
  innings counts as completed; a win is stated in runs (a child of the completed rule). From 2000 the completed-innings item, and in 2019 the
  Law 15.1 sentence. Forfeiture: right; 1968-1992 notice in time for rolling and the 10-minute interval (children); 2000 either innings and
  'forfeited = completed'; 2010 'before the innings starts'. Rolling and interval consequences: 1902-1923 Instructions (a) lunch and
  (b) morning, 'ten minutes'; 1932-1939 Notes 'seven minutes'; 1947-1968 Law 10 Note; 1980-1992 Law 10.1 '15 minutes'; 2000-2010 Law 10.1(e);
  2000-2019 interval clauses for declaring in an interruption or interval; 2017 sub-10-minute provisos.
- **(c) Changes.** 1889 (shows 1890), 1900 (shows 1902), 1902 Notes and instructions, 1906, 1910, 1914, 1919/1920, 1923, 1927 and 1931
  (show 1932), 1947, 1957 (shows 1962), 1968, 1980, 2000, 2010, 2017, 2019.
- **Result.** This matches the builder's node set one for one. My only structural preference: I would nest the lost-day concept (C03) under
  the timing concept (C01) rather than under the root.

## Verdict table
| Check | Items | Correct | Problems |
|---|---|---|---|
| 1a. check_aspect.py | all | PROBLEMS: 0 | 0 |
| 1b. Quotes vs RAW OCR (numbers, OCR, AI invention) | 256 fragments / 242 rows | 256 | 0. The 25 non-exact fragments are OCR noise that the processed text corrected (e.g. 'docs', 'al an end', 'regarclcd', 'there in no play', 'tiftccn', '(/>)', 2017/2019 'ump-re', 'innin?'). Every number is confirmed in raw: 1 h 40 min (1906-1952), fifteen/ten minutes (1902-1923), seven minutes (1932-1968), 15 and 7 minutes (1980/1992), 10 minutes (1968, 2000-2019) |
| 2. Completeness, all editions, Notes, Instructions, one-day | every passage found blind | all in tree or links | 1 small link gap (issue 6) |
| 3. Parent agreement with blind tree | 242 provision rows | 242 (100%) | 0 provision disagreements; 1 concept-placement preference (C03, issue 7) |
| 4. Status values | 379 rows | 375 | 4 rows: 1920 P23/P24 'moved' (FIXED); 2010 P20 and 2019 P16 'moved' (issue 3) |
| 5a. changes.csv dating / lag | 92 rows | 92 | 0 |
| 5b. Effects vs cited sources | all 92 rows read; sources opened | 89 | 3 basis wording issues (issue 4) |
| 5c. Event coverage (`--labels`) | 34 declaration/forfeiture events | 33 used + 1 correctly excluded (1968_1980_E012) | 0 |
| 6. Unreliable editions | 1890, 1900, 1902-1923 instructions, 1968 | flagged | 0 |

## Issues (location / what is wrong / evidence / fix / severity)

1. **FIXED. 1920 DECLARE.P23/P24 status 'moved' (DC-024, DC-025) and the 1920/1923 printed_location 'unheaded'.**
   - What is wrong: the builder says the 1920 instructions lost their 'Declaring' heading in a re-arranged umpires' section.
   - Evidence: in raw 1920 the whole section uses margin side-headings ('The Bat.', 'Duties.', 'Luncheon.', 'New Ball.', 'Trial Balls.'). The
     declaring paragraph carries a garbled side-heading ('f s°CL.rln?i' / "' 00 aw '"). Raw 1923 (l.880-896) prints it legibly as
     'Declaring. / See Law 54.', inside the section the book heads 'INSTRUCTIONS TO UMPIRES' (raw 1923 l.46). The text is unchanged, so this
     is a layout change in the same section, not a move to a different Law or section. The spec's 'moved' does not apply.
   - Fix applied: 1920 P23/P24 status set to `unchanged`. printed_location for 1920 and 1923 set to 'Instructions to Umpires (margin
     side-heading 'Declaring. See Law 54.' in the raw OCR; lost in the processed text)'. DC-024 and DC-025 deleted. PARENT_RULES.md
     judgement 6 updated. The Law 54 Note's '(See also under Umpires ...)' wording change stays recorded in links.csv and event 1918_1920_E027.
   - Severity: low-medium (two spurious change rows).

2. **1920 DECLARE.P12 quote** "Law 54 and Law 'one day matches'".
   - What is wrong: raw 1920 l.553 reads 'Law 54 and Law 1 ' one day matches ''. The AI clean-up dropped the '1'.
   - Effect: none for declarations. Event 1920_1923_E034 already notes it. The quote must copy the processed text, so leave it.
   - Fix: optionally add a printed_location note. Severity: info.

3. **Status of P16 (2019) and P20 (2010) 'moved' (DC-092, DC-085).**
   - What is wrong: in both cases the provision stays where it was (Law 13.3.3 in 2019; Law 14.2 in 2010). Only a second statement of it was
     added (2019 Law 15.1) or dropped (2010 Law 21.1). The spec defines 'moved' as 'printed in a different Law/section'. The two rows are
     consistent with each other, and PARENT_RULES documents them.
   - Fix (recommendation): `unchanged`, with the extra location in printed_location and the restatement recorded in links.csv. Also drop
     DC-085, and keep DC-092 as a note or as an 'add' of a restatement. Judgement call, not applied.
   - Severity: low.

4. **effect_basis wording.**
   - DC-004 ('stated'): only the burlesque and the fewer-draws aim (S16 ch.4 p.55) and the 1890 Wright example (tertiary S54-02) are stated.
     'Typically to leave itself time to bowl the other side out' is inference.
   - DC-008 and DC-019 ('stated', high): the mechanics ('about a day and a half', 'overnight declaration ... second morning's play') are
     inferred from the text. Only the general aim (fewer draws, S16 p.55, which covers the 1884-1947 declaration changes as a group) is stated.
   - DC-043: 'costs the declaring side playing time' should read 'is taken out of the match's normal playing time' (the text does not
     single out the declaring side).
   - Fix: say 'inferred mechanics; stated aim' in the notes, or lower confidence to medium. Severity: low.

5. **DC-018 source check.** S36-08/S36-09 are marked 'quotes not checked'. I re-fetched both pages. S36-08 (p.41) has verbatim 'with a view
   to preventing the batting side from securing an unfair advantage ... in a failing light' and the clock times '4.50 p.m. ... 6.30 p.m.' /
   '5.20 p.m. ... 7 p.m.'. S36-09 (p.108) has 'proposed by Mr. F. B. May' and 'one hour and forty minutes before the hour of drawing
   stumps'; 'After some discussion the resolution was carried.' DC-017 and DC-018 are confirmed. Fix: optional; update the
   reliability_note of S36-08 and S36-09 (shared file, not touched). Severity: info.

6. **links.csv small gaps.**
   - 1920 and 1923 lack the P23 'See Law 54.' cross_reference that 1902-1918 have. The pointer is in raw 1923 but lost from processed
     1920/1923, so a quote cannot be copied; it could be added with a blank quote.
   - The 1947/1952 P17 'interacts' rows refer to a node that is absent in those editions (removed 1947). Better: attach them to C04 or drop
     them, keeping the reasoning in DC-039/DC-040.
   - Severity: low.

7. **C03 (lost days) placed under the root.** Law 55 and Law 16 decide which timing clause of C01 applies, so C03 could be a sub-concept of
   C01 (concepts may nest). Either reading is defensible, and the provision parents (C03) are the same. Branching changes only at the root
   versus C01 for 1914-1952. No fix required. Severity: info.

8. **Overlapping quotes.** 2000-2019 P06 quotes 'when the ball is dead', which is P07's content, and 1890-1939 P08 shares the timing
   sentence. This is documented in PARENT_RULES judgement 1. Fine, but P06's quote could start at 'at any time during'. Severity: info.

## Verified correct (worth keeping)
- **Dates.**
  - Serial 110 (1 May 1889). S54-01 confirms the proposal ('On the third day of a match, and in a one-day match at any time, the in-side may
    declare their innings at an end') and the substitution of 'last' for 'third'.
  - Serial 115 (1900, shows 1902: the Wright pamphlet prints the 1889 Law as '1.-').
  - Serials 118 (1906) and 119 (1910).
  - Serial 121 (1914; the two-day clause of 1919 shows 1920 for the follow-on only; raw 1920 two-day clause = 'Law 1' alone, so P13 starting
    1923 is right).
  - Serial 124 (1927, shows 1932) and serial 126 (1931 seven minutes, shows 1932).
  - S08 'Law amended May 1st 1957' (Law 15 and Law 16) and the 1955/56 two-day Note, which falls between editions.
  - 1968 forfeiture Note, printed in the 4th edition with a preface dated 1 June 1968 (raw 1968 l.79) although ACS says 'late 1968 or early
    1969'.
  - 2017: removal of 10.1(e). Neither raw 2017 nor raw 2019 has 'insufficient time'.
  - 2019 Law 15.1 sentence and its MCC explanation (S04).
- **Wikipedia facts** cited from S54-02 (Wright, Gravesend 1890; Centurion 2000 'declared at 0 for 0'; forfeitures 'usually ... in shorter
  competitive two-innings matches') are in the snapshot, and the rows mark them as tertiary.
- **DC-039**: keeping P16/P17 as removed in 1947 is right. The 1947 Law 22 Note 3 does not mention declarations, so the 1939_1947_E026 label's
  'absorbed' claim is weaker than the tree.
- **Event 1968_1980_E012** is correctly left out (by 1962 Law 16 names only Law 14).

## Unreliable editions for this aspect
- **1890**: pocket reprint. 'may declare their innings at any end' follows the 1889 proposal wording, with 'any' for 'an'. Content right,
  wording unofficial.
- **1900**: Wright pamphlet. Prints the superseded 1889 Law. Exclude it from pooled statistics.
- **1902-1923**: the instruction rows rest on unsegmented sections with no change events, hand-checked against raw (fine).
- **1968**: printing date versus ACS date (noted).
- No processed-text number errors affect this aspect.

## Fixes applied (all checked with check_aspect.py: PROBLEMS: 0)
- `tree_by_edition.csv`: 1920 P23/P24 status moved -> unchanged; 1920 and 1923 P23/P24 printed_location corrected (4 rows).
- `changes.csv`: DC-024 and DC-025 deleted (92 -> 90 rows).
- `PARENT_RULES.md`: judgement 6 sentence on the 1920 'move' corrected.
