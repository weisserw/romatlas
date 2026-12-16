# Round 3 - commentary phase handoff

## Status

COMPLETE (current-source readability) on pass-003. Editorial audit (final acceptance) intentionally still pending.
No remaining ranges. Classification is unchanged by this phase: 262158/262160 bytes, 2 unknown ($C1C4-$C1C5, L-013 blocked).

## Preservation and baseline

- The map changed (pass-002 -> pass-003), so the whole round-2 commentary directory was copied unchanged to
  **analysis/round-002/commentary/** (`diff -r` identical before removal). Round 1 stays at analysis/round-001/commentary/.
- Fresh baseline prepared with `commentary.py prepare` from pass-003 (maps/current.json == maps/pass-003.json, sha256 999fa427...):
  byte-identical, 641 scaffold entries.

## Scope and carry-forward

All classified source in commentary/source/game.asm (header, 8 PRG banks, data, CHR image regions, the 1 unknown range).
- Notes (commentary/tools/notes/*.txt, keyed by bank + CPU address) and tools were copied from round 2 and re-applied with
  tools/apply.py. A round-2 vs round-3 source diff shows changes only at the five expected places; no other carried edit moved.
- Updated ranges:
  - 2:$94C3-$94C4 `@unreferencedClearCarry` (clc; rts): unreferenced code, reachability unknown; carry-clear twin of
    BvJumpStart's sec; rts, same idiom as referenced $DE1B/$DE1D. No caller claimed to test the carry.
  - 2:$9A97 `@unreferencedDiscardTile` (pla): skipped by jmp in BvDrawWakes; matches the sibling arms that pull the pushed tile.
  - 7:$EC37 `@unreferencedReturn` (rts): skipped by jmp in TdAnimatePalette; twin of 2:$9B6E.
  - 7:$E058 `@unreferencedReturn` (rts): second rts after TdAirborne; noted as the weakest fragment (BvGravity twin lacks it).
  - 7:$C1C4-$C1C5: still Unknown, raw; note now cites L-013 and why it was not accepted as code (rti wrong exit after a
    JSR-called routine, no IRQ vector, cli unused). No invented meaning.
  None of these is described as dead code.
- review.json: 637/641 scaffold entries keep offset/length/kind and their review credit; the four re-classified entries
  (region-1276..1279) were re-reviewed with one unit each. 641 reviewed, 569 units. editorial_audit pending.

## Readability assessment

The round-1/2 standard holds across the whole source: 0 auto Sub_/L_/Tbl_ names; 0 raw RAM operands except the deliberate
RAM-clear page bases; ~280 RAM/hardware equates and constants; a block comment on every meaningful routine; boundary/role
notes on every data and unknown region. The top-down engine and sound driver remain mechanically explained with tentative
field names; generic data blocks have boundary-level notes.

## Verification

- `python3 /root/romatlas/scripts/commentary.py verify <workspace>` -> ok, byte_identical=true (game.asm sha256 6eb09919...).
- Reading copy refreshed: **commentary/reading-after.asm**.
- input/game.nes sha256 unchanged (9820714c...).

## Unresolved meanings

See commentary/uncertainties.md (Round 3 section added): tentative RAM roles (OnePlayerGame, RaceStanding, RacePoints,
$0409, $0488, $0421, OppParam64/65), sfx $11 identity, sound-driver field names, bank 5 map formats, per-mode StageParam
meanings, whether anything ever reaches the four unreferenced fragments, and the 2 unknown bytes at $C1C4.

## Leads

No new leads. Open: L-002/L-009 (semantic splits of large generic blocks), L-007, L-010 (labels/semantics only);
L-004 and L-013 blocked. None affects the remaining code-versus-data question except L-013.

## Toolkit

No new issues. TI-006 workaround (split `.incbin` with `.org`/`.reloc`) still in use. See analysis/toolkit-issues.md (TI-001..TI-008).
