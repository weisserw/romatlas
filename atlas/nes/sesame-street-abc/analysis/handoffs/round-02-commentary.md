# Round 2 commentary handoff

- Input: pass-003 and round-02-disassembly.md. Output: commentary/, prepared again from pass-003.
- The complete round 1 commentary is in ../round-2/commentary-round-1/. Only its two game.o files were removed; `verify`-style builds recreate them.
- The map, state, ROM and toolkit were not changed.

## State
- review.json: 891 of 891 regions and 533 of 533 units reviewed, none pending. 840 region records are unchanged, 51 were revised.
- No generated or address-based names, no routine or table without a comment.
- Fresh byte-identical rebuild after the last edit: ../round-02-commentary-verification.json. The reading copy is current.
- Unknown: file 12787 ($B1E3) and file 25491 ($E383), both described in the source.

## Changed in the source
- Required by pass-003: `UnknownByteAfterWheelFrameRotate` (was an RTS), `UnreferencedBytesBeforeCellEdgeOffsets`, and the note at $E383.
- From the round 1 redirect: wheel speed order, hint in every mode, both table overruns seen in play, sampled goal placement, dummy reads at $B3CC.
- Comments that contradicted the code, all from round 1:
  - The wheel menu also starts on Select or Start, and its cursor direction has the opposite sign of the Big Splash menu.
  - What's Missing does bring a replacement letter, a random one.
  - Lower case, not only mixed case, asks for five targets.
  - The first letter arc starts before its peak, not after it.
  - Of the four INC writes at reset, only the one at $FFFF has bit 7 set.
  - Cookie Monster, not Big Bird, uses a short palette.
  - The DMC write enables its IRQ; none occurs because the channel is off.
  - The word list is only nearly alphabetical (NET and PUG are out of order).
- Comments on `...Unused` names now say only that no caller or request was found.
- Renamed: `AnimateLetterFromPole` to `AnimateLetterToSlot`. The map still has the old name (L-009).
- Constant `PIECE_SONG_WRAP` is now used in `RunMachine`.

## Gaps
- See ../../commentary/uncertainties.md. Three behaviors listed there were read from the code and not checked in play.

## For the final audit
- Only `editorial_audit` in commentary/review.json is missing: status `reviewed` and non-empty notes. All other conditions were checked without running `audit`.

## Tools
- ../tools/srcgen.py: labelled Unknown regions, and indentation in comments is kept. ../tools/review.py: new `compare OLD.json`. `review.py` leaves `editorial_audit` alone but marks every commented region reviewed, so rerun it only after real review.
