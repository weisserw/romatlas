# Round 1 redirect handoff (attempt r01-a01)

**Status:** two ready leads (L005, L001). Recommendation: run another disassembly pass, then commentary and redirect.

**Input checkpoint:** pass-001. Classification is unchanged at 65546/65552, with 6 bytes unknown. The map
and state were not modified: the sha256 of `analysis/state.json` and `maps/current.json` was checked after
the session. The server ran against a scratch copy of the state and has been shut down, and the scratch
files were deleted.

**Evidence:** `analysis/redirect/r01-a01/evidence.json` holds the unknown-complement ledger, the static
checks and the runtime recipes. The scripts are in `analysis/redirect/r01-a01/` and the selected frames are
in `traces/redirect-r01-a01/`.

## Scope
- All leads L001-L007.
- A static scan of all 7931 classified code instructions for references, indexed consumers and the
  "rts directly after rts/jmp" idiom (`l001_scan.py`).
- RAM writer scan for $0730 (`ram_writers.py`).
- TextPtr string decode and room placement-list extents.
- Bounded runtime tests: S10 (difficulty), S11 (cargo bonus), S12 (music toggle), the $0730 path and the
  level-end rooms.

## Ready leads

### L005 (high priority): reclassify $F2A7-$F2B2 (file 0x72B7-0x72C2) from Data to Static Code
Fixed PRG bank 3, `prg_banks [0,1,2,3]`.
- **Routines:**
  - `$F2A7 ldx #$13; jsr PrintString ($B794); rts`
  - `$F2AD ldx #$14; jsr PrintString; rts`
- **Exact gap.** The 12 bytes sit between the rts at $F2A6 and the referenced table `DiffUnusedParam` at
  $F2B3, and they end in an rts on both sides.
- **Operand contract.** PrintString takes the string index in X. TextPtrLo/Hi ($BA2B/$BA40) has 21
  entries, but code only uses 0-8, 9-11, 12-17 and 18.
- **Only consumers of entries 19 and 20.** Entry 19 is `$F3E8` = PPU $21A2 "MUSIC" and entry 20 is
  `$F3F0` = PPU $21A2 "SOUND EFFECTS". Both are complete $FF-terminated strings at the same screen
  position, so they form a toggle label. These two routines are the only selectors of entries 19/20.
- **No references.** There are no word or branch references and no indexed reads into the range.
- **Reachability: none known.** Pause + A toggles `MusicToggle` without printing either label (S12).
  Do not call the bytes dead.
- **Recipe:**
  1. Split the data region at 0x72B7, length 12.
  2. Annotate Code/Static at 0x72B7-0x72BC (e.g. `PrintMusicLabel`) and 0x72BD-0x72C2 (e.g.
     `PrintSoundEffectsLabel`).
  3. Regenerate and verify that the output is byte-identical.
  4. In commentary, note that TextPtr 19/20 are used only here.
- **Expected effect:** 12 bytes move from Data to Code Static. The classified total does not change.

### L001 (medium priority): 6 unknown bytes $92E0-$92E2, $9E88, $FC1E-$FC1F as Static Code
These are file 0x12F0+3, 0x1E98 and 0x7C2E+2, one 1-byte `rts` each. Bank context is fixed, `[0,1,2,3]`.

Constraints considered together:
1. **No data consumer.** There are no absolute, branch or word references. The only indexed bases that come
   near are `$FB69,y`, `$FB82,y` and `$F1F1,y`, and their Y values are small, so they cannot reach these
   bytes.
2. **Exact boundaries.** Each gap starts at an instruction boundary right after an unconditional
   terminator: `jmp` at $92DD, `rts` at $9E87 and `rts` at $FC1D. Each ends exactly at an established
   routine entry: DrawRoomStep, InitRoom and UpdateShotSfx.
3. **House idiom.** The program places standalone `rts` instructions directly after `rts`/`jmp` as
   separately labelled shared return points. This happens 14 times in classified code: $9388, $94A4,
   $9750, $9817, $9B8D, $A6E3, $A837, $AA2E, $ACC1, $B14F, $B698, $B7CA, $F663 and $FC4D. All 14 are
   branch targets.
4. **No fill convention for $60.**
   - These are the only non-table gaps in about 18 KB of code.
   - The ROM's only padding ($FFBB-$FFF9) is $00.
   - $92E3 and $9E89 are unaligned, so alignment fill is excluded for those two.

Status:
- **Proposal:** orphan return stubs, i.e. code whose labels or branches were removed. Reachability is
  unresolved.
- **Recipe:** annotate Code/Static per byte, citing the constraints above, then regenerate and verify.
- **Expected effect:** 6 bytes move from Unknown to Code. ROM classification becomes 65552/65552 (100%).
- **Caveat:** review may reject it (see below). If it does, keep the 6 bytes Unknown as the terminal
  residual with this review.

## Compact rejection review (L001, for coordinator inspection)
- **Candidate claim.** Each of the 6 bytes is a 1-byte 6502 `rts` instruction (Code/Static) in fixed
  PRG. No reachability is claimed.
- **Decisive prior evidence.**
  - Round 1 left the bytes Unknown with the note "unreferenced RTS, code vs fill ambiguous".
  - Policy: "An unreferenced return opcode... lacks sufficient structure on its own."
- **What that actually rules out.** A claim resting only on the bytes decoding as rts. It does not rule out
  a claim that combines the four constraints above, which are independent of the decode.
- **Strongest competing interpretation.** Deliberate $60 "safety" filler: data/padding with no
  instruction role.
  - Against it: there is no fill precedent, the ROM's padding byte is $00, there is no alignment for 2 of
    the 3 gaps, and there is no consumer.
  - For it: a three-byte run at $92E0 is longer than any observed idiom instance (at most 2 consecutive
    rts).
- **Residual weakness.** No caller or branch evidence exists for any of the six bytes. The code reading is
  inferred from the program's style, not demonstrated.
- **Disposition.** A supported but moderate proposal, sent to independent disassembly review. A split
  decision is acceptable: accept $9E88 and $FC1E-$FC1F, which are 1-2 bytes like the idiom, and keep
  $92E0-$92E2 Unknown. If the whole proposal is rejected, the residual is terminal: no further static or
  runtime test can discriminate filler from orphan stubs, because no data reader exists to observe.

## Other findings (no classification change)
- **L006**
  - $D418-$D46C is resolved. It is the body of room placement list index 32 (room 33). The list starts at
    $D416 (RoomPtr) and ends with `00 00 00` at $D46A-$D46C; list 33 starts at $D46D.
  - The region split at $D418 is an artefact of sound command $63's `sta $D418`. The commentary note
    "not matched to any pointer" should be corrected in a commentary-only fix.
  - $FFB7-$FFBA has no consumer and stays generic data. This part is not actionable.
- **L007**
  - $0730 has only two writers, both storing 0. In an artificial test, writing $0730=1 produced this
    path within one frame: $831F → $8324 (Start not held) → $832D → `jsr QuitToTitle` $B988 → Reset.
    That path was observed in an artificial state, not reached naturally.
  - RoomPtr indices 15, 39, 74 and 75 (rooms 16, 40, 75 and 76) share placement list $D658, so all four
    are level-end rooms.
  - RoomExitDir gives room 16 = up and room 40 = 0. Rooms 75 and 76 read $3B/$54 from the following
    table, so they have no valid exit.
  - After a warp, none of these rooms advanced in 900 idle frames or during 240-frame holds of A or any
    direction. The advance mechanism is unresolved; this is semantics only.
- **L004 / gameplay**
  - S11 visited (artificial): with cargo ≥ 5, rooms 16 and 40 run DrawLevelBonus and show "VERY GOOD YOU
    HAVE EARNED AN ADDITIONAL CREDIT".
  - S12: the sound option is pause + A, which toggles MusicToggle; there is no menu.
  - S10 visited: Lethal gives a time limit of 0509 versus 0791 on Easy.
  - New entries S13 ($0730) and S14 (level-end exit, attempted) were added to `analysis/scenarios.json`.
- **Tooling note (not a toolkit bug):** in `s12_misc.py` my coverage readout came back empty and is
  superseded by the ControlFlow trace. No new toolkit issues.

## Deferred avenues
- **L002/L003 formats.** These bytes are already classified Data, so recovering the formats gives no
  classification gain; it is a commentary nicety. The room-list format is confirmed as 2-byte placements
  ending in `00 00 00`.
- **Level-end room advance (S14).** The missing fact is the natural ship entry position and condition.
  The recipe is to read-watch RoomFlipRequest and RoomExitDir while flying up out of room 16 from its
  natural entry. There are diminishing prospects and no byte impact.
- **BankCargo $B419 observation.** It needs the death-with-cargo route (scen3 plus a CargoDigits patch).
  It is already Static code, so this is a reachability question only.
- **$FFB7-$FFBA meaning.** No consumer exists and no format has been identified.

## Recommendation
Run another disassembly round to apply L005 and to review L001, then commentary (including the
L005/L006/L007 notes), then redirect. If L001 is rejected in review, the 6 bytes become the terminal
residual, covered by the rejection review above.
