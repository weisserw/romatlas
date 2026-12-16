# Round 2 - commentary phase handoff

## Status

COMPLETE (current-source readability). Editorial audit (final acceptance) intentionally still pending.
No remaining ranges. Classification is not changed by this phase: 262153/262160 bytes, 7 unknown (L-001 blocked).

## Preservation and baseline

- The map changed (pass-001-final -> pass-002), so the entire round-1 commentary directory was copied unchanged
  to **analysis/round-001/commentary/** (checked with `diff -r` before removal). It holds the round-1 source,
  notes/tools, review.json, reading copies and the frozen pass-001-final baseline.
- A fresh baseline was prepared with `commentary.py prepare` from pass-002 (maps/current.json == maps/pass-002.json):
  byte-identical, 641 scaffold entries.

## Scope covered

All classified source in commentary/source/game.asm: header, 8 PRG banks, all data regions, CHR image regions and
the 5 unknown ranges.

How the work carried forward:
- Names, comments and operand symbols come from round 1's notes (commentary/tools/notes/*.txt), keyed by bank and
  CPU address. They were re-applied to the new before/ by commentary/tools/apply.py.
- I diffed the round-1 and round-2 generated source. Only the expected map changes appeared; no carried edit
  became stale.
- review.json was refreshed by tools/review.py. 638 of 641 scaffold entries keep their round-1 offset/length and
  review credit. The 3 new entries (split tables) and the 2 former data entries (now Unknown) were re-reviewed.
  641 entries are reviewed, with 565 units.

Changed-range updates:
- **$CA7D-$CBB9** is now three regions, each with a rewritten note giving its proven extent:
  - CourseTimeTable: 24 courses x 3 digits.
  - OppScriptStart: 8 opponent start indices that fall on record boundaries.
  - ProgressionScript: a 150-record parse ends exactly at $CBBA; the demo and 2P entry points fall on boundaries.
- **$C1C4-$C1C5 and $E058** are now Unknown. Each has an honest note: no reference reaches the bytes, the earlier
  data claim rested only on dummy reads (TI-007, L-011), and code versus filler cannot be decided (L-001).
- **The 8 regions changed from Static to Observed** (0:$8080, 3:$80D2, 4:$85D2, 7:$CC1C, $CDC5, $CF46, $D07A,
  $D111): I re-read their comments and they are still accurate.
- **Findings from the redirect folded in:**
  - Ending cutscene $0F is confirmed (IntroAfterDialog, cutscene setup, CutsceneFSprites).
  - The cheat path L-008 is confirmed with natural input (TitleStartGame, IntroInput).
  - The $FEC3-$FFBB note now describes the tile-map pattern (L-010).
- **Backlog fixes:** short notes added to shared entry points and tails that had no nearby prose:
  LoadNametableCommon, PaletteFillCommon, Mode10Return, DelayY, CutsceneSprites, DrawResultBoatA,
  ApplyPointsPenalty, TdIntegrate, and the TdRow* VRAM addressing.

## Readability assessment

The standard from round 1 still holds:
- 0 auto Sub_/L_/Tbl_ names.
- 0 raw RAM operands except the deliberate RAM-clear page bases.
- ~280 RAM/hardware equates and constants.
- A block comment on every meaningful routine.
- Boundary or role notes on every data and unknown region.

Labels without prose of their own are table sub-labels under a group note, in-routine loop labels, bank entry stubs
and CHR labels. The top-down engine and the sound driver are still explained mechanically, with tentative field
names. Generic data is explained at boundary level.

## Verification

- `python3 /root/romatlas/scripts/commentary.py verify <workspace>` -> ok, byte_identical=true
  (commentary/verification.json, game.asm sha256 1e25f13f...).
- Reading copy refreshed with `commentary.py read`: **commentary/reading-after.asm**.
- input/game.nes sha256 is unchanged (9820714c...).

## Unresolved meanings

See commentary/uncertainties.md. Open items:
- Tentative RAM roles: OnePlayerGame, RaceStanding, RacePoints, $0409, $0488, $0421, OppParam64/65.
- The identity of sfx $11.
- Sound-driver field names.
- Bank 5 map formats.
- Per-mode StageParam meanings.
- The 7 unknown bytes: code fragment or filler.

## Leads for redirect

No new leads. These remain open:
- L-002 / L-009 (semantic): further splits of the large generic blocks $D156, $EA1E, $F245, $F5B7.
- L-010: $FEC3 tile map with no reader.
- L-004: blocked.
- L-007: RamBlitTemplate as data.
- Per-mode RAM roles.

None of these affects the code-versus-data classification.

## Toolkit

No new toolkit issues in this phase. The TI-006 workaround (split `.incbin` with `.org`/`.reloc` for data labels)
is still used. See analysis/toolkit-issues.md (TI-001..TI-008).
