# Structural decisions at pass-002b

These are the accepted static interpretations from redirect 001 and independent disassembly review. Ranges are half-open hexadecimal file offsets including the header. Brackets give representative 8 KiB PRG pages from $8000 upward, with RAM bank zero at $6000 and no high RAM slots. Execution of the proposed paths remains a separate question. See [redirect 002](../redirect/002/handoff.md) for subsequent checks.

## R1-gallery

- 1a9d9-1a9dc [13,3,14,15] $89c9
- 1aa2f-1aa32 [13,3,14,15] $8a1f
- 1aa5b-1aa5e [13,3,14,15] $8a4b

SlotTimer receives cycling 1,2 from $06de starting at 2. Three origins read via same Y. 68 60 58 and 50 48 40 form parallel limits separated by $18, with 5c 4c 3c gating vertical direction. Cell 0 inclusion by layout, no selection claim.

Three CMP origins and consistent spacing. Carry exhaustive BCS/BCC leaves no fallthrough into $1AA2F. Split region 1052 there, preserve BMI destination $1AA32 and later RTS. No saved fetch conflict.

## R1-timer

- 1aac6-1aac9 [13,3,14,15] $8ab6

Nonzero DEC branch from $1aabe targets JMP $86c8, Frame & 15 gated JSR $a33c then RTS. Same JSR $86c8 at $1aa66 vicinity.

DEC branches +6 to the JMP. $1AA66 also calls its periodic $86C8 target. Expiry starts animation $22.

## R1-steer

- 00887-008d7 [0,1,14,15] $8877

PitchIndex initialized to 80. Guarded increment after read and decrement before read cover 0..79. All 80 values exceed 1+(index&1) and cap X at 9. Four-byte pattern starts immediately after RTS. $03 $09 $07 $08 ... unofficial shifts of indirect and ZP then PHP, repeated stack imbalance, no local RTS contract.

$56 initialized to 80, before/after guards and indexed loads at $713/$7C4 fit all 80 limits. Mode 3 mission 4 is possible but Sequence 0..3 fails 7/8 gate, mission 1 dispatch returns. Transfers alone do not outweigh the read contract and incompatible stack behavior.

## R1-wrapper

- 1c368-1c374 [0,1,14,15] $c358

Same 12-byte Y=$90 save/JSR/pop/RTS skeleton as both neighbors. Callee matches anomalous mode 3 jumps.

Exact flanking 12-byte bank wrappers and paired save/restore contract. No propagation through $8877.

## R1-area

- 0778e-0779e [13,3,14,15] $b77e

Two DEC $0438,X then compare $4e matches $7673. BNE to $b73a RTS, JMP $b58e clears $03c0,X and returns.

Double Y decrement and $4E comparison match $7673. Both exits checked at physical $774A and $759E.

## R1-brief

- 149a7-149b3 [10,1,14,15] $8997
- 1530d-1530f [10,1,14,15] $92fd

Mission*2 and adjacent Y reads yield six pointers including shared $8bfc. The $92fd word gives $9504 to SourceLo/Hi.

Mission doubled and two reads plus carry addition recover six stream bases including shared $8BFC. $92FD/FE load $9504 independently.

## R1-rate

- 15482-1549f [10,1,14,15] $9472

LDA $cc,Y CMP 8 branches to $9484 complementing $ca,Y then jumping to $94cc RTS. Else complements $00 and sets X=1 before JMP $948f. Existing X=$ff entry permits decrement, X=1 permits increment after INX.

Compare 8, opposite complements and X=1 agree with the $948F INX direction fork and $94CC exit.

## R1-queue

- 1d92a-1d933 [4,1,14,15] $d91a

STX $04, JSR $d90a, recover $04 then BNE $d92e into STA $02, else fall into normal TAY path. $d90a consumes A, preserves $04 through mapper helpers and stages queue.

$04 survives primary enqueue and bank restore. BNE joins STA $02 after header setup. Require restored page 4 for second lookup.

## R1-sound

- 1625c-16264 [11,12,14,15] $824c

LDA #0 STA $0749 JMP $8263. Noise gate compares same field against $50. Preceding path clears adjacent $074c with identical tail.

Clear $0749 beside analogous $074C path, same $8263 continuation and field checked in noise processing.

## R1-pitchmisc

- 00f9c-00fa2 [0,1,14,15] $8f8c
- 01dc0-01dc2 [0,1,14,15] $9db0

First indexed by $ae, increment wraps 4 to 1. df 1f 93 db 1f d3 paired triples, end before JSR. Exact usage of last cells open. Second indexed by Y=0,1 matched to windows $a8..b7 and $48..57.

Paired display triples with base read and two spawn centers at $B0 and $50. No six-value domain assertion.

## R1-encounter

- 042d6-042dc [2,3,14,15] $82c6
- 05481-05485 [2,3,14,15] $9471
- 05710-05714 [2,3,14,15] $9700
- 05a1d-05a21 [2,3,14,15] $9a0d
- 05f5c-05f5e [2,3,14,15] $9f4c
- 05fa2-05fa4 [2,3,14,15] $9f92

Predecrement from 2 indexes mask and two target arrays. X=12..15 loop sets Y positions. ADC $9700,Y uses $69 latch. Sequence threshold 13 selects paired PathStep values. Last two loops descend Y=1,0 for SplitOffset.

Confirmed indexed mask, position, threshold and paired split reads. Keep $9700 quartet generic given uncertain latch range.

## R1-visual

- 072ec-072ee [13,3,14,15] $b2dc
- 11f5d-11f5f [8,3,14,15] $9f4d
- 1588e-15890 [10,1,14,15] $987e
- 15a36-15a39 [10,1,14,15] $9a26
- 15f87-15f8b [10,5,14,15] $9f77
- 1c6e8-1c6ec [0,1,14,15] $c6d8
- 1e31e-1e320 [0,1,14,15] $e30e
- 1e4ad-1e4af [0,1,14,15] $e49d
- 1ffa3-1ffa5 [0,1,14,15] $ff93

AreaMode &1, bit3 shifted by 3, BriefLatchB wrap threshold pair, PathStep pacing, four DisplayBank writes, PlayLatchC toggled bit indexing paired queue values, FlightFlags display and menu selectors. $ff92,X zero exits first so 1,2 select 00,04 after RTS.

Confirmed nine bounded groups and queue X=1,2 relative to $FF92. PathStep can wrap at 4 as well as 3. $9A26 group ends at independent $9A29 entry, no blanket index limit.

## R1-audio

- 160ad-160b3 [11,12,14,15] $809d
- 16238-16239 [11,12,14,15] $8228
- 16cd3-16cd4 [11,12,14,15] $8cc3

A-$55 reads at $809d and $80a0 into paired limits. Two FF bytes each exactly between LDX $07ca RTS and separate new routine. Unofficial ISC abs,X would consume next established entry and mutate unrelated memory.

Two indexed audio limit groups. FF twins after LDX $07CA and RTS cannot form ISC without consuming next routine bytes. Generic data.

## R1-skip

- 16471-16472 [11,12,14,15] $8461
- 16537-16539 [11,12,14,15] $8527

INY at $8461 directly before LDA ($ed),Y and paired INYs leading into $8529 INY JMP $8440. Same preincrement/read contract as $8440 and neighboring argument decoders.

First preincrement mirrors $8440 before stream read. Consecutive skips rejoin the shared $8529 command and then $8440 for totals 4,3,2. No earlier selector asserted.

## R1-returns

- 00267-00268 [0,1,14,15] $8257
- 00273-00274 [0,1,14,15] $8263
- 005e6-005e7 [0,1,14,15] $85d6
- 007ae-007af [0,1,14,15] $879e
- 0084d-0084e [0,1,14,15] $883d
- 061c0-061c1 [13,3,14,15] $a1b0
- 0685d-0685e [13,3,14,15] $a84d
- 149b3-149b4 [10,1,14,15] $89a3
- 1a94b-1a94c [13,3,14,15] $893b
- 1acfb-1acfc [13,3,14,15] $8ceb
- 1b372-1b373 [13,3,14,15] $9362
- 1d082-1d083 [0,1,14,15] $d072

See handoff on matched positions after 6-word tables, slot loops and JMP tails. No broad assumption of entry or execution.

Verified retained return pattern by cohort and local bounds including connected correction at $D50. See handoff for limitations.
