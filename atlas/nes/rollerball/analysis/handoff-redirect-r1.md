# Handoff: redirect, round 1

Input: pass-002, 163856/163856 bytes, unknown complement empty. Maps, state, commentary and toolkit were not changed. Evidence: analysis/redirect/r1/, summary in analysis/investigation.md.

## Proposals: map evidence text (kind and bounds stay)
| File range | Bank:CPU | Current | Proposed | Evidence |
|---|---|---|---|---|
| 0x10A6+14 | 0:9096 | Y[7],X[7] | X[7] then Y[7] | 0:9070 LDY $909D,X; 0:9073 LDA $9096,X, TAX |
| 0x1AA12+76, 0x16A12+76 | 6:AA02 and copy 5:AA02 | bottom[38], top[38] | top[38], bottom[38] | 6:A8CE stores to the first row, 6:A8D4 to the second |
| 0x4B4C+5 | 1:8B3C | grammar only | reader 1:8B26 | LDA #$3C, LDX #$8B, stored to $A4/$A5 |
| 0x8929+5 | 2:8919 | grammar only | reader 2:8904 | LDA #$19, LDX #$89, stored to $A4/$A5 |
| 0x1A941+1, 0x16941+1 | 6:A931 and copy | coherent routine | single DEX, code by position only | no caller; falls into 6:A932 |
| 0x1F0CD+1 | 7:F0BD | coherent routine | single RTS, code by position only | follows an RTS, before $FF fill |

The last two rows are the only kinds in doubt. The disassembly phase should decide whether to keep Code.

## Proposals: commentary
1. bank0_sky.asm, PickTargetLetter (0:83A2): a random 7 becomes frameCounter & 7, or 1 if that is 7 too. The comment says 0 or 1.
2. Bank 4 collision map and parameter map, row 3, columns 4-7 and 24-27: tile $F0 is taken as a conditional tile with index $F0. A ball there jumps to 4:A5C8 and crashes.
3. 7:E45A and effects $14, $15, $1E: notes past the table end read InitSound code as periods.
4. 4:924D: the left repair timer starts at 0, so its first second lasts 256 frames. The right one keeps its old value.
5. $057F: no effect or song uses duration $1F, so the value has no effect.
6. Effects $19 and $1A share headers with $1B/$1D/$2C and $18/$1C. Only six of the eight have unused sound data.
7. Bank 5: its reset stub could run only if a board powers on with it at $C000.

## Closure review
| Claim | Decisive evidence | What it rules out | Status |
|---|---|---|---|
| Bank 5 is never selected | every $DFE0 call and $FFF9 write listed | selection by classified code; not odd power-on states | closed |
| $057F matters | write list, stream model | any effect on the shipped sounds | closed, no |
| Eight effects are requested | constants and three closed tables | requests from classified code | closed, not found |
| 13 routines have a caller | direct, indirect, stack and raw pointer search | callers in classified code; not unreachability | unresolved |
| Unread data has a reader | operand, immediate and pointer search | ordinary readers | unresolved, data still supported |
| The $F0 cells can be hit in play | crash with a patched position; five shots at full speed missed | nothing beyond those shots; 3 pixels per step argues against it | unresolved |

The strongest competing reading for the caller-less code is leftover development code. The ROM alone cannot confirm that.

## Milestones
Reached with RAM patches: SKY HIGH, lock, multiball, ball collision, extra ball, return to the remaining ball, ball saver, kickback, full staff roll with THANK YOU. None was reached by normal input alone.

## Next
A short disassembly pass for the evidence text and a commentary pass for the seven notes are justified. No lead promises new classified bytes. The editorial audit is still pending.
