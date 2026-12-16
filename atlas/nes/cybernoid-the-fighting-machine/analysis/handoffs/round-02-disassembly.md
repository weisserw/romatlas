# Round 2 disassembly handoff (pass-002)

## Scope
- One disassembly pass. Input was checkpoint pass-001; analysis/state.json was restored with map.load
  (sha256 4add4452..., identical to pass-001). Existing classifications were preserved. The baseline
  already existed.
- Applied ready lead L005 and reviewed ready lead L001.
- No gameplay this pass. No unknown ranges remain, and the round-1 and redirect scenarios
  (analysis/scenarios.json, S1-S14) were reused, so further play would not yield a substantial gain.

## Checkpoint and verification
- Checkpoint pass-002: map maps/pass-002.json (sha256 7f2a4df6...), source generated/pass-002,
  report analysis/pass-002-verification.json.
- `byte_identical: true`, `ok: true`. map.validate ok.
- analysis/state.json and maps/current.json were saved and exported; they are identical, sha256 7f2a4df6....
- The server has been shut down and scratch removed.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

T is the whole iNES file: 16 + 32768 PRG + 32768 CHR = 65552 bytes. Execution coverage and commentary
review are separate metrics.

| Area | Code Observed | Code Static | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| Header 0x0000-0x000F | 0 | 0 | 16 | 0 | 0 | 0 |
| PRG bank 0 $8000-$9FFF | 5158 | 2985 | 49 | 0 | 0 | 0 |
| PRG bank 1 $A000-$BFFF | 3494 | 3317 | 1381 | 0 | 0 | 0 |
| PRG bank 2 $C000-$DFFF | 0 | 0 | 8192 | 0 | 0 | 0 |
| PRG bank 3 $E000-$FFFF | 1540 | 1826 | 4763 | 63 | 0 | 0 |
| CHR banks 0-3 | 0 | 0 | 0 | 0 | 32768 | 0 |

Changes from pass-001:
- Bank 0: +4 Code Static, -4 Unknown.
- Bank 3: +14 Code Static, -12 Data, -2 Unknown.

## Lead outcomes

### L005: verified and applied
I rechecked the bytes at file 0x72B7: `a2 13 20 94 b7 60 a2 14 20 94 b7 60`.
- **Consumer contract.** PrintString ($B794) does `lda TextPtrLo,x / sta $A0 / lda TextPtrHi,x / sta $A1` and
  then streams the string to the PPU.
- **The two strings.** Entry 19 is $F3E8 "MUSIC" and entry 20 is $F3F0 "SOUND EFFECTS". Both are at PPU
  $21A2 and both are $FF-terminated.
- **No other selector.** Every other `jsr $B794` site selects 0-18.
- **Boundaries.** The gap is exact: it starts after the rts at $F2A6 and ends at table $F2B3, which is
  referenced by `lda $F2B3,y`.

Map changes:
- Region id 452 (Data, 0x72B7 length 12) was re-annotated as Code/Static 0x72B7+6 ($F2A7).
- New region id 497 is Code/Static 0x72BD+6 ($F2AD).
- Both have confidence 0.85 and prg_banks [0,1,2,3].
- I added no map labels, to avoid clashing with commentary names. The region comments carry the
  suggested names PrintMusicLabel and PrintSoundEffectsLabel.

No caller is known. The routines are not Observed and I do not claim they are dead.

### L001: accepted in full, as Code/Static rts with confidence 0.6
New regions: id 498 at 0x12F0+3 ($92E0-$92E2), id 499 at 0x1E98+1 ($9E88) and id 500 at 0x7C2E+2
($FC1E-$FC1F).

## L001 review
- **Candidate claim.** Each byte is a standalone 6502 `rts` in fixed PRG, a structural role only. I
  make no claim about reachability or Observed status, and I do not claim the bytes are dead.
- **What I re-verified.** I decoded all classified code regions:
  - There are 14 instances of an rts directly after an rts or jmp. All 14 are branch targets, and none
    is followed by more than one extra rts (at most 2 consecutive).
  - I accept the redirect's checks for references, indexed consumers and word scans
    (analysis/redirect/r01-a01/evidence.json); they were not repeated.
- **What the prior rejection rules out.** The policy line on unreferenced return opcodes rules out a
  claim that rests only on the decode. This claim instead rests on these constraints together:
  1. There is no data consumer of any kind.
  2. All six bytes are exactly the rts opcode, and they occur at three separate sites, each at an
     instruction boundary right after an unconditional terminator and ending exactly at an
     established routine entry.
  3. The program has a house habit of separate standalone rts return points after a terminator.
  4. There is no $60 fill convention (the only padding is $00), and $92E3/$9E89 are not alignment
     targets, so this is not assembler alignment fill.
- **Competing interpretations.**
  - *Deliberate "RTS safety filler".* This is itself an instruction role (guard returns), so it does not
    compete on the code-versus-data question.
  - *A non-code reading: remnant data or fill that happens to be $60.* It would need a value equal to the
    rts opcode at all six bytes, appearing only directly after terminators, with no reader, alignment or
    fill convention. I judge this materially less likely.
- **Why I did not take the redirect's split option.** Its criterion was "1-2 bytes like the idiom".
  Counting consecutive rts, however, $FC1D-$FC1F is a run of 3, the same length as the 3 rts at
  $92E0-$92E2, so the idiom shape does not separate the sites. Only $9E88 matches the referenced idiom
  shape exactly.
- **Residual weakness.** There is still no caller or branch evidence, and the idiom instances are
  referenced while these bytes are not. Confidence is therefore 0.6, not 0.9.
- **What would reopen it.** Any data reader of these bytes, or a contrary convention elsewhere, should
  reopen the decision.

### L006 and L007: no map change; notes for commentary
- **L006.** $D418-$D46C is the body of room placement list 32. The list starts at $D416 (RoomPtr index 32)
  and ends with `00 00 00` at $D46A-$D46C. The region split at $D418 is an artefact of sound command $63's
  `sta $D418`. Correct the commentary note "not matched to any pointer". $FFB7-$FFBA stays generic data
  with no consumer.
- **L007.**
  - $0730 has only two writers, both storing 0. With $0730=1 set artificially, the path
    $831F → $832D → QuitToTitle $B988 → Reset was observed; it has not been reached naturally.
  - Rooms 16, 40, 75 and 76 share placement list $D658, so they are level-end rooms.
  - The level-end advance mechanism is unresolved (semantics only).
- **Commentary tasks.** These are needed because the generated source now differs from
  commentary/source in the 5 changed regions:
  - Replace the "UnusedSoundMenuCode" Data block with two code routines.
  - Replace the three "Unknown" `.incbin` blocks with rts code, plus notes that no caller is known.

## Unresolved
None for classification. Semantics questions remain open (no byte impact):
- the level-end advance (S14);
- the meaning of $FFB7-$FFBA;
- the L002/L003 table formats;
- observation of BankCargo $B419 (a reachability question only).

## Deferred
- Gameplay: no new milestones were attempted this pass. Scenario coverage is unchanged
  (analysis/scenarios.json).
- Commentary refresh for the pass-002 map.

## Toolkit
I found no new toolkit issues this pass. One usage note: `map.annotate` regions accept only id,
offset, length, kind, provenance, confidence, label, comment, evidence and views; I put the role text in
`comment`. This is documented behaviour, not a bug. Existing entries TK-001 to TK-003 are unchanged in
analysis/toolkit-issues.md.

## Status
Whole-ROM structural classification is complete: 0 unknown bytes. Commentary must be updated for the 5
changed regions. Full hardware/game compatibility is not claimed.
