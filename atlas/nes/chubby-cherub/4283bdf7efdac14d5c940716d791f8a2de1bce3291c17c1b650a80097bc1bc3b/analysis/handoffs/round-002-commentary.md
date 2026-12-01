# Round 2 - commentary handoff

Status: COMPLETE for current-source readability (not editorial acceptance). Classification
unchanged at 100% (Code 15837 = Observed 13577 + Static 2260; Data 16164; Padding 783; CHR 8192).

## Checkpoint and preservation
- maps/current.json and analysis/state.json = pass-002 (sha256 93eae6b1...34c3), changed from the
  frozen round-1 baseline (pass-001, cb1f7eef...3dc).
- Entire round-1 commentary preserved at analysis/round-1/commentary/ (verified identical with
  diff -r before replacement). Fresh baseline prepared: commentary/before/, reading-before.asm,
  manifest.json (433 regions, byte_identical).

## Carry-over method
Round-1 generator (commentary/tools/annotate.py + spec/*.txt + review_update.py) re-run on the new
baseline. pass-002 only changed provenance and split regions at instruction boundaries, so all
names/comments carry by CPU address; annotate.py asserted every spec address is still an
instruction start or data address, region notes still match headers. Output differs from
round 1 only in region header/.org/.reloc lines plus this round's edits.

## Edits applied
- L-008 (applied): LivesEnabled ($06FF) only written $FF by TitleLoop $8053; zero branches $8202 /
  $B2AA->$B2AF unreachable. SceneScriptFrame $AFE3-$B0C6 unreachable, no ending (stage 12 wraps to
  1, comment at $8149). Unreferenced code limited to $982A-$983E + $9899-$98B2, $C9B9-$C9D2,
  $CF1D-$CF20. Runtime confirmations noted at PlayerFall, BossLogic, StageBonusSetup; details of
  bonus A/B return paths and the attract demo in uncertainties.md.
- L-009 (applied): $8ED3 LastPageItemIndex = slot - 10; UpdateLastPageBoxes goal/enemy-box
  dispatch via RandomTriplet (distinct picks from PickRandomBox); ItemTouchesPlayer uses OAM
  sprite position.
- leads.json: L-008, L-009 status applied with round-2 commentary attempt records.

## Coverage
433/433 review scaffold entries reviewed, 623 units; 330 global + 589 local labels; no
Sub_/Mid_ fallback names; no raw RAM operands. No remaining ranges. editorial_audit pending
(final acceptance only; audit not run).

## Verification
`commentary.py verify`: ok, byte_identical=true, game.asm sha256
0d9e39319437871d192cc976d7ad9a8e6be7c2ceb1e0c348cfcd2aa4846398ec.
Reading copy refreshed: commentary/reading-after.asm.

## Open meanings (commentary/uncertainties.md "Still open")
ScrollStatus intent, SkyPaletteAux reader, ObjectAux5F8 beyond free/used, enemy identities per
object type, bosses 1-3 not run, data sub-table tail extents, music/SFX identities.

## Questions for redirect
None blocking. Optional: run a boss on StageIndex 5/8/11 to confirm boss indices 1-3; find a
reader of SkyPaletteAux ($6D) if one exists outside classified operand forms.

## Toolkit
No new issues; TK-001..TK-004 unchanged. Toolkit not modified.
