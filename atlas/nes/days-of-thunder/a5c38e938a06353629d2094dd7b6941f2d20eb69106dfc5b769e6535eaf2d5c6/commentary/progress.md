# Commentary progress

Prepared verified baseline from checkpoint pass-004 (maps/current.json == maps/pass-004.json ==
analysis/state.json, sha256 7dbfa44f...). The complete round-3 commentary is preserved unchanged in
analysis/round-3/commentary/ with that round's tools in analysis/round-3/tools/; rounds 1 and 2 stay
in analysis/round-1/ and analysis/round-2/.

Method (unchanged): source/game.asm is generated from the frozen before/game.asm plus notes.txt by
tools/cmt.py build (labels, equal-valued symbols and comments only); tools/cmt_review.py refreshes
review.json. Edit notes.txt and rebuild; never hand-edit source/game.asm.

## Round 2 commentary pass (2026-12-01) - current-source readability complete

Carry-over: round-1 notes.txt (keyed by bank:CPU address = physical identity) was carried whole and
rebuilt against the pass-002 baseline; it built and verified byte-identical before any edit.
Invalidated/updated only where pass-002 or new evidence touched them:
- The 15 `unk` gap notes consumed by L-001/L-002/L-003 were removed; one new unknown note for
  7:$B912. Stale prose updated: PitUpdateCrew, RunAttractScript, SecretNmiStage, AttractPlayPcm,
  bank-5 region note (now read in traces).
- Boundary fixes: PitObjectHandlers is now a 14-word table at $B33B (state 1-14, read as
  PitObjectHandlers-2 + state*2; $B339-$B33A are code); AttractScript is an 18-word list.
- Names corrected from the new consumers: PitJackOffsetX/Y -> PitDirStepX/Y, PitAdjustObject3 ->
  PitPositionMechanicItem, PitStartObjectAction -> PitStartReturnWalk, PitHandlerB7DF -> label
  wrench_done in PitStateWrench, cancel_sfx label -> routine PitCancelSfx; pit RAM aliases
  PitObjAux/PitObjAux2/PitObjFlags replaced by PitObjDir, PitObjCounter, PitWheelState,
  PitObjParam, PitObjRoute, PitSpareTyreLevel. PitDrawWheelSprites comment fixed (bit 7, not 6,
  selects the right-hand X).
New source (pass-002 classification):
- Bank 7: 28 routines named with headers (13 crew-state handlers for states 1-14, walk/turn/collision helpers,
  PitCrewAction, PitParkObject, PitQueueWheelText, MapBankA000Direct ...), 105 branch labels,
  21 block comments; 13 data labels (PitPalettes, PitWheelText/Vram, PitEngineSample,
  PitWrenchSample, PitDpadDirection, PitObjHalfWidth/Height, PitObstacles, PitWheelSpotX/Y,
  PitWheelPart) with pointer operands symbolic.
- Bank 10: SecretIrqSplit, AttractDrawCaption, AttractSpeech0, AttractFlashTitle,
  AttractCarSlideOut, MapBankA000Direct10; data SecretPagePalettes, AttractCaptionText,
  TitleEngineSample.
- Bank 12 EmptyActorShape; bank 15 $F3A9 generic-data note.

Inventory: review.json 807/807 scaffold entries reviewed, 641 units reviewed (0 pending);
editorial_audit pending (final acceptance only). 436 routines, 0 unnamed; 0 raw RAM operands;
0 raw absolute ROM operands; no bare @skip labels.

Verification: commentary.py verify -> byte_identical=true (after the final rebuild);
commentary.py read refreshed reading-after.asm.

Unresolved: see uncertainties.md (crew action meanings are mechanical + manual-based; auto-walk
route rules; 7:$B912 unknown; 15:$F3A9 purpose; caller-less MapBankA000Direct/10).

## Round 3 commentary pass (2026-12-02) - current-source readability complete

Map change pass-002 -> pass-003: only physical 63778 (7:$B912, 1 B) went from unknown to Code
(Static, conf 0.5, unreachable duplicate RTS inside PitStateCrewWalk). Fresh baseline prepared
(807 scaffold entries, byte-identical); round-2 notes.txt/progress/uncertainties carried whole.
- Invalidated: only the `unk 63778` note (and its stale "next routine starts at $B913" wording).
- New: local label `unreachable_rts` + block comment at 7:$B912 stating the low-confidence code
  classification; uncertainties.md entry rewritten (no ROM bytes remain unknown).
- tools/cmt.py: banner says pass-003; a notes `lbl` on a bare region start now keeps it a local
  label (so the 1-byte region does not split PitStateCrewWalk into a new routine).
- Carried edits re-checked: rebuilt byte-identical; every other region/key unchanged.
- Pending review: none (807/807 entries, 641/641 units reviewed). Concrete-inconsistency scan: no
  stale unknown/unclassified wording in source, 0 raw RAM/absolute ROM operands, 0 bare @skip,
  0 placeholder routine names. editorial_audit left pending for final acceptance.

Verification: commentary.py verify -> byte_identical=true; commentary.py read refreshed
reading-after.asm.

## Round 4 commentary pass (2026-12-02) - current-source readability complete

Map change pass-003 -> pass-004 (824 regions): region granularity and wording only, no byte-kind
change. Round-3 notes.txt/progress/uncertainties carried whole; fresh baseline built byte-identical
before edits. Invalidated/updated only the affected records:
- Banks 0/1: region notes for Bank00_PcmScene1, Bank01_PcmScene2, Bank01_PcmScene3 (scene 1/2/3 voice
  clips from the ScenePcm tables; packed 4-bit format per PlayScenePcm, noting the map's 8-bit wording).
- Bank 6: bank header note plus `data` notes for all 17 screens (MapScreen0-6 = track intro maps by
  TrackId with TrackNameTable names; SceneScreen1-5 = post-race backdrops; CockpitQualTop/RaceTop/
  Bottom; TrackPreviewMap01/2), labelled at their bank-relative $A000-window addresses. The "never
  mapped" style wording is gone.
- DrawCockpitScreens pointer immediates now #</#> the bank-6 labels; DrawRleScreenPair header fixed
  (one stream decoded into both nametables); SceneParamA/B/C renamed SceneScreenBank/Hi/Lo; "Scenes 1-3"
  comment corrected to 1-5; MapScreenLo/TrackMapPtrLo notes point at the bank-6 labels.
- Neutral reachability wording: 12:$A253 IntroNmiUnused -> IntroLoneRts; 7:$B912 label
  unreachable_rts -> duplicate_rts; "never runs" removed (no reference found; reachability unknown).
  No other source text claims non-use merely from a missing caller.
- tools: cmt.py banner pass-004; a `data` note whose name equals a map label now replaces that label
  (and its one-line map comment) with an .org'd label. cmt_review.py: continuation-region summaries
  include the block comment at the region start.

Inventory: review.json 824/824 entries reviewed, 658/658 units reviewed; editorial_audit pending
(final acceptance). Scan: 0 raw RAM / absolute ROM operands, 0 bare @skip, 0 placeholder names.
Verification: commentary.py verify -> byte_identical=true; commentary.py read refreshed reading-after.asm.

## Round 5 commentary pass (2026-12-02) - current-source readability complete

Map change pass-004 -> pass-005 (824 regions, same scaffold): only the evidence/comment text of regions
808-828 changed (L-012 a-d). The full round-4 commentary/ is preserved in analysis/round-4/commentary/
(tools in analysis/round-4/tools/), diff-checked identical. A fresh baseline was prepared and the
round-4 notes.txt/progress/uncertainties were carried whole (keys are bank:CPU = physical identity).
The carried build was byte-identical; its only text change came from the new map comments on the
three PCM regions.
- Rechecked carried text against the new map comments: bank-6 MapScreen0-6 notes already say track intro
  map / TrackId N (the data notes replace the map's one-line comments); SceneScreenBank/Hi/Lo names are
  in use; 7:$B912 duplicate_rts wording is already neutral.
- L-012(e): PcmWaitLoop header now "Busy-wait PcmRate iterations" (was GaugeShapePtr); the obsolete
  bank-0 sentence about the map's 8-bit wording is removed; the uncertainties.md PCM item is closed.
- tools/cmt.py: banner pass-005.

Inventory: review.json 824/824 entries reviewed, 658/658 units reviewed; editorial_audit pending.
Scan: 0 raw RAM / absolute ROM operands, 0 bare @skip, 0 placeholder names; 436/436 routines named.
Verification: commentary.py verify -> byte_identical=true; commentary.py read refreshed reading-after.asm.

## Final acceptance — editorial audit (2026-12-02, pass-005)
- Findings F1-F10 fixed via notes.txt + tools/cmt.py build (see commentary/editorial-audit.md); 18 new data labels.
- review.json: 824/824 entries reviewed, 676/676 named units reviewed; editorial_audit = reviewed with findings.
- `commentary.py audit` -> ok, byte_identical=true, reviewed_regions 824, reviewed_units 934 (commentary/audit.json);
  reading-after.asm refreshed.
