# Commentary03 → redirect

Full current-source readability complete for pass-003; ROM remains incomplete.262152/262160classified (rounded100.00%),8unknown bytes in5bank2 ranges. No classification or runtime changes. Final editorial acceptance is separate and pending.

Reviewed all765full-ROM scaffold entries:527Code/29642bytes,233noncode/232510bytes,5unknown/8bytes. Reused223+154prior algorithm units, added190functional/control units;567algorithm reviews plus24bounded structures in review.json. No pending readability intervals. Full assessment: [round-3/readability-assessment.json](round-3/readability-assessment.json); exact reconciled inventory/frontier and new unit records in round-3. All source locations refreshed, including legacy inventory aliases; source annotations explain meaningful mechanics and uncertainty.

[Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json), [units](../commentary/units.json), [progress](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md). Fresh [verification](../commentary/verification.json) byte-identical; sourceSHA256 `919650f07187e9d7f440d628fece8720305845aa5c68805cdd7dcbca22a57aa3`. Map/state/baselineSHA256 `669c7b217752a5c43b7ef61cc050ccde83f801bf5064f1a9a3e47e4135672d17`. Input ROM/configured binary unchanged. Entire prior commentary/source/history preserved under [round-3/commentary](round-3/commentary), prior sourceSHA256 `1eaf47b62c2d1c47f192cf7676d423e6df6595436f1cf8c429ff05ffa8987dfd`.

Key source changes: descriptive light-scan/selection/score/story/highscore/progression/audio-test contracts; bank8 five-slot opening/state/NMI interface; audio software bit20 suspend/resume with hardware restore; scene queue/metatile/palette/background services in all three pairs; historical weapon/title/score/gameplay/ending/NMI islands. Highscore selector wraps modulo27; B1scratch template, glyph/Y/X arrays and ascending insertion mechanics explained. Corrected stale actor spawn/unwind, flipped OAM tail, intro/player initialization, stage2 patch, trigger helper and audio-test dependencies; context-local scratch names avoid bonus/ending/highscore alias leakage.

Historical stored JSR0000 slots have unresolved original targets and runtime use; obsolete/overwritten external callees do not become current working services. Copied reset bootstrap JMP suffixes are stored code without any post-mapper-reset fetch claim. Mixed5779..7410 is not all graphics; scene tails share formats but differ in exact bytes. Generic noncode retains unresolved schemas/consumer meanings; no invented labels/classification.

Exact residuals, half-open physical bank2:
- 45E0..45E2:C6 16, possible operand after tile run before independent C5D2.
- 4E0E..4E10:20 55, incomplete historical call before ascending tile rows.
- 4E30..4E31:C3, old operand versus overlay tail before historical JSR8000.
- 500E..5010:AD12, incomplete historical absolute load before tile matrix.
- 5324..5325:03, branch operand versus overlay tail before historical ending JMP.

Source notes state these alternatives without decoding/classifying them. Redirect can combine independently supported homologous branch/instruction contracts and exact overlay alignment to discriminate a narrower role. No terminal rejection review or exhaustion claim is made. Preserve current accepted islands and prior investigation history; avoid a whole5010..7410 inference. Old90frame-stall premise is superseded by redirect02's saved successful stage5->1/round1->2 countdown continuation; reuse scenarios/provenance rather than replaying unchanged routes.

No new toolkit issues found; sole existing NES-PERIPHERAL-01 is the documented Zapper-input missing feature; zero confirmed/suspected bugs or readability blockers. [Toolkit report](toolkit-issues.md). No toolkit edits, archive, cleanup, publication or delegation. Scratch224KiB/free25GiB. Final targeted editorial audit remains for coordinator's later acceptance gate.
