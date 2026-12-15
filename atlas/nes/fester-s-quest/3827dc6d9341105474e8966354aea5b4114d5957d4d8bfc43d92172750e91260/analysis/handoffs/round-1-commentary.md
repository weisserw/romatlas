# Round 1 / commentary handoff

Status: **FINISHED** (current-source readability complete; ROM classification unchanged and incomplete).

## Scope covered
Input checkpoint pass-002 (maps/current.json == maps/pass-002.json, unchanged). Commentary prepared
fresh (no prior commentary). All classified source in all banks: 10,327 instructions / 22,732
code bytes, 104,436 data bytes, padding, CHR and header, plus honest notes on all 45 unknown
pieces (1,206 bytes). No classification changed.

## Readability assessment
- 0 mechanical fallback labels; 1,082 code labels, 200 routine entries with headers, 1,076 data
  structure labels, .word jump/pointer tables; 231 RAM symbols + constants, 0 numeric RAM operands.
- 1 numeric ROM operand by design: `lda $CE99,y` into unknown piece $CE9A (L-009).
- review.json: 674/674 scaffold rows reviewed, 1,276 units. editorial_audit pending (final gate).
- Remaining gaps: none by range. Semantic depth is lower in large generic data (map rows, music
  streams, metasprites) which are described at structure level only (L-007).

## Example routines named
Fixed: WaitForNmi, ReadJoypads, JumpTableDispatch, SetPrgBank, NMI, UpdatePlayer,
GetMapMetatileAt ($D1C3), UseItemMissile/UseItemNoose/..., CallObjToScreenPos ($C179, bank 6).
Bank 3: SoundDriverTick, SndStartSound, SndUpdateTracks. Bank 4: BossUpdateDispatch,
Boss0Update..Boss5, BossDefeatedSequence. Bank 5: BuildingMaze, DrawHallSidePanel.
Bank 6: UpdateObjects, SpawnRandomEnemy, Obj00_Regenerating..Obj16_PulsingChaser,
BossView_DrawBossTiles, TitleScreen.

## Changed interpretations
$C9 = BossViewFlag (boss-fight view), $CA = BossIndex (0 final boss, 1-5 houses), $04C8 =
LockOnState, $D6 = ShotSlotIndex, $C179 calls bank 6 $9AB2 (not bank 3). Start opens the status
screen, Select pauses (gameplay.md corrected).

## Unresolved meanings
See commentary/uncertainties.md (ShotSlotIndex convention, duplicate boss tables, object/boss
behaviour names tentative, music/sfx ids, data formats at structure level only).

## Verification
`python3 /root/romatlas/scripts/commentary.py verify .` -> ok, byte_identical true
(commentary/verification.json; source game.asm sha256 fc0d480cb0f94f133f130b23c8db75653f316f4ce0f04d3c050abeb36233ce6c),
checkpoint pass-002 baseline.

## Reading copy
commentary/reading-after.asm (refreshed). Editable source: commentary/source/game.asm, rendered
from commentary/notes/*.txt by tools/cmt_apply.py (edit notes, re-render, verify).

## Leads
Produced L-008 (bank 6 boss image bytes, ready), L-009 ($CE9A whip sound ids, ready),
L-010 ($D449/$C707/$F8CA extents), L-011 (bank 3 stream pieces/DMC split, L-001/L-002
fragments). Redirect structural questions: $D449, $F8CA, $C707, $CE9A, L-003 sound pieces, DMC
sample split, L-001/L-002 fragments near GetMapMetatileAt callers. Existing L-001..L-007 remain open.

## Toolkit
No new toolkit issues found in this phase (existing TK-001..TK-003 unchanged).

## Resume point
None. Next phase: redirect.
