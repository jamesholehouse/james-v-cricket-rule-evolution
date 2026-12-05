# H3: adversarial verification of the follow-on aspect tree

Dataset: `rule_changes/data/aspects/followon/` (nodes.csv 22 nodes, tree_by_edition.csv 284 rows over 30 editions 1835-2019,
changes.csv 70 rows, links.csv 112 rows). `check_aspect.py` reports PROBLEMS: 0 (format and quote fragments are fine).
Read-only review; nothing modified except this file.

Method: (1) I built the follow-on provision list and parent for 18 editions from the processed and raw texts
(aspect_grep with several patterns, then the full Law text) **before** opening tree_by_edition.csv, then compared.
(2) I searched every edition for follow-on wordings. (3) I checked 33 changes.csv rows against old/new texts, Rait Kerr
(S16 text and gold chronology serials 78, 95, 111, 114, 121, 123), the 1939 '(Revised ...)' tags, ACS S09/S11 and the MCC
texts. (4) I checked the parent policy. (5) I compared the change-event labels with changes.csv event_ids.

## Verdict table

| Check | Items checked | Correct | Problems |
|---|---|---|---|
| 1a. No follow-on before 1835 (processed + raw 1752-1830, 'follow', 'innings', 'runs less') | 15 editions | 15 | 0. The only 'innings' hits are betting rules ('beat the other in one innings') |
| 1b. Blind rebuild: presence of provisions (1835, 1857, 1884, 1896, 1900, 1902, 1914, 1920, 1923, 1932, 1939, 1947, 1952, 1962, 1980, 2000, 2010, 2017) | 111 dataset provision-rows / 110 found blind | 110 | 1 (1923 P06 rests on a pointer only) |
| 1c. Blind rebuild: parent assignment | 111 rows | 103 | 8 rows: P18 parent (4 rows in the checked editions, 7 overall), P11 parent (2 rows, defensible) |
| 1d. Node identity / reading of unreliable editions | 18 editions | 17 | 1 (1900 P02 is the as-printed single margin, closer to P01) |
| 2. Completeness, all 30 editions | every follow-on passage | all represented in tree or links | 0 missing (see notes) |
| 3a. changes.csv: change really in the texts | 33 rows | 33 | 0 |
| 3b. Dating / edition-lag notes | 33 rows | 32 | 1 (FO-025 note contradicted by later MCC editions) |
| 3c. practical_effect vs source / basis | 33 rows | 30 | 3 (FO-012 'stated' over-claims; FO-028 conjecture inside an 'inferred' effect; FO-058 status) |
| 4. Parent policy / scaffold consistency | 3 concepts, 22 nodes | sensible | 3 small inconsistencies (status conventions, shared lead-in quote) |
| 5. Follow-on change events missing from changes.csv | 25 relevant non-declaration events | 24 used + 1 wording-only correctly omitted | 0 |

Rows sampled for check 3: FO-001, 004, 005, 006, 007, 008, 009, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020, 021, 023,
025, 026, 027, 028, 029, 030, 034, 039, 040, 041, 042, 048, 056, 058 (also read all other rows).

## Blind rebuild: what I found, edition by edition (agreement with the dataset)

- **1835** Law 46 'The players who go in second shall follow their innings, if they have obtained one hundred runs less than
  their antagonist.' Dataset splits it into P01 (margin, under C01) + P07 (compulsory, under C02). Agree (the split of one
  sentence into two provisions is a design choice, see policy notes).
- **1857** Same text, but the raw 1857 OCR contains **no** follow-on text at all (`grep follow 1857_raw.txt` hits only
  'as follows'); Laws 44-47 are imputed from 1835 (F2 report). Dataset flags it in printed_location. Agree, with the caveat
  below.
- **1884** Law 54 (Pile numbering) 80 runs; One Day Matches Law 1 60 runs (raw 'GO'), both compulsory. Agree (P01 mod., P04
  new, P07 moved).
- **1896** Law 53 '120 runs ... in a three-days match, or 80 runs in a two-days match'; one-day 60 (raw 'CO'); compulsory.
  Agree (P01 split into P02+P03).
- **1900** (Wright pamphlet) '150 runs less than the opposite side' (no match length), one-day 75, compulsory. Agree on
  presence; see problem 2 on node identity.
- **1902** option; 150 three-day / 100 two-day; one-day 75 option. Agree.
- **1914** new Law 55 (first day lost / first two days lost). Agree (P12, P13 under C03). Not in 1906-1913 (checked).
- **1920** Law 55 adds the two-day sentence; three-day clause 'Law 54 and Law ...'. Agree (P13 mod., P14 new).
- **1923** Law 53 plus '(See special alterations which apply to cricket in Australia only.)'. The 200-run figure is **not**
  in the 1923 text (raw or processed). Disagree on P06 (problem 1).
- **1932 / 1939** 'leads by 150 runs (in Australia 200 runs) in a match of three days or more'; Law 55 unchanged. Agree.
- **1947** Law 14 (150/100/75, option), Note 1 'In Australia ... 200 runs', Law 16 delayed start. Agree.
- **1952** Australian note absent (confirmed in raw 1952, lines 335-347); Law 16 still 'Laws 14 and 15'. Agree.
- **1962** Law 16 'Law 14 shall apply'. Agree.
- **1980** 13.1 (two-innings; 200/150/100/75; option), 13.2 Day's Play Lost. Agree on presence; P18 parent differs.
- **2000 / 2010** 13.1(a)(b), 13.2 Notification + 'Law 10.1(e) ... shall apply', 13.3 (lost day + whole-day + first-over
  sentences). Agree (11 provisions).
- **2017** 14.1-14.3; 'Once notified, the decision cannot be changed' new; Law 10.1(e) pointer gone. Agree.

## Problems (one line each: evidence, then the fix)

1. **1923 FOLLOWON.P06 present on a pointer only.** The 1923 text has only '(See special alterations which apply to cricket in
   Australia only.)'; the overseas alteration with '200' is not in the 1923 book (raw 1923 has no 'Australia'/'200 for 150'
   apart from this pointer and the new-ball 200 runs). The pipeline itself records it as 'Cross-reference pointer added ...
   no rule text added' (record 1920_1923_0104). The spec says a provision is present iff the edition text contains it. **Fix:**
   either drop the 1923 P06 tree row (keep the existing links.csv cross_reference row), make 1932 P06 `new` and move FO-028's
   dating and effect to a 1923->1932 add row; or keep the row but state in printed_location/notes that the presence is
   inferred from a pointer and exclude it from branching metrics. Either way FO-029 should not be a 'move'.
2. **1900 P02 encodes the official content, not the printed text.** The Wright pamphlet prints one figure with no match
   length: 'if they have scored 150 runs less than the opposite side' (raw 1900 l.256-258). As printed this is a single
   margin for all longer matches (the P01 pattern), not the three-day margin P02. The spec says to treat an unreliable
   edition 'as present in that edition only as printed'. **Fix:** low priority; at least add to FO-014 notes that the node
   choice follows the official text; better, record 1900 as P01 modified (80 -> 150), P02/P03 removed in 1900 and re-added
   in 1902, with notes calling all of it a pamphlet artefact.
3. **FO-012 (1894, P02 add) effect_basis 'stated' over-claims.** 'Fewer sides are made to follow on' is the reviewer's
   inference; the claim that a side 'can no longer easily throw wickets to bring the follow-on about' is stronger than the
   only source: tertiary S35-07 (Wikipedia, quoting Wisden) says only that 'the follow on rule was adjusted for the subsequent
   season'; S35-06 (Cricket 1894) says the meeting gave no reason; the cited Rait Kerr ch.4 p.55 passage ties the University
   matches of 1891/1893/1896 to the **1900** optional rule ('to bring about the change to an optional rule in the following
   year'), not to 1894. Raising the figure to 120 makes the tactic need a bigger deficit, it does not prevent it. **Fix:**
   basis `inferred` (or keep 'stated' only for the narrow claim 'adjusted after the 1893 incident', citing S35-07 as
   tertiary), soften the wording, drop S16 ch.4 p.55 from this row's evidence.
4. **FO-025 / 1920 P13 printed_location note contradicted.** The note says the dropped 'Law 53' in the three-day/two-days-lost
   clause 'may come from this printing' because the ACS 1919 text keeps 'Laws 53, 54 and Law 1'. But every later MCC edition
   in the dataset keeps the shorter form: 1923, 1932 and 1939 all read 'Law 54 and Law 1 "one day matches" shall apply as if the
   match were a one day match' (1939 l.453-455, an MCC edition edited by Rait Kerr). So it is the standing MCC wording from
   1920 on, not a one-off printing variant. The same applies in reverse to FO-027 (1923 P14 'ACS 1922-1927 give Law 1 only'
   while 1932 and 1939 print 'Law 54 and Law 1'): the ACS transcriptions look out of step with the MCC books here. **Fix:**
   reword both notes ('later MCC editions 1923-1939 keep this wording; the ACS transcription differs'); confidence can rise.
5. **FO-028 effect mixes conjecture into an 'inferred' row.** 'On Australia's hard, true pitches the follow-on is harder to
   impose' gives a rationale that no source states (notes admit 'Pitch rationale is inferred'). A bigger margin makes the
   follow-on harder to impose anywhere; the pitch clause is conjecture. **Fix:** delete the pitch sentence or mark the row
   `conjecture` for that part.
6. **FO-058 / 2010 P02 status 'modified' for a wording-only change.** 'minimum required leads' -> 'minimum leads'. The row
   itself says 'None: wording only', basis none, and the event 2008_2010_E013 is SEMANTIC_WORDING. Comparable wording changes
   elsewhere are not called modified (2017 P09 'his/her', 2017 P15 'actual start of the match' -> 'start of play' are `moved`;
   2008 P15 lost full stop is `unchanged`). **Fix:** status `unchanged` in 2010 and drop FO-058 (or keep a note), for
   consistency with the spec ('modified' = substance or reading changed).
7. **P18 parent (1980-2019, 7 rows).** 'In a two innings match the side which bats first ... shall have the option' limits
   the scope of the follow-on itself (and of the option P08), not the 'Required margin by match length' (C01). Under policy
   rule 1 a qualification of another provision is its child. **Fix:** make P18 a child of P08 (or put it directly under the
   root); not wrong enough to distort results, but it inflates C01's branching (C01 has 5 children in 1980-2019 because of it).
8. **P11 parent (2000-2010, defensible).** 'Law 10.1(e) (Insufficient time to complete rolling) shall apply' is a
   consequence of enforcing the follow-on (P08) rather than of notifying it; printed in the Notification clause. Child of P09
   is acceptable; child of P08 would match rule 1 more literally. No change required; note it.
9. **2000 status conventions slightly uneven.** P03 and P04 are `modified` ('minimum required leads'), P05 `modified' ('at
   least 200'), but P08, whose own 2000 quote contains the same 'leads by at least 200 runs', is `unchanged`. Defensible (P08 is
   about the option) but the 'minimum = at least' reading is a judgement that the 1980 'leads by N runs' already meant; FO-049
   to FO-052 say 'less explicit', which is fair. **Fix:** optional; add a note that these four 'modified' rows are a
   clarification with no change in play, so counts of substantive modifications should not include them.
10. **Shared lead-in quoted under P02 only (2000-2019).** 'The same option shall be available in two innings matches of shorter
    duration with the minimum (required) leads as follows' governs P02, P03 and P04, but only P02 quotes it, which is why only
    P02 is 'modified' in 2010. **Fix:** quote only '150 runs in a match of 3 or 4 days' for P02 (as P03/P04 do), or note it.

## Notes that are correct and worth keeping (verified)

- Dates: serial 78 (20 May 1835), 95 (15 May 1854: 80 runs / one-day 60), 111 (10 June 1894; the 1939 tag says '10th July,
  1894', both given in FO-011), 114 (2 May 1900, optional; 150/100/75), 121 (6 May 1914 and 7 May 1919), 123 (4 May 1927,
  three days or more), and the 1939 tags '(Revised 10th July, 1894; 2nd May, 1900; 3rd May, 1922: 4th May, 1927.)' and
  '(Introduced 6th May, 1914. Revised 7th May, 1919.)' all match the dataset's notes.
- Edition lag is handled correctly for 1854 (shows 1884; 1857 imputed), 1900 (shows 1902; Wright pamphlet), 1927 (shows 1932).
- 1890 'moved' rows for P01/P07 are correctly called a Pile-numbering artefact in FO-009/010.
- 1952 removal of the Australian note: S09 says 'In September 1951 the Australian Cricket Board of Control agreed that the
  follow-on margin should be 150 rather than 200. Subsequent to that date, the Note was no longer published' - FO-040 'stated'
  is supported.
- FO-017/018 'stated': Rait Kerr ch.4 says the University matches 'pointed to the absurdity of a rule which forced a side to
  field for two consecutive innings on the improved pitches of the day, and then possibly to have to bat last on a crumbling
  pitch. It required however considerable pressure from Australia, and the failure to win a Test match after Australia had
  automatically followed on in 1899 at Old Trafford, to bring about the change to an optional rule in the following year.'
  Supported.
- FO-004 'stated': Rait Kerr ch.3: 'a "Follow on" rule designed to reduce the number of undecided matches'. Supported.
- FO-031 to FO-034 'stated' (1947 no change of intent; 'Sixty old Laws, including three for one-day matches, were condensed
  into forty-seven'). Supported.
- 1932 P06: raw 1932 l.151-152 keeps the overseas section 'FOR AUSTRALIA ONLY. Law LIII. Substitute "200" for "150"', as
  FO-029 says.

## Completeness (check 2)

Patterns searched in all 44 editions: 'follow', 'follow-on/follow on/followon', 'follow their/its innings', 'runs less',
'leads by', 'lead on first', 'no play', 'first day', 'day's play lost', 'start of play is delayed', 'Australia', 'one day
match', 'case provided for', 'consecutive innings', 'enforces'. Every follow-on provision is in the tree. Passages outside
the tree are correctly handled as links: Law 1 / 12 / 13 'except in the case provided for in Law 53/54/14/13' (1884-2019),
One Day Matches Law 2, 2000-2010 Law 2 substitute restriction 'in the case of a follow-on or forfeiture', 2000-2010 Law 10.1(e)
rolling 'enforces the follow-on', Law 22.2/17.2 start of an over. The 1939 '(Revised ...)' tags are dating metadata, used in
notes. Nothing missing. (2017 Law 9 and Law 24 no longer mention the follow-on: confirmed.)

## Event coverage (check 5)

All follow-on events are in changes.csv: 1830_1835_E050, 1857_1884_E001, E070, 1892_1896_E008, 1896_1900_E012, E034,
1900_1902_E002, E057, 1913_1914_E021, 1918_1920_E028, 1920_1923_E034, 1923_1932_E035, 1932_1939_E050, E052, 1939_1947_E002,
E014, E017, E084, 1947_1952_E005, 1952_1962_E003, 1968_1980_E009, E012, 1992_2000_E008, 2008_2010_E013, 2010_2017_E018.
Not used, correctly: 1884_1890_E008 (NOT_A_CHANGE, Law 1 cross-reference number), 2008_2010_E014 (STRUCTURAL/wording_only,
Law 13 'one days duration'), the declaration events (out of scope), 2008_2010_E011 (Law 10 rolling rewrite; touches the
follow-on only through the link; its practical effect for enforcement is the same as in 2000, which FO-054 already
describes). The 1923 Australian pointer has no event (record 1920_1923_0104 is unlabelled), as FO-028 says.

## Policy and scaffold (check 4)

The three concepts (C01 margin by match length, C02 compulsory/optional and how the choice is exercised, C03 days lost at the
start) are natural cricketer's groupings, stable across editions, and match the spec's scope list. Rule 1 is applied
consistently (P06 under P02, P09 under P08, P10 under P09, P16/P17 under P15). Two modelling choices affect the
branching-factor results and should be stated with them: (a) one printed sentence is split into a margin provision and an
enforcement provision (1835-1900 P01/P02/P03/P04 + P07; from 1902 the margins + P08), so the compulsory -> optional change
can be tracked, which adds a C02 branch to every tree; (b) each margin figure is its own provision (C01 has 3-5 children from
1896), so the C01 fan-out grows with the number of match lengths named, not with new rules.

## Overall assessment

The follow-on dataset is reliable. Blind reconstruction agreed on 110 of 111 provision-rows. All quotes check, all
dates agree with Rait Kerr, the 1939 MCC tags and ACS, and the known bad editions (1857 Toronto, 1884 Pile, 1900 Wright)
are flagged in the right places. The problems are small and local:

- **Not yet to be trusted as is:** the 1923 P06 row and FO-028/FO-029 (presence rests on a pointer); the 1900 tree (it shows
  the official three-day node for a printed one-figure rule) and, more generally, the **1857 and 1900 trees as states of the
  Laws**. The 1857 tree is wholly imputed from 1835 (the real 1854-1857 Law was 80 runs, with 60 for one-day matches), and
  the 1900 tree shows a still-compulsory rule that was officially optional from May 1900. Branching statistics that pool all
  editions should exclude or flag 1857 and 1900 (and 1890 duplicates 1884-1892).
- **Downgrade before use:** FO-012 effect_basis (stated -> inferred, tertiary only); FO-028 pitch sentence (conjecture).
- **Cosmetic or consistency fixes:** FO-058 / 2010 P02 status; P18 parent; the FO-025 and FO-027 notes on ACS vs MCC
  wording of Law 55.
- Everything else, including the 1896/1900/1902 sequence, the 1914-1939 Law 55 cases, the 1922/1927 Australian and
  three-days-or-more changes, the 1947 merge, the 1952 removal, the 1980 five-day tier and the 2000/2017 notification
  rules, is correctly represented.
