# Round 1 commentary handoff

Status: COMPLETE for current-source readability. Classification is unchanged (262160/262160 bytes).

Scope: 1738 of 1738 regions reviewed, including 505 of 505 code regions. Method, working files and the
difference between hand-written and generated data descriptions are in commentary/progress.md.

Verification: `commentary.py verify` byte-identical at handoff, naming check clean, reading copy refreshed.
The final audit was not run and `editorial_audit` was left pending for the audit phase.

Corrected late: $25 and $26 were first named as counters that are only cleared. They are the object round
counter and a random source, now ObjectClock and ObjectMix. Comments that used them were rechecked.

## Follow-up after the readability review

Both gaps were worked through in all code banks. Raw compares fell from 423 to 195 and raw non-zero loads from
1171 to 769; symbolic ones rose from 152 to 380 and, for loads of any value, from 540 to 1029. Routines with
inner notes rose from 40 to 210. The fight portraits were rendered and described again: both fighters share
pictures of a laced shirt that is cut open step by step. What stayed numeric, and why, is in
commentary/progress.md. Source, reading copy and review.json were regenerated; the build is byte-identical
and the naming check is clean. `editorial_audit` is still pending.

## Questions for redirect

1. Can bounded play show that 3:95E5 is never executed, for example on a ladder with pirate variant 4 or 5?
2. Does losing or winning the Hook fight return $78 in ScreenResult (write at 2:A2E9), and how does the
   main loop react to it?
3. Is the carry path at 6:8615 ever taken by a pitch envelope in the game's songs or effects?
4. Does anything set $03D2 (ShoveActive)? Static search finds only clears.
5. What do the creatures of types $27/$28, $45/$46 and $47/$48 look like in their stages? This would settle
   their names.
6. What is the purpose of the camera sway in the town stages?

None of these affects classification. Details and other leads: commentary/uncertainties.md.
