# Residual bytes: compact rejection review (round 1)

Checkpoint pass-001, PRG banks [0,1,2,3]. Addresses are CPU; file offset = CPU - $8000 + 16.
Static facts come from `survey.py` (output `survey.txt`). Runtime facts come from the logs in this directory.

## The rule used for all six places
1. **Data** if reading the bytes as code would have to run into bytes already proven to be data. That excludes code whatever the bytes mean.
2. **Code** if there is structure beyond the opcode: more than one instruction that agrees with known routines, variables or contracts, a caller, or a dispatch entry.
3. Otherwise **unknown**. evidence-policy.md names this case: an unreferenced return opcode "lacks sufficient structure on its own".

| Place | Bytes | Rule | Result |
|---|---|---|---|
| $B078-$B079 | 01 FF | 1: ORA ($FF,X), then the referenced tables at $B07A | data stands |
| $B3CC-$B3D1 | 00 x6 | 1: three system calls 0, then the pointers at $B3D2 | data stands |
| $E110-$E111 | AA A3 | 1: TAX, then $A3 takes its operand from the table at $E112 | data stands |
| $B1E3 | 60 | 3 | **return to unknown** |
| $E383 | 60 | 3 | stays unknown |

## $E383 (file 25491)
- Claim tested: one-byte code (orphan RTS), or one-byte data.
- Bounds are exact: ArrowPalette is read with X = 0-2 (CPX #3 at $E37B) and MoveDuckToExit starts at $E384 (called from $E2B4).
- No reference exists: no operand, word, reversed word or address-1 word names it. The only indexed base within reach is $E380, which would need X = 3.
- For code: $60 is a complete one-instruction routine, and only 30 of 16271 classified PRG data and text bytes are $60. A fourth palette color is unlikely, because every palette in the ROM stays at or below $3B, and tables with a counted loop are normally exactly as long as the loop.
- Against treating that as proof: all of it is one fact, the value of the byte. The low share of $60 only argues against a random data byte. It does not show a routine.
- Competing reading: leftover data. The ROM has such leftovers: the ten bytes in the three data places above, and an unused 27th entry in LowerCaseTileTable. This byte touches a table.
- Result: code is the likelier guess, but nothing independent supports it. It stays unknown.

## $B1E3 (file 12787)
- Claim tested: the code classification at confidence 0.8, kept so far for its position between proven routines.
- For code: it follows the tail JMP of WheelFrameRotate and no table touches it, so the leftover-table reading is weaker than at $E383. An edit from `jsr WheelGameFrame / rts` to `jmp` would leave exactly this byte. Both endings are common (45 jsr+rts, 34 jsr+jmp).
- Against: position between routines only bounds the byte; it says nothing about its kind. The edit story predicts the value we already used. The other 33 jsr+jmp endings, including the twin routine at $B1D7, have no unreferenced RTS after them. The other five RTS bytes that follow a JMP are all branch targets.
- $B078-$B079 also follows a tail JMP and is data, so that position does not imply code.
- Result: same basis as $E383, so the same outcome. Its case is somewhat stronger, but not different in kind.

## Runtime check
Short traces covered each neighbor in use (`windows.txt`). $E380-$E382 were read and $E383 was not. $B1DD-$B1E2 ran and $B1E3 was not touched. $B078-$B079 and $E110-$E111 were not read. $B3CC was read four times: these are the CPU's dummy reads after the RTS at $B3CB (four calls), not data use. These windows are samples and do not prove absence.

## If the coordinator disagrees
The defensible alternatives are both unknown or both code. One of each is not consistent. Calling both code would mean accepting the value of a single unreferenced RTS as enough, which the policy excludes.

## What would reopen this
A reference, an earlier or sibling build of the same source, or another independent structural constraint. No useful further test on this ROM is known: references in every simple encoding were searched, and runtime can only show the absence of a reader.
