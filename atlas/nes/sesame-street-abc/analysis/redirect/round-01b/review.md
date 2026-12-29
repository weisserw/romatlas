# $E383 and $B1E3 against the sibling build (round 1, part b)

Continues ../round-01/review.md (part a, unchanged). Banks [0,1,2,3]; file offset = CPU - $8000 + 16.
A is input/game.nes. S is the ABC half of `Sesame Street 123 - ABC.nes` (sha256 4075bbb9...), PRG $08000-$0FFFF, same CPU addresses.
The sibling files were only read in place. Scripts take the ROM folder as argument; output is in `survey.txt`.

## Decision
Both bytes are **unknown**. For $B1E3 this keeps the part a proposal (code 0.8 to unknown). For $E383 nothing changes.
Code is the likelier guess for both. The sibling removes several other explanations, but nothing in it separates `rts` from a dead data byte.

## What the sibling shows
1. S is a relinked and lightly edited build. 528 of 576 longer regions recur with only ROM operands changed. Modules moved by different amounts (-730 to +1012), and one group of piece records now follows the piece code.
2. Both bytes persist: $E383 is at $E0AD (file 0xE0BD) and $B1E3 is at $B200 (file 0xB210). Their neighbors persist too. They are therefore not address halves, and leftover linker bytes are very unlikely.
3. **No reference in any form was found (new test).** An address must change when its target moves. 32004 of 32768 bytes align and 1044 differ. 1012 of those are relocated addresses with a known target. The other 32 are CHR bank numbers (+8), text or cursor positions, or operands of code that was itself rewritten. The nearest targets are $E380 and $E384, and $B1E4. None is $E383 or $B1E3, or the byte before. Split immediates were also searched in the parts that do not align: none.
4. Dead code and dead data both persist. All eleven routines without a caller are in S, still without one. $B078 (01 FF) and $B3CC (six 00) are there as well. Persistence therefore says "kept in the source", not "code".

## Discriminating tests
| Test | Result | Bearing |
|---|---|---|
| Is the byte used in S? | No branch, operand, word or split pointer | None |
| Was a neighbor edited so that the byte's origin shows? | No. NmiArrowPalette, MoveDuckToExit, WheelFrameRotate and WaitForWheelSelection differ only in operands | The `jsr/rts` to `jmp` story for $B1E3 stays untested |
| Is the palette longer in S? | No. Three colors, CPX #3, then $60 | A fourth color is not supported |
| Same shape elsewhere: unreferenced RTS after JMP | 41 JMP+RTS pairs in all builds (some are copies). Only $B1E3 and its copy have no reference | No habit of leaving such an RTS behind |
| Same shape elsewhere: $60 after a counted table | Only $E383 and its copy | No second example |
| $60 directly after a finished routine, role known | `123` at $A2CF, also in the sibling's 123 half. It is **data**: the first byte of a record, set up by a split pointer at $A29F and read at $EB11 | Position plus value does not prove code. 123 shares sound tables with this game, so the comparison is relevant |

The $A2CF case has a consumer. Item 3 rules out the same explanation for our two bytes, so it is a warning about the inference, not a model for them.

## Each byte
**$E383.** Claim needed: a one-instruction routine, or one byte of data.
- Constraints: exact bounds on both sides, kept in the source, no reference.
- For code: the value. $60 is rare in this ROM's data (30 of 16271 bytes) and is a complete instruction.
- Strongest competitor: a dead constant after a three-byte table. This program does keep dead constants before tables.
- The first three constraints fit both readings equally. Only the value favors code.

**$B1E3.** Same claim and same constraints.
- For code: the value, and a plausible edit that would leave it behind.
- Strongest competitor: a dead constant after a tail JMP. $B078-$B079 is exactly that, in both builds.
- The edit story predicts only the value already counted, and no build shows the earlier form.

Two bytes with the same value do make chance data less likely than one would. That is still the opcode value counted twice. evidence-policy.md says an unreferenced return opcode lacks sufficient structure on its own, and the sibling adds no structure to it.
Generic data is not justified either: neither byte looks like non-instruction content.

## The other weak places
- $B078-$B079 and $B3CC-$B3D1: persist, still data. The part a argument (as code they run into proven tables) holds in S too.
- $E110-$E111 (AA A3): absent from S. There the wheel-menu nametable follows piece record 13 directly, and CellEdgeOffsets follows the last bath frame. So the pair belongs to neither neighbor, and the label PieceRecordTrailer is wrong. It is still data by the overlap argument. Why it is in A is unknown.
- The eleven routines without a caller: no caller in S. LoadRandomWordUnused has its word-list constant updated (#$37 to #$80) like the live ChooseRandomWord, so it was still assembled as code.
- FF 83 inside PieceEditFrame of S is not a comparable leftover. It lies at $DFFE-$DFFF, a branch skips it, and $80 + bank number ends every other 8 KiB of the compilation. It is a bank stamp.

## What would settle it
Source or a listing, or a build in which one of the bytes is used or one neighbor has its earlier form. Countdown shares no program code with this game. The local files hold no further concrete test.
