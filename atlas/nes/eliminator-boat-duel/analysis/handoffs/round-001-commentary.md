# Round 1 - commentary phase handoff

## Status

COMPLETE (current-source readability). Editorial audit (final acceptance) intentionally still pending.
No remaining ranges. Classification unchanged: 262156/262160 bytes, 4 unknown (L-001).

## Scope covered

Input checkpoint pass-001-final (maps/current.json == maps/pass-001-final.json). Prepared with
`/root/romatlas/scripts/commentary.py prepare`; baseline byte-identical. All classified source in
commentary/source/game.asm: 8 PRG banks (~9.5k instructions), every data region, the header, CHR
image regions and the 3 unknown ranges.

Readability work (built reproducibly by commentary/tools/apply.py from before/ + tools/notes/*.txt):
- Routine labels: every JSR target and every entry/handler named (Mode1..16 handlers, bank entry
  tables, sound command/envelope handlers reached by indirect jumps); 0 address-only routine names.
- Branch labels: cross-scope targets named; in-routine targets as cheap locals (descriptive where
  meaningful, else @loop/@skip/@return).
- ~280 RAM/hardware equates, with bank/range-scoped aliases where zero page is reused per mode
  (title, DRYDOCK, behind-view, side-view, top-down, cutscene, sound). Constants for modes, buttons,
  banks, PPU/MMC1 values. Only the RAM-clear loop keeps raw page bases.
- Block comments for every meaningful routine (purpose, inputs/outputs, algorithm, state changes,
  bank context) and inline comments at key steps; tentative wording where meaning is inferred.
- Data: boundary notes on all data regions (manual role notes or automatic range + reader list),
  labels at consumer entry points via `.org`/`.incbin` splits, pointer tables as `.word`.
- review.json: 639 scaffold entries reviewed with summaries and source lines; 565 units.

## Readability assessment

Code: complete at a mechanical-plus-role level. Strongest: system core, mode flow, progression
script, cutscene player, DRYDOCK, intro/map, side-view. Top-down engine and sound driver are
explained mechanically with tentative field names. Data: generic blocks explained at boundary
level only; table layouts described where consumers make them clear.

## Examples

- `AdvanceScript` ($C9C0): progression script byte = next mode (low nibble) + StageParam.
- `DamageRoll` ($C88E): hull-based random threshold; damage order repair, hull, steering, turbo,
  engine; wreck -> other boat wins (`TdBoatHit`/`BvBoatHit` -> cutscene, mode 9).
- `LoadNametable2000/2400` ($C1CD/$C1C6): "pa"-marked RLE vs raw 1024-byte nametables.
- `Mode8_SideViewFrame` (bank 6): sprite-0 split chain with DelayVar/DelayFixed raster timing.
- `IntroInput` (bank 3): CheatFlag043A path (Select+Left next opponent, Select+Right skip a race).

## Verification

`python3 /root/romatlas/scripts/commentary.py verify <workspace>` -> ok, byte_identical=true
(commentary/verification.json; game.asm sha256 76b075ba...). Reading copy refreshed:
commentary/reading-after.asm. input/game.nes unchanged (hash checked by the script).

## Unresolved meanings

See commentary/uncertainties.md: tentative RAM roles (OnePlayerGame, RaceStanding, RacePoints,
$0409, $0488, $0421, AI params), cutscene id meanings ($0F = ending inferred), sfx $11 identity,
FDS $4025 write, sound-driver field names, bank 5 map formats.

## Leads produced for redirect

- L-008 debug/cheat path (B+Up at start; Select+Left/Right on intro) - shortcut to later opponents
  and the ending (L-003) and to execute Static bank-3 code (L-006).
- L-009 split large fixed-bank data blocks at consumer-proven table starts ($CACD script, $D156,
  $EA1E, $F245, $F5B7).
- L-010 data with no reader found ($FEC3-$FFBB, $E058, $C1C4-$C1C5).
Existing L-001 (unknown bytes) and L-004 ("SUPER SLO MO" after FinishCutsceneTable $93E2; no reader
found in bank 6) remain open.

## Toolkit issues

Added TI-006 (missing feature: generated NES source has no internal labels; data `.incbin` lacks
`.org`, so labels need splitting) - worked around locally without modifying the toolkit.
No toolkit bugs found in this phase.
