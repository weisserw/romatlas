# Round 4 - final commentary / editorial acceptance handoff

## Status

COMPLETE. Current-source readability complete on checkpoint pass-004; final editorial audit
(`commentary.py audit`) PASSED. Reading copy refreshed.

## Preservation and baseline

- Map changed (pass-003 -> pass-004), so the entire round-3 commentary directory was moved intact to
  **analysis/round-003/commentary/** (no prior copy existed there). Rounds 1-2 remain under
  analysis/round-001/ and analysis/round-002/.
- Fresh baseline: `commentary.py prepare` from pass-004 (maps/current.json == maps/pass-004.json ==
  analysis/state.json, sha256 08c46cd1...); byte-identical, 641 scaffold entries.

## Scope and carry-forward

- All classified source in commentary/source/game.asm. Notes/tools copied from round 3 and re-applied
  (tools/apply.py). Scaffold diff vs round 3: only physical 115156-115157 ($C1C4-$C1C5) changed
  (Unknown -> region-1280 Data, Manual). The other 640 entries keep identical review records.
- $C1C4 source note rewritten: generic data bytes of unknown meaning, classified only by an explicit
  user-directed manual fallback (Manual provenance), not by evidence; retains the cli;rti decode, the
  absence of any reader/jump/pointer/vector, and the stale-IRQ-stub vs stray-bytes ambiguity (L-013).

## Editorial findings fixed

1. Comments naming non-existent identifiers: TdCourseDescTable (-> TdCourseDescPtrs/TdLoadCourse),
   SndTick (-> SndFrame), HudDrawBar (-> RaceHudVramUpdate @bar), StartGameAfterFade (-> TitleFadeDone),
   DialogTextLo/Hi (-> DialogTextPtrs/DialogTextPtrsAlt), BlitDest/BlitSrc (-> Lo/Hi equates).
2. Wrong mechanics: BvObjectsUpdate cited a non-existent BvObjDepthX; rewritten (BvObjDepthY supplies
   both screen Y and the outward offset from the river edge, even slots left, odd slots right).
3. Contradictory name: bank-1 DrydockMetasprite claimed the same format as "DrydockMetasprite in the
   fixed bank"; now DrawMetasprite.
4. Stale numeric aliases in comments replaced with existing labels/equates (opening/title/drydock
   tables, BvNametable, BvMetaspriteTable, BvBox*Table, IntroPaletteTable, SvMetaspriteTable,
   TdMetaspriteTable, SineTable, NametableRowAddr/TdRowVramTable/TdCourseDescPtrs, MapRowTable,
   TdCellCol/TdCellRow/TdMetatile).
5. Misleading certainty: FixedVectorRti "Unused" -> "probably never taken" (IRQs masked, no reachable cli).
6. Inventory gap found by the first audit run: 291 Code scaffold entries that begin mid-routine (phase-1
   region boundaries inside routines) had no unit. review.py now adds one continuation unit each (owner
   routine, local note, region header + routine label locations). Sub-label units now summarize their
   shared group note instead of a placeholder.
Checks: 0 auto Sub_/L_/Tbl_ names, 0 raw RAM operands outside the RAM-clear loop, no comment references
to undefined identifiers (family shorthand such as BvBox* aside), no duplicated comment lines.

## Verification and audit

- `commentary.py verify`: ok, byte_identical=true (game.asm sha256 729ed2eb...).
- `commentary.py audit`: ok, byte_identical=true, 641 regions / 860 units reviewed, editorial_audit=true
  (commentary/audit.json).
- `commentary.py read`: commentary/reading-after.asm refreshed. input/game.nes sha256 unchanged.

## Classification reporting (separate from readability)

- Evidence-backed classification: 262158 / 262160 bytes.
- Manual user-directed fallback: 2 bytes ($C1C4-$C1C5, Data, Manual). Not observed, not statically
  proven; asserts no format, consumer or meaning. L-013 (code vs data) remains unresolved.

## Unresolved meanings

commentary/uncertainties.md (Round 4 section added; earlier sections preserved): tentative RAM roles,
sfx $11 identity, sound-driver field names, bank 5 map formats, per-mode StageParam meanings,
OppParam64/65, reachability of the four unreferenced fragments, and the meaning of $C1C4-$C1C5.

## Files

commentary/source/game.asm, commentary/review.json, commentary/tools/{notes/*.txt,review.py},
commentary/uncertainties.md, commentary/progress.md, commentary/audit.json, commentary/verification.json,
commentary/reading-after.asm, analysis/round-003/commentary/ (preserved round 3).
No toolkit changes; no new toolkit issues.
