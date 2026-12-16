# Round 2 redirect handoff (attempt r02-a01)

**Status:** terminal for classification. There are no ready classification leads. The results are
commentary-ready semantic notes plus one optional provenance lead (L008).

**Recommendation:** skip another disassembly round and proceed to final acceptance. Final acceptance should
include a commentary-only update that applies notes C1-C7 below, then the editorial audit and verification.

**Input checkpoint:** pass-002. `analysis/state.json` and `maps/current.json` both have sha256
`7f2a4df6...`, and the checkpoint is byte-identical. ROM classification is 100.00% (65552/65552), with 0
unknown and an empty unknown complement.

**Changes this session:** none to the map, state, source or ROM; the sha256 values were re-checked
afterwards. The server ran on a scratch copy of the state, has been shut down, and the scratch directory
was deleted.

**Evidence:**
- Findings F1-F5: `analysis/redirect/r02-a01/evidence.json`.
- Scripts: `analysis/redirect/r02-a01/*.py`.
- Screenshots: `traces/redirect-r02-a01/*.png` (52 KB).
- Static-code coverage: `analysis/redirect/r02-a01/cov_static_hits.json`.

All runtime results come from artificial RAM warps; none of them establishes natural reachability.

## 1. Classification challenges (focus 1): none found
- **The six conf-0.6 orphan `rts` bytes** ($92E0-$92E2, $9E88, $FC1E-$FC1F) and **PrintMusicLabel /
  PrintSoundEffectsLabel** ($F2A7-$F2B2): no new references, consumers or fetches. Coverage over the
  level-1 and level-3 teleport runs did not reach any of them.
- **The newly understood level-end machinery** only touches bytes that are already classified.
- **Two boundary curiosities, both Data either way** (commentary notes only):
  - `TilePaletteBits` covers 256 bytes, $C5DC-$C6DB. The region is 258 bytes long, and $C6DC-$C6DD
    (`0C 04`) is the width/height header of block id 70. That block's 48 tile bytes alias
    `FormationPtrLo` from $C6DE onwards.
  - Block ids 0, 2, 4, 35, 42, 49, 50, 66, 68, 69, 70, 72 and 73 are never placed by any room list. They
    may still be used by RedrawDestroyedBlock through object-data `BlockRedrawId` values, which were not
    enumerated.
  - Separately, `LevelEndQuadOffset` ($B2A7) indices 1-3 are never read. The trigger test requires
    ShipFootTile == $D0 exactly, so `LevelEndMode-$D0` is always 0.

## 2. Off-by-one, level exit and milestones (focus 2): resolved
- **F1: there is no off-by-one.**
  - The visible room N uses entry N-1 of RoomPtr, RoomObjPtr and RoomExitDir, because the next room is
    pre-drawn into the hidden nametable after each flip.
  - Runtime check: a break at $9300 gave X = RoomNumber = 16, drawing entry 16 (room 17) into the hidden
    nametable while the $D658 layout was visible.
  - InitRoom ($9F1A) reads RoomObjPtr[RoomNumber] before the flip's `inc`.
  - So the level-end rooms are 16, 40, 75 and 76 (entries 15, 39, 74 and 75), and RoomObjPtr entries
    15/39/74/75/76 share header $D922.
  - RoomExitDir for room 16 is entry 15 = 3 (left). The round-1 note "room 16 = up" read entry 14.
- **F3: how a level is left (S14, now visited).**
  - The trigger is block 52 (a teleporter) in rooms 15, 39 and 74. Its top row holds tiles $D0-$D3.
  - Touching it starts TriggerLevelEnd, then the ShipDeathTimer warp. At $40 the game flips to the
    level-end room, and at $B4 ShipDestroyedFlag is set.
  - BankCargo and UpdateTimer then add the remaining time to the score. When the time reaches 0,
    LevelEndRoomFlag is cleared, and only then does A start ShipRespawn, which goes to the next level's
    first room.
  - In the $D658 layout, block 52 is overdrawn by blocks 40 and 10, which hide the strip so it serves as
    the arrival pad.
  - Observed: room 15 → 16 → (A) → 17.
  - Level-3 run (S15): room 74 → 75 → 76 → (A) → 77 → the "WELL DONE CYBERNOID PILOT..." ending.
  - The two flips at level 3 come from a frame-parity race. The flip happens only when the timer is
    exactly $40. While the next room is pre-drawn, RoomReady=0 suspends the routine. If it resumes on an
    even frame, the timer is still $40 and the flip repeats.
- **F2: warp-recipe caveat.** In natural play odd rooms are shown in nametable $2400 and even rooms in
  $2000. DrawLevelBonus writes fixed $21xx/$22xx addresses, which is correct for rooms 16 and 40. A warp
  must keep this parity. `gameplay.md` has the recipe.
- **Milestones.**
  - S14 changed from attempted to visited.
  - S15 was added (level-3 exit to ending, visited).
  - S16 was added (high-score name entry, unavailable): UpdateHighScore only copies digits, and there is
    no name-entry code or text.
  - The ending and credits were already visited (S07) and are now also reached by the teleport route.
  - All milestones in `analysis/scenarios.json` are now visited or unavailable.

## 3. Commentary-ready notes (focus 3)
- **C1.** Replace the "$D658 ... off-by-one is not resolved (lead L007)" note at $D418 and the
  RoomExitDir/RoomPtr headers with the F1 indexing rule. RoomObjPtr's "index RoomNumber" label holds only
  at InitRoom time, which runs before the inc.
- **C2: rename the level-teleport symbols** (all evidence in F3). Ordinary death is ShipBreakupFlag.
  - Rename:
    - ShipDeathTimer → LevelWarpTimer
    - ShipDeathRespawnPos → LevelWarpEnterEndRoom
    - ShipDeathEnd → LevelWarpArrived
    - ShipRespawn → StartNextLevel
    - ShipDestroyedFlag → LevelTallyFlag
  - Update the headers of UpdateShipMovement, MainLoop_PostLogic (BankCargo is a level-end tally),
    UpdateTimer ("after death" → "during the level-end tally") and ShipDeathEnd (A is gated by
    LevelEndRoomFlag).
  - Add the frame-parity double-flip note to the old ShipDeathRespawnPos.
- **C3.** Name the trigger: block 52 is the teleporter, with tiles $D0-$D3 as the trigger strip. It is
  placed in rooms 15, 39 and 74 and hidden in $D658. Block 67 holds the "SORRY YOU HAVE EARNED NO
  ADDITIONAL CREDITS" text, so that message is part of the layout and is not printed by code.
- **C4.** LevelEndQuadOffset: only index 0 is effective (F4).
- **C5.** Split the TilePaletteBits comment: 256 entries, plus the block 70 header at $C6DC.
- **C6.** In the block format note, say that later placements overwrite earlier ones. Blocks are mostly
  contiguous from $BEC0 to $C70E. Small gaps or overlaps occur near $BFB1, $C06C, $C1DC-$C1EE, $C428 and
  $C5DC-$C5DE; they were not investigated.
- **C7.** Room 1's layout (entry 0) is drawn by FrontEndDrawScreen with RoomNumber=0; StartNewGame then
  pre-draws entry 1.

## Leads
- **Updated:**
  - L007 resolved.
  - L004 resolved: BankCargo is a level-end routine, and the round-1 "die with cargo" recipe was based on
    the misnaming.
  - L002 has a partial block format; it is semantics only.
  - L003 not pursued.
- **Added:** L008 (deferred-optional). 25 Code/Static regions (conf 0.9) were fetched during the
  artificial level-end runs, including BankCargo $B419, TriggerLevelEnd $B2AB and the room flip $87EF.
  This is a provenance-only refresh with no byte gain, best folded into final acceptance.
- **Ready:** none.

## Deferred avenues (with reasons)
- **L003 music/sound stream format ($F875-$FB9A):** these bytes are already Data, there is no open
  consumer question, and recovering the format would not change classification. Prospects for commentary
  value are diminishing.
- **L002 room object-header format ($D922 etc.) and the BlockRedrawId domain (would confirm the unused
  block ids):** semantics only. A full decoder for the object records would be needed, with no
  classification gain.
- **$FFB7-$FFBA:** no consumer was found in either round, and no format has been identified.
- **Write-only RAM roles:** an indirect-access scan would only adjust RAM symbol comments. It is low value
  and is not needed for any gate.

## Compact rejection review (stopping rationale)
- **Claim under review:** no further disassembly cycle is warranted, because the whole ROM is classified
  and no candidate challenges a classification.
- **Decisive artifacts re-checked:**
  - pass-002 map hash.
  - Coverage of the new level-end paths (`cov_static_hits.json`): it touched none of the orphan `rts`
    bytes or $F2A7-$F2B2. The comparison listed Code/Static regions only. Hits in Data regions were not
    tallied separately; re-run cov.py with a Data filter if final acceptance wants that check.
  - Block and room table decode (`blocks.py`): all bytes involved are already Data.
- **Strongest counter-case:** the conf-0.6 orphan `rts` bytes could be filler rather than code.
  - Nothing new discriminates the two readings: there is still no reader or fetch.
  - Round-1 review accepted the bytes on combined structural constraints.
  - They stay as-is, with reachability unresolved.
- **A second counter-case:** block 70 aliases FormationPtrLo, which might mean a different region
  boundary. The bytes are Data under either reading, so only the label or comment granularity is
  affected.
- **Residual weakness:** all gameplay evidence comes from RAM-warped states. The natural routes through
  rooms 1-15 and 17-39 were not replayed.
- **Disposition:** terminal for classification. Commentary notes C1-C7 go to final acceptance.

## Toolkit
- No toolkit defects found.
- The local wrapper `daemon.py` was hardened so it survives a client that disconnects.
- Tracing costs about 0.4 s per frame even with `kinds:['Instruction']`, because the filters do not affect
  aggregates. This is documented behaviour, not a bug.
- During the traced coverage run, the level-1 sequence ended in room 16. The loop window probably expired
  before the time tally finished. s14d.py showed A advancing to room 17 once the flag was cleared, so this
  is not a contradiction.
