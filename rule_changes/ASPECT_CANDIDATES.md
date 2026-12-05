# Candidate aspects for evolving rule trees

An aspect is a topic whose rules are spread across Laws, notes and instructions and can be followed through the editions.
"Events" = substantive change events (data/final/substantive_changes.csv) in the main Law(s) it sits in; a rough guide to how much history there is, not a count of the aspect's own changes.
Done: L.B.W., no-ball, follow-on.

## A. Ways of getting out (dismissal)
1. Bowled (≈10 events) and hit wicket (9)
2. Caught (11), including the fieldsman's position and the ball's carry
3. Stumped (10) and the wicket-keeper's position (13)
4. Run out and batsman out of his ground (12 + 11)
5. Handled the ball, hit the ball twice, obstructing the field (10 + 15 + 10): the "unfair-dismissal" family
6. Timed out and retired (inside the substitutes/retiring Law)
7. Appeals (19): how and when a dismissal is claimed and decided

## B. Bowling and delivery
8. Wide ball (14): left out of the no-ball tree, so a natural pair with it
9. The over (17): length, change of bowler, restrictions on who bowls
10. The bowler's action: throwing, over-arm vs under-arm, round-arm
11. Bowling at the batsman: short-pitched and high full-toss rules, bouncer limits
12. Bye and leg bye (12) and the scoring of no-balls and wides (7)

## C. Batting and scoring
13. Scoring runs (20), including short runs and the boundary (12)
14. Overthrows and penalty runs
15. The bat (9) and the batsman's equipment (pads, gloves, helmets)
16. Innings and its end (declaration 13, forfeiture, closure)
17. Result of the match (14): win, tie, draw, abandonment, and the draw rules

## D. Fielding and the fielders
18. The fieldsman (14): who may field, substitute fielders, restrictions on positions
19. Leg-side field restrictions (a post-1950s growth, cut across several Laws)
20. Lost ball and dead ball (15 + 23): when play is stopped

## E. People and procedure
21. The umpires (17): number, powers, signals, who decides what
22. Substitutes, runners and leaving the field (20)
23. Unfair play (26): the largest Law by events, includes ball tampering, time-wasting, damaging the pitch
24. Captains and the toss (including the choice to bat or field)
25. Scorers (and scoring signals)

## F. Time and play
26. Intervals (18 + 6): lunch, tea, drinks, interval between innings
27. Start and cessation of play (16), including light, rain and the minimum overs
28. Time limits and over rates (a growth area after 1980)

## G. Equipment and playing area
29. The ball (15 + 7): weight, size, condition, replacement, new ball
30. The pitch (7) and the preparation and maintenance of the playing area (27: the biggest Law by events)
31. The creases (8 + 11) and the stumps and bails (8 + 7)
32. Covering the pitch, rolling, mowing, sweeping, and the heavy roller
33. Boundaries and the boundary rope

## H. Cross-cutting, across several Laws
34. Technology (decision review, third umpire, ball tracking, light meter): 2000s onward only
35. Player conduct and discipline (Spirit of Cricket, Code of Conduct): mostly 2000 onward
36. Safety (helmets, protective equipment, dangerous play)
37. Limited-overs and one-day provisions (the appendix "One-day Matches", then folded in)

## Suggested next pilots
- **Wide ball** (pairs with no-ball, already half-scoped)
- **Declaration / innings closure** (links to follow-on)
- **The over** (a clean, short history, a good control)
- **Unfair play** (most events, 1744 to 2019, large and varied)
- **Substitutes and runners** (grows, and splits and merges)
- **Preparation and maintenance of the playing area** (largest, probably the hardest)

## Practical checks before choosing
- An aspect needs a text in at least about 15 editions; earlier aspects (1744 to 1800) may be a single sentence.
- Some editions are unreliable printings (see DATA_INTEGRITY_FINDINGS.md) and are excluded from branching statistics.
- The 1902 to 1932 instruction sections are unsegmented, which matters for umpire-, ball- and pitch-related aspects.
- Technology and conduct aspects exist for only the last few editions; they have no long history to extract a distribution from.
