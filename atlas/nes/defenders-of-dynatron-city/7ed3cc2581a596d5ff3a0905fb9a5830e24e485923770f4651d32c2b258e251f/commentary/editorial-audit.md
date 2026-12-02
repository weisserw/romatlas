# Final editorial audit (checkpoint pass-005)

Scope: all of commentary/source/game.asm (every scaffold entry of review.json, 1571 entries, 840 units).
Method: valid prior review credit reused (1517 entries carried from round 4, which carried rounds 1-3);
targeted scans over the whole source for the editorial criteria below, then fixes in commentary/notes/*.ann
and a rebuild through analysis/tools/commentate.py.  No mandatory whole-source reread or cosmetic rewrite.

## Checks and findings
1. Address-only labels: 0 `region_`/`L_xxxx`-style labels.  Six labels embedded a table address or a
   bank/address pair although the role is known; renamed (SetPartAnimFromSetA/B, SetObjFrameFromSetA/B,
   JumpSetObjFrameFromSetA, CallDrawSpritePicture, WriteBlankTiles24).  Remaining address-shaped
   identifiers: none in labels; generic data tables whose role is unknown keep numeric operands.
2. Symbol consistency: SetObjFrameFromTable/SetObjFrameFromD8C1 were an inconsistent pair for the same
   two-table shape; now SetObjFrameFromSetA/B with AnimFrameTbl*/AnimTimerTbl* operands.  AttrAddrLo was
   declared 4 bytes while its comment and code used a fifth byte ($0F raw); now 5 bytes, operands
   AttrAddrLo+4.  APU channel registers $4000-$4003/$4010 were raw in the sound driver; named.
3. Raw operands with known roles: animation table bases (bank 14) and SetObjFromRecord's four
   tables (bank 9) labelled; FloorMap-2,Y explained (kept numeric because the base precedes the symbol).
   About 340 raw ROM operands remain; they index generic data blocks whose format is not established and
   carry "Read by classified code" consumer notes.  Remaining raw RAM operands ($DE/$DF scratch, $00,X
   in the RAM clear loop) are deliberate.
4. Address-only cross-references in prose: 10 heads referred to a routine by address although it has a
   label (e.g. "$B3E2" -> ThinkType2Mode1, "$FA0F" -> StartPaletteLoad, "$FC33" -> JobB_ClearMsgLine2);
   rewritten.  Addresses left in prose are data tables without names, driver entry points listed with
   their names, or instruction locations.
5. Missing explanations: 9 called helpers lacked a block comment (CallAnimEndVector/CallScriptVector,
   ClearDamagedColumns, ClearNametable1IfWide, CopyPartHeight group, DelayLoopX, DrawRosterTextOnce,
   FadeAndPlaceCamera, PlacePartBehind, SetObjFromRecord); heads added.  The bank 12/13 seam
   continuation of ScriptTintAndMove (region-2924) had no review unit; unit added.
6. Instruction paraphrase: scan of end-of-line comments for opcode narration found none; comments
   describe purpose/state.
7. Stale/misleading certainty: the 7 manual-fallback bytes had "Unknown ... kept as raw bytes" notes;
   rewritten to state generic data, meaning unknown, user-directed manual fallback (not evidence-backed),
   possibly an unreferenced RTS/stub per L-026.  The file header no longer says unknown blocks exist; the
   ThinkType28 "Continues" note no longer calls the gap unclassified.  Removed a round-history note
   ("round 3: now classified").  Tentative readings keep tentative wording (e.g. PlayPauseSound,
   ClearNametable1IfWide, BuildShadowSprites visual meaning).
8. Uncertainty records: commentary/uncertainties.md extended (round 5 section); prior content preserved.

## Result
Reviewed.  No known editorial defects remain open; unresolved game meanings are documented in source
and in commentary/uncertainties.md.  This acceptance concerns source readability only; it does not
change phase-1 classification (262153 B evidence-backed + 7 B manual fallback, 0 unknown).
