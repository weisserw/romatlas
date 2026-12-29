# Round 1 commentary handoff

- Input: maps/pass-001.json and handoffs/round-01-disassembly.md. Output: commentary/source, in 14 assembly modules plus includes.
- Scope: all source classified in pass-001 (891 regions: 477 code, 395 data, 9 image, 6 text, 3 padding, 1 unknown).

## Readability
- 698 global and 588 branch labels are named by role. RAM fields, constants, hardware registers and the BRK system calls also have names. Shared scratch bytes have one name per use (ram.inc).
- Every routine and table has a comment. Voice tracks are covered by the comment of their song.
- review.json: 891 of 891 regions and 534 of 534 units reviewed. editorial_audit is still pending.
- Limits: music notes were reviewed for format and use, not checked by ear. No game run was made in this phase, so statements about behavior come from the code and the round 1 evidence.

## Verification
- Fresh byte-identical rebuild after the last edit: ../round-01-commentary-verification.json.
- ROM, map, commentary/before and the frozen baseline are unchanged. The toolkit's address-name check reports nothing.
- commentary/reading-after.asm was refreshed.

## Gaps
- File 25491 (CPU $E383, $60) is unknown and not classified (L-001, blocked).
- $B1E3, $B078-$B079, $B3CC-$B3D1 and $E110-$E111 have no known consumer (L-004).
- The purpose of the delay at $AF61 is unknown. Eleven routines have no caller; their names end in Unused.
- Pieces 14 (seal) and 18 (Twiddlebug) are identified from their pictures only.

## For redirect
- L-002: misleading map names, for example WideGlyphBitmap and GoalMinimumDistance. No byte ranges change.
- L-003: two statements in gameplay.md about wheel speed and the five-miss hint.
- L-005, L-006: two table overruns and a probable original bug in the goal placement. Optional checks.

## Tools
- Edit commentary/annotations, not commentary/source. Then run ../tools/srcgen.py build, ../tools/review.py, `commentary.py read` and `commentary.py verify`. The build stops if source/ was edited by hand.
- ../tools/musicnotes.py generated the music annotations. ../tools/review.py counts prints the totals above.
- More detail: ../../commentary/uncertainties.md.
