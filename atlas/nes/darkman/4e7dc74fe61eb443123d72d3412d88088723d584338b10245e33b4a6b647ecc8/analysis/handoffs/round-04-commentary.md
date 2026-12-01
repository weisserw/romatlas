# Round 4 - commentary handoff (final editorial acceptance)

## Scope and checkpoint
Input checkpoint pass-004 (maps/pass-004.json == maps/current.json == analysis/state.json, map_sha256 c198ddeb...).
Only change vs pass-003: 3 former Unknown bytes are now 1-byte Manual-fallback Data regions. Whole current source
was brought to final acceptance: carried review re-checked mechanically, gaps fixed, final editorial audit run.

## Preservation
- Complete round-3b commentary copied verbatim to analysis/round-3b/commentary/ (diff -r identical before the live
  directory was removed), tools snapshot analysis/round-3b/tools/{cm.py,cm_review.py}, README analysis/round-3b/README.md,
  checksums analysis/round-3b.sha256 (56 files, sha256sum -c ok). Pre-3b copy analysis/round-3/ untouched.
- `python3 /root/romatlas/scripts/commentary.py prepare .` -> ok=true, byte_identical=true, 1085 regions.

## Carry-over and changes
- Annotations/progress/uncertainties restored from round 3b; tools/cm_review.py now carries review_round by
  (offset, length, kind) from analysis/round-3b/commentary/review.json: 1068 carried unchanged, 14 carried with
  revisions from this audit, 3 changed in pass-004 and re-reviewed (region-1098/1099/1100).
- tools/cm.py: one minimal change - drops the pass-004 generator one-line note on the fallback bytes (replaced by
  the fuller head comment, avoids a stacked duplicate). Prior tool versions preserved in analysis/round-3b/tools/.
- Editorial fixes (details commentary/editorial-audit.md): HideSprite0 -> HideAllSprites_B0 (hides all 64 sprites),
  @returnValue -> @outsideBox; new routine comments for StoryNoOp, TypeHiScoreSuffix, InitGameOverObjects,
  AnimateGameOverObjects, JumpToPtrPhoto/2, JumpToPtrB, TestAimOverTarget, RegisterRopeAnimatedTiles, bank-7 MMC1
  serial writers; format notes for EntryCursor tables and ResultTextTiles; note on the $B2B9 switched-bank read.
- uncertainties.md: "Unknown ranges (pass-003)" rewritten as history plus the pass-004 fallback disclosure.

## Verification / audit (actual output)
`python3 /root/romatlas/scripts/commentary.py audit .` ->
{"byte_identical": true, "ok": true, "rom_sha256": "4e7dc74f...", "source_sha256": {"game.asm": "2e98bfa07a17..."},
 "reviewed_regions": 1085, "reviewed_units": 1196, "editorial_audit": true}
commentary/audit.json written; commentary/verification-round04.json copied; reading-after.asm refreshed.
review.json editorial_audit = reviewed (notes summarise the checks).

## Readability assessment
Complete for all source of pass-004: 473/473 routines named, every routine has an own or group comment, 0 raw RAM
operands, 11 raw ROM operands all explained in place, 0 Tbl_/Loc_/@skip labels, 0 duplicate adjacent comments.
Branch labels: 610 hand-named, the rest derived from the target's first operation plus routine-local @loop labels
(accepted; not misleading; renaming would be cosmetic).

## Manual fallback disclosure (kept separate from proven classification)
0x001EA (bank 0 $81DA), 0x184DC (bank 6 $84CC), 0x1EF1D (bank 7 $EF0D): lone $60 bytes, unreferenced, classified as
generic Data only by the explicit user-directed fallback for this batch (Manual, confidence 0.1, no label). Not observed
and not statically proven; meaning UNKNOWN; each may equally be a dead RTS. Source comments, review entries,
uncertainties.md and editorial-audit.md say so. The map's 0 unknown bytes rests on this fallback, not on evidence.

## Unresolved meanings
commentary/uncertainties.md (object-type identities, DefeatCounter0327/PickupCounter0402/Bonus033B consumers,
InstrumentTableAlt extents, RopeAnchorX and grab-tile meaning, bank 2 $AF6E/$BD47, bank 7 $FD91-$FE2C, switched-bank
operands $8000/$B279/$B2B9, pit fall vs kill path) plus, new this round: the rest of the bank-1 $AF89 region after the
two result-text pages, and the exact GameOverAnimDelays step format (tentative).

## Toolkit findings
No toolkit issues found; prepare/verify/read/audit worked as documented. analysis/toolkit-issues.md unchanged.
Toolkit, input/game.nes and maps untouched.
