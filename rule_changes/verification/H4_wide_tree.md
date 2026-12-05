# H4: Independent review of the wide-ball aspect tree (`rule_changes/data/aspects/wide/`)

Reviewer: independent. Date: 2026-12-05. I changed only the wide aspect's own files (see section 8). I did not touch other aspects, scripts or shared files.
Inputs: `ASPECT_TREES_SPEC.md`, `DATA_INTEGRITY_FINDINGS.md`, H2/H3 reports (for format), the processed and raw texts of all 44 editions, Rait Kerr 1950
(S16: text and chronology), and the local evidence texts: S01 thapos 2000 Code (2010 edition), S03 MCC 2013 changes, S08/S09/S11 ACS 1947/1980,
S53-01 Wikipedia and S53-02 Strathmore handbook. I also read the builder's `nodes.csv` (37 nodes), `tree_by_edition.csv` (592 rows), `changes.csv`
(146 rows), `links.csv` (134 rows), `PARENT_RULES.md` and `new_sources_aspWIDE.csv`.
`check_aspect.py` reported PROBLEMS: 0 before my fixes and still does after them. I confirmed the checker is live: a mutated quote in a scratch copy produced 17 problems.

## Verdict

**Sound.** The tree is complete across all 44 editions and every quote is verbatim. Wording that rests on artefact editions is flagged correctly.
No provision is missing. I found no high-severity error. Of 13 issues: 3 medium and 10 low. I fixed 6 (section 8). The rest are judgement calls, listed as
recommendations.

| Check | Items | Result |
|---|---|---|
| 1. Quotes: checker | 592 rows | PROBLEMS: 0 |
| 1. Quotes vs RAW OCR (script over every fragment, plus a hand look at about 40) | 515 unique edition+fragment pairs | 444 match the raw text exactly once punctuation and spacing are ignored. The other 71 differ only by OCR noise ('Widcs', 'Widoball', 'tlie', 'asaoon', 'Le allowed'), except the 1857 Law 45 (P14), which is not in the raw text (imputed from 1835, already flagged by the builder). No invented numbers: the dismissal-Law lists (1939 'Laws 23, 25, 28, 29 and 30'; 1947 '38 or 42 ... 36 or 40'; 1980; 2000-2019) match the raw text. The 1816 AI invention 'to them' (raw 'to the/') is correctly kept out of the quote. One quote misleads (M-1, fixed). |
| 2. Completeness | every 'wide' passage in all 44 editions (Laws, Notes, 1902-1932 Instructions/Signalling, 1939-1968 Notes for Scorers, 1980+ Signals, 2017 Law 18.10.3) | All wide provisions are in the tree. No one-day or single-wicket section has a wide provision (checked 1835-1884 single-wicket Laws and the 1968-2000 one-day passages). One link is missing (L-8). |
| 3. Parents (blind rebuild) | 429 provision-edition instances | 374 agree (87%). The 55 that differ come from one judgement (T-1). |
| 4. Status values | all 120 non-`unchanged` rows plus spot checks of `unchanged` | consistent with the text and with changes.csv; 2 debatable conventions (L-6) |
| 5. changes.csv | 146 rows; all 14 `stated` rows checked against the sources | 12 `stated` rows are supported. 2 went beyond the source (M-2, M-3, both fixed). 4 rows cite a source that does not bear on the effect (L-4, L-5). |
| 5. Event coverage | 58 labelled events matching `\bwides?\b` | 37 cited in changes.csv, 9 explained in PARENT_RULES, 5 recorded as links. The 7 left are out of scope (leg bye, follow-on, wicket width, Law 19/20 penalty lists) or link-level (1932_1939_E027, see L-8). |

## 1. Blind rebuild (done before opening the builder's files)

Presence by edition (my notes; `P` numbers mapped to the builder's ids afterwards):
- **1752-1803**: no wide provision (S16 serial 17 'Wides were not recognised'). **1806** (Bailey, c.1809-11): wide = over the head or 'so wide that
  the Striker cannot play at it'; one notch put down to the Byes; not one of the four balls. **1809** (Baxter): absent. The authentic Wallis code
  of May 1809 (S31-03) also has no Wides rule. **1816/1820**: as 1806. **1823/1828**: 'out of Distance to be played at'; umpire adjudges with or
  without appeal; 'even although he attempt to hit it'; one run, to the Byes; not one of the four balls. **1830**: 1820 wording with 'put down as
  a wide ball'. **1835/1857** (c.1845): 'in the opinion of the umpire ... not fairly within the reach'; bringing himself within reach cancels the wide;
  run scored as wide balls; Law 13 lets the batsmen run (all runs are wides; one run if none), allows dismissal only by run out, and puts the bowlers'
  names on the score; Law 45 says when to call. **1884-1900**: Law 12 (so high over or so wide, not within reach; umpire calls); Law 13 (not one of the
  over); Law 16 (runs as wides, one if none); call Law 49/48a/48/48b. **1902-1932**: adds the Notes on Law 12 (the test is reach, the call ignored if hit,
  the batsmen do not cross back after one run; 1906 ball at rest and the right to hit it; 1908 ball not dead and stumped or run out), Law 13 Note
  (recorded on the score sheet), Law 16 Notes (byes/overthrows scored as wides; hit wicket) and the signal code. **1939**: lettered notes; dismissals
  listed by Law number; Notes for Scorers 1(d)(iii) (bowler's analysis). **1947-1968**: Laws 28-29 (guard-position test; call and signal; notes on
  ball at rest, signal, revoke; 1962 adds fielders' interference); scorers' note 1(c). **1980/1992**: Law 25.1-25.8 plus Note (a). **2000-2010**: Law 25.1-25.8
  (definition 25.1(b), contact, from the instant of delivery, revoke if no-ball, additive penalty, debited to the bowler). **2017/2019**: Law 22.1-22.9
  (delivery stride, contact 'only as the ball passes', no Handled the ball).

My parenting: concepts for definition, call/signal, penalty/runs, recording, and a 'ball in play / dismissals' concept (ball not dead, the
dismissal provisions). Over-count at the root. Qualifications under the provision they qualify. This matches the builder's tree except for T-1.

**T-1 (judgement, 55 instances: P19 x21, P26 x14, P27 x11, P28 x9).** The builder dropped concept C05 'Dismissals off a wide': P26-P28 now hang from the
root and P19 (ball not dead) sits under C02 (call), following NOBALL.C09. Spec rule 3 allows a concept that carries 2 or more provisions at some
time, and C05 would carry P27+P28 (+P19) in 1908-1932. Either choice is defensible. The builder's choice keeps it comparable with the no-ball tree. *Recommendation*: keep it,
but note in PARENT_RULES that rule 3 would also permit C05. No fix applied.

Smaller placements where I agree with the builder after reflection: P17 (revoke if hit) under P14 rather than under P01; P18 (no-ball revokes) under P14;
P25 at the root (rule 5); P09 under C01.

## 2. Issues

### Medium

**M-1 P25 quote reads as the opposite rule (1884-1968, 21 rows). FIXED.**
*Location*: tree_by_edition.csv, P25, editions 1884-1968. *What is wrong*: the quote `Wide ball shall be reckoned as one of the` is a valid substring of
'Neither a No-ball nor a Wide ball shall be reckoned as one of the Over', but on its own it states the reverse of the rule.
*Evidence*: processed texts 1884-1968, Law 13/23; raw 1892 'Neither a “No-ball”nor a “ Widoball” shall be reckoned'.
*Fix applied*: quote changed to `Neither a No Ball nor ... Wide ball shall be reckoned as one of the` (keeping the edition's own 'ball'/'Ball').
The checker still passes.

**M-2 WD125 (P32, 1992>2000) 'stated' basis and the 'debited since 1983' question. FIXED.**
*What is wrong*: the row was `stated` on S01 Law 25.6 + S53-01 and said 'Wides now count against the bowler's figures in the Laws'. S53-01 (Wikipedia)
does not mention the 2000 Code. Its claim ('only ... since the early 1980s - the first Test ... September 1983') is uncited and concerns published Test
analyses. The Laws had already recommended charging wides to the bowler, 1939-1968: Notes for Scorers 1(d)(iii)/1(c)(iii) 'Whatever runs [1947: All
runs] are scored from Wide Balls are entered as Extras, and inserted in the bowler's analysis with a cross' (raw 1939a/1947/1952/1962/1968 confirm). The
parallel no-ball clause says expressly that 'Such runs count against the bowler in his analysis'. 1980/1992 are silent (ACS S11 has no scorers'
analysis clause). *Resolution*: there is no conflict between Law texts. 2000 turns a 1939-1968 recommendation, absent in 1980-1992, into Law. The 1983
date is a statistical convention for Tests (tertiary, uncited).
*Fix applied*: WD125 `effect_basis` set to `inferred`, practical_effect and notes rewritten to say this. WD068 notes changed from 'appears to conflict ...
left unresolved' to the resolution above.

**M-3 WD020 (P01, 1820>1823) 'stated' not supported. FIXED.**
*What is wrong*: S16 ch.3 pp.32-33 does not discuss the 1823 rewrite. Rait Kerr's 'much doubt' passage concerns Lambert's pitching dictum and an MCC
instruction about break. It mentions 'out of distance to be played at' only as the wording replaced in 1845.
*Fix applied*: `effect_basis` set to `inferred`, and the practical_effect now says what Rait Kerr does and does not say.

### Low

**L-1 P24 label was an interpretation. FIXED.** 'Note: one run off a wide is not doubled' does not say what the note says ('the batsmen do not cross
over to the positions they were in before the run was made'). Relabelled 'Note: batsmen keep ends after one run' (nodes.csv, PARENT_RULES.md).
The description and WD054 (basis inferred, low) are unchanged.

**L-2 WD120 (2000 additional-run penalty) evidence rested on the league handbook. FIXED (evidence only).** The change itself is primary: 1980/1992
Law 25.2 'A penalty of one run for a wide shall be scored if no runs are made otherwise' (S11, raw 1980) against 2000 Law 25.5 'in addition to any other
runs scored'. S53-02 (2001 Strathmore handbook, read locally) does state it as a main 2000 change, so `stated` can stand. I added `S11 Law 25.2` and a
note. The 'five wides, not four' illustration is S53-01 describing present practice, applied to the change by inference. That is acceptable as worded.

**L-3 WD001 first-appearance dating. FIXED (evidence only).** I added S31-03 (ACS transcription of the authentic Wallis code of 25 May 1809: no Wides
rule), which brackets the first Wide Law between May 1809 and 1811. That agrees with S16 serial 56 ('Before 1811') and the 1810 Lambert incident (S16
ch.2 pp.28-29, checked: 'The first Law to deal with Wides probably resulted from ... Lord's in 1810'). The first *reliable* dataset edition with
the Law is 1816 (T. Craft).

**L-4 WD126 (2008>2010 P01, 'conjecture')** cites S53-01, which only gives the present test. *Recommendation*: drop the citation or set the basis to `none`.

**L-5 Citations that do not bear on the effect.** WD061 cites S36-06, which the row itself says has no Notes. WD060 and WD037 cite S16 serial 89, which is about
runs off a wide, not stumping or run-out. The effects are readings of the text. *Recommendation*: cite the dataset texts, or say 'inferred from
the text' and remove the misleading source.

**L-6 Status conventions (consistent, debatable).** 1884 P14 `modified` for 'must ... as soon as ever it shall pass' -> 'shall ... as soon as it shall
have passed' (effect none: arguably `moved`/`unchanged`). 1947 P17 `moved` although 'the call shall be ignored' became 'should revoke the call'
(the mechanism and modal both change: arguably `modified`). 2000 P16 `unchanged` despite 3.13 -> 3.14, by the builder's stated renumbering rule. No change
needed if PARENT_RULES item 7 is accepted.

**L-7 P09/P10 in 1906-1939.** The Note ('remains stationary ... no runs can be added') does not name a wide. It is in scope only because it is printed
among the Notes on Law 12. From 1947 it says 'Wide should not be called'. This is acceptable, but the node label 'not a wide' is accurate only from 1947.
*Recommendation*: add a nodes.csv note.

**L-8 Missing link (1902-1932).** The Notes on Law 25 (Hit wicket) open '(See Law 16, Note 3.)' (1932: 'Note 5'). This almost certainly points to the
hit-wicket-off-a-wide Note (P27). Event 1932_1939_E027 records the cross-reference being replaced. Note numbers are not printed in the processed text, so
I did not add the link. *Recommendation*: check the page and add a `cross_reference` on P27 for 1902-1932.

**L-9 S01 cited for 2000 wording.** S01 is the 2010 (4th edition) text, whose Law 25.1(a), 25.2(a)(ii) and 25.5 wording differs from the 2000
text (the 2008>2010 changes WD126-WD128). WD109-WD122 should cite the dataset's 2000 text, or note that S01 is the 2010 printing.

**L-10 Label 1992_2000_E024 is wrong on 'metric figures for the wide guidelines'** (builder's finding confirmed: 2000 Law 25 has no wide guidelines).
The fix belongs in the shared labels, which I did not touch.

## 3. changes.csv dating and edition lag (all rows checked)

- 1806 first appearance: handled correctly (EDITION_ARTEFACT_1806_1809 notes; true date c.1810-11).
- 1828 serial 71 (wide entered as wide, 19 May 1828) first shows only in the unreliable 1830 booklet. The lag is noted in WD028.
- The '1835' text is c.1845. WD031/WD032 (serial 91, 1845), WD035/WD036 (serial 89, 1844) and WD038 (c.1844) all say so. The 1835 'ball dead on the call'
  rule (serial 80b) never appears in the dataset. That is stated.
- 1857 P14 is imputed from 1835 (Law 45 is not in the raw OCR). It is flagged.
- 1947 serial 134 (WD073/WD074) is correct with no lag. 1962 P11 (WD084): S08 says 'late 1962 or early 1963', and the dataset 1962 printing has it, which is consistent.
- 2017 Handled the ball removal (WD145): dated to the 2013 5th edition (S03, quote verified: 'If the striker handles the ball while playing (at) it, it
  cannot be out of his reach'). The lag is noted.
- 1902 Notes: may predate 1902 because 1900 is the Wright pamphlet. This is noted (WD050-WD056).

## 4. Editions unreliable for this aspect (agree with the builder, with additions)

| Edition | Recommendation |
|---|---|
| 1806 | Exclude from change counts. The content is real but dated c.1809-11, after the dataset's 1809. |
| 1809 | Exclude (Baxter). Absence of wides is also true of the authentic 1809 code (S31-03), so the absence itself is not wrong. |
| 1830 | Exclude (unofficial booklet; P01/P03/P13/C02 artefacts). |
| 1816 | Use for presence. Wording is reliable except the AI-invented 'to them' (raw 'to the/'), which is correctly outside the P20 quote. |
| 1820 | Usable. The raw wide passage is garbled ('a:rty', 'n.e Byes', 'jror Balls'), but the clean-up matches 1816/1806. No invention found. |
| 1828 | Flag dating: reprint before the 19 May 1828 amendments (still 'byes'). |
| 1835 | Treat as c.1845 for all wide dating. |
| 1857 | Flag P14 only (imputed). Laws 12-13 are genuine in the raw OCR. |
| 1884-1900 | Usable. Only call-Law numbers differ (Pile/pocket/Wright). |

## 5. Files changed by this review (all within `rule_changes/data/aspects/wide/`)

1. `tree_by_edition.csv`: P25 quote for 1884-1968 (21 rows), M-1.
2. `changes.csv` (CRLF line endings preserved): WD020 basis and effect (M-3); WD068 notes and WD125 basis, effect and notes (M-2); WD120 evidence + note (L-2);
   WD001 evidence + note (L-3).
3. `nodes.csv` and `PARENT_RULES.md`: P24 label (L-1).

After these changes `check_aspect.py rule_changes/data/aspects/wide` reports PROBLEMS: 0. The branching counts are unchanged: no parent was edited.

## 6. Open items

T-1 (C05 dismissals concept), L-4, L-5, L-6, L-7, L-8 (verify Law 16 note numbering, then add the link), L-9, L-10 (shared label fix).
