# Final acceptance / commentary editorial audit handoff

Status: **FINISHED** - editorial audit passed on checkpoint pass-004.

## Scope and checkpoint
- Checkpoint pass-004: maps/pass-004.json == maps/current.json == analysis/state.json (sha256
  f44500c7...7113); analysis/pass-004-verification.json ok, byte_identical.
- Only map change vs pass-003: phys 0x14254 (bank 5 $8244, 1 byte), Unknown -> region 607 Data,
  Manual provenance, label b5_ManualFallbackByte_8244.
- Previous commentary preserved at analysis/round-2/commentary/ (identical copy, diff -r clean;
  analysis/round-1/ untouched). Working copy kept at scratch/commentary-pass003-carry/.
- Fresh `commentary.py prepare` against pass-004 (607 scaffold rows, byte-identical baseline);
  round-2 notes/review credit carried by physical range; only region-607 changed in review.json.

## Manual fallback (separate from evidence-backed classification)
b5_ManualFallbackByte_8244 is classified Data solely by an explicit user-directed manual fallback
for residual bytes. Its meaning is unknown; it would decode as RTS right after
`jmp BuildingMaze_InputLoop` and may be an unreachable routine end; no reference, consumer or
fetch is known (lead L-013). It is not observed or statically proven data. Source note, review
row/unit, commentary/uncertainties.md and commentary/editorial-audit.md state this. No further
research was done on the byte.

## Findings and fixes
See commentary/editorial-audit.md. Summary: stale file header; numeric sound/music, palette,
game-mode, area-type and slot-loop immediates with known roles (new constants, existing constants
applied to stale numeric aliases); contradictory palette names (PAL_COPYRIGHT -> PAL_TITLE,
PAL_TITLE_MENU -> PAL_MENU); operand-restating comments removed; area-entry music comments
corrected; 195 address-only cross references named; Boss5Update header/defeat comments; 453
bank-3 data units lacked inventory summaries (round 2's "607/607 rows reviewed" left these units
pending) and now have format/role summaries.

## Verification
- `commentary.py audit` -> ok, byte_identical true, reviewed_regions 607, reviewed_units 1594,
  editorial_audit true (commentary/audit.json); reading copy refreshed (commentary/reading-after.asm).
- `commentary.py verify` afterwards -> ok, byte_identical true (game.asm sha256
  ab3eb4e9d26526516a3004ad0af9282a0fa9312b481b854ed87e04b354cd9732).
- input/game.nes, maps/, analysis/state.json and the toolkit were not modified.

## Unresolved questions
commentary/uncertainties.md: $8244 code-vs-data (L-013, manual fallback); ShotSlotIndex
convention; duplicate boss tables (fixed bank vs bank 6); tentative object/boss/sound names
(sound constants named from call sites, not by ear); Boss1Unused* owner; Obj0A solid-tile
behaviour; L-007 per-byte data semantics. Single-use scene ids stay numeric with comments.

## Toolkit
No new toolkit issues.
