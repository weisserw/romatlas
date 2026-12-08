# Final acceptance (commentary phase, final editorial audit) - FINISHED

## Checkpoint (unchanged)
- Input pass-004: maps/current.json == maps/pass-004.json == analysis/state.json sha256
  19e7ad9c...7d9b. 262160/262160 bytes classified, 0 unknown. input/game.nes sha256 7cde9880...6f72
  is unchanged. No map, state or toolkit changes were made.
- The map has not changed since round-3 commentary, so the existing commentary was resumed with no
  rebaseline, and prior review credit was reused (737 scaffold entries, 1203 units).

## Work done
1. L014 (comments only, 0 bytes) was applied and the lead set to verified in analysis/leads.json:
   - NextAreaGold: 7 entries. Entry 6 ($0C) is the byte also labelled CastleStageMusic[0]. The
     incbin split is kept for byte identity and the overlap is documented on both labels.
   - Area_Advance header: gold route AreaIndex 0 -> 2 -> 3 -> 6 -> 12 (areas 1, 3, 4, 7, then the
     final Dark Castle stage), always via the area card.
   - MS0E_PictureScreenInit: the new-game picture screen ($18 -> $21/$22 scores -> $0E -> $0F ->
     area card), observed unpatched. It is not an ending state.
   - MS19_EndingInit: layout $68 = gold ending (picture, story text, held 'The End', no credits),
     observed only under an artificial patch. MS14/$1A: Start/A/B do not leave the blue ending.
   - MS20_SplitChrZero note updated (not entered by either ending or by the new-game sequence).
   - Review summaries for the affected units were updated. commentary/uncertainties.md has a new
     "Final acceptance" section.
2. Labels: 141 remaining generic `_Skip/_Loop/_Join` local labels were renamed by role, for
   example Player_TakeHit_HeadsLeft, Col_Bombs_OnScreen, ObjOp_68_ScaleDX,
   MS22_RunScreenEnd_CheckCheat, ObjScript_SkipOperand2 and DelMargin_KeepSkip1. The rename map is
   applied consistently across the source and review.json. `_Return` (RTS), `_Done` and `_Next`
   labels are kept on purpose. review.json source line locations were remapped for the added
   comment lines.
3. Audit: the editorial_audit in commentary/review.json was recorded as reviewed, with notes and
   findings. `commentary.py audit` returned ok=true, byte_identical=true, reviewed_regions 737,
   reviewed_units 1203, editorial_audit true (analysis/final-audit.json).

## Verification
- A fresh `commentary.py verify` returned ok=true and byte_identical=true (source game.asm
  sha256 1b7a0545...2663), saved as analysis/final-verification.json.
- The reading copy commentary/reading-after.asm was refreshed with `commentary.py read`.

## Residual uncertainties (documented, non-blocking)
- These game meanings are still tentative: many object-script opcodes, PlayerState values,
  Player_StateEvent events, the MS1F/MS20 scenes, MS13 (game over/continue) and several RAM names
  (PlayerPower, PlayerSpeedOfs, AreaVariant, Split*, ObjFlags and others). See
  commentary/uncertainties.md.
- The gold-ending observation used artificial patches and makes no natural-reachability claim.
- Player_FireSpecial_OrphanTail and NtAddr_StepA have no known caller, and no reachability is
  claimed for them.
- L015 (Static -> Observed provenance upgrade for 191 code regions) is still optional and deferred.
  It would change the map, not the commentary.

## Readability assessment
Every scaffold entry and every discovered unit is reviewed and has a summary. Routines, branches
and data tables have descriptive symbols. There are 0 mechanical summaries and 0 address-only
labels. The generic local-label backlog is cleared, apart from deliberate
`_Return/_Done/_Next` names. Uncertain meanings keep mechanical descriptions with explicit
tentative wording. 269 unit source locations point at the unit's header comment rather than
its label line; this is cosmetic. The audit tool checks inventory and fidelity only, so prose
quality is an agent judgement.

Toolkit: no new issues (analysis/toolkit-issues.md unchanged).
