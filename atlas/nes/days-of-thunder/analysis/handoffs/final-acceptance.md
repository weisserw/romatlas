# Final acceptance — Days of Thunder (NES, MMC3)

Date: 2026-12-02. Status: **COMPLETE** (final editorial audit passed; byte-identical verification).

## Checkpoint
- Final checkpoint **pass-005**: maps/pass-005.json == maps/current.json == analysis/state.json
  (sha256 6f341fbad78f8e637ec33d82ff2214dfeb14a4ef9af6e75204a6870c42d6b616); generated/pass-005;
  analysis/pass-005-verification.json. Map not modified at final acceptance.
- ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- input/game.nes unchanged (sha256 a5c38e93...f2d5c6).

## Editorial audit
- Result: **pass**. `python3 /root/romatlas/scripts/commentary.py audit <workspace>` -> ok=true, byte_identical=true,
  reviewed_regions 824, reviewed_units 934, editorial_audit=true ([commentary/audit.json](../../commentary/audit.json));
  reading copy commentary/reading-after.asm refreshed.
- Record: [commentary/editorial-audit.md](../../commentary/editorial-audit.md); review.json editorial_audit = reviewed
  with findings F1-F10.
- Fixes (notes.txt + rebuild, no byte changes): wrong RAM symbol DamageBlink -> DamageLight6Level; aliased sort
  operands -> RaceOrder/DrawOrder; swapped DashSpriteY/DashSpriteTile; ProjTemp pointer bytes split into
  ViewRecordPtr/ShapeTablePtr/ShapeRowNear/ShapeRowFar; menu VRAM ring aliases (VramReqType/ArgHi/ArgLo,
  AttrShadow); 10 dangling symbol names and 45 raw labelled addresses in comments; raw immediate pointers
  symbolised with 18 new data labels (RLE screens, palettes, ticker messages); stale "no static caller" notes
  corrected (Mul16x8, Div16, QueueBlank3, DrawRleScreenAndClear); DrawTitleBackdrop -> DrawMessageBackdrop.

## Verification
- `commentary.py verify`/`audit`: byte_identical=true (fresh, after final rebuild).
- `romatlas map validate` on maps/current.json, analysis/state.json, maps/pass-005.json: ok.
- Fresh `romatlas generate` + `romatlas verify` of maps/current.json (in scratch, then removed): byte_identical=true.

## Residual uncertainties
Classification confidence (structural):
- Lone RTS bytes 7:$B912 and 12:$A253: Code, Static, confidence 0.5 (code vs pad not discriminable; reachability unknown).
- Caller-less code kept by structural contract: MapBankA000Direct (7:$BFB8), MapBankA000Direct10 (10:$B81E).
- 15:$F3A9-$F3BA (18 B) generic data, purpose unresolved.
Semantic unknowns (meaning, not classification) — see [commentary/uncertainties.md](../../commentary/uncertainties.md):
- pit crew roles and auto-walk rules; post-race scene meanings (inferred from CutsceneSelect logic); PerformanceA/B
  game meaning; AttractCaptionText wording; in-game effect of the "DAZE" secret code; content of
  Bank10_DashboardScreen/Bank12_MessageBackdrop; QueueBlank3 purpose; VramReqAttrRow $A1ED source bank;
  whether RaceSpritePalettes has a 10th entry; format-level roles of data banks 3, 4, 5, 8, 9.

## Gameplay coverage (analysis/scenarios.json)
13 of 14 milestones visited: boot/title (S-001), intro + qualifying (S-002/003), qualifying finish -> preview (S-004*),
race with AI (S-005), race end/results/standings (S-006*/007*), pit stop (S-008*), final race -> ending (S-009*),
later tracks (S-010*), time-trial branches (S-011*/013*), bank-6/bank-1 runtime sightings (S-014*)
(* = RAM-patched/artificial route). **S-012 natural unpatched race finish: deferred** (needs a full 12-lap manual
race; S-006 exercises the same race-over/results path).

## Toolkit
[analysis/toolkit-issues.md](../toolkit-issues.md): TI-001 (emulator.input parameter mismatch), TI-002 (static
discovery stops at JSR), TI-003 (trace aggregation cost); no new issues at final acceptance. Toolkit not modified.

## Not done (by instruction)
No archive/publish/cleanup of the workspace; scripts/archive.py not run. scratch/ empty.
