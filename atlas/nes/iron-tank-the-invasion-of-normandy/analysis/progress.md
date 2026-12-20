# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Pass 001 in progress
Baseline verified byte-identical (analysis/baseline-verification.json). MMC1 power-on [0,1,14,15].
## Pass 001 structural results

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal map union checked without duplicates. All 599 regions have evidence, 50 labels. Code 20270 bytes, other data including header and CHR 241890. Execution separate at 3987 ROM instruction starts (8271 bytes) of 9732 starts, including artificial scenarios. No unknown intervals. Structural pass complete pending independent review. Commentary and editorial work remain.

|Physical bank|Code|Data/image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|0|8192|8192|0|
|PRG 1|0|8192|8192|0|
|PRG 2|0|8192|8192|0|
|PRG 3|67|8125|8192|0|
|PRG 4|233|7959|8192|0|
|PRG 5|742|7450|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|698|7494|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|200|7992|8192|0|
|PRG 10|1642|6550|8192|0|
|PRG 11|314|7878|8192|0|
|PRG 12|0|8192|8192|0|
|PRG 13|776|7416|8192|0|
|PRG 14|7624|568|8192|0|
|PRG 15|7974|218|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical to input SHA-256 80765b085166240a2635a120ae6fc641011b44d49f2d3d96624ed3f507193f8c. map.validate succeeded, [internal store](state.json) saved, [current](../maps/current.json) exported and [checkpoint](../maps/pass-001.json) validated. [Generated assembly](../generated/pass-001/game.asm). No initial leads or lead IDs. [Scenarios](scenarios.json) include normal and patched execution, gains and adverse results. [Toolkit issues](toolkit-issues.md) — no toolkit issues found. Scratch 4 KiB and 23 GiB free at handoff.


[Evidence and short boundary review](investigation.md) and [gameplay findings](gameplay.md). Mode, object, cinematic, landing and audio dispatches yielded connected code graphs. Explicit effective PRG views, banked aggregate instruction fetches, repeated rows, bounded lookup arrays and CHR geometry underpin the classification. Normal controls reached the beach and equipment. RAM-assisted password routes reached the gorge, city, headquarters and fortress. Menu choice $0C reached surrender and credits. Power-station and boss shortcuts unsuccessful. Review the small static intervals in the investigation ledger during commentary. No unknown ranges to redirect at this checkpoint.

## Round 1 · commentary in progress

Input pass-001. All physical bytes mapped, no lead IDs. Review short boundaries in investigation.md. Structural acceptance pending commentary, redirect and final audit.

## Round 1 · commentary handoff

[Commentary](../commentary/progress.md) complete for pass-001, 599/599 regions and all 9,732 instructions. [Rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No deferred ranges, lead IDs or recommended structural corrections. [Static return and mixed-data limitations](../commentary/uncertainties.md) retained. Redirect and final editorial review remain separate.

## Round 1 · redirect in progress

Input pass-001 and verified commentary round 1, no queued leads. Check static boundaries and remaining progression evidence.

## Round 1 · redirect handoff

[r1-iron](redirect/r1-iron/notes.md) checked pass-001 boundaries, vectors, generic spans and progression. [Scenarios](scenarios.json) adds four artificial visits including a six-object fortified encounter. Final boss identity unconfirmed. No conflicting code evidence or actionable structural lead IDs. Zero unknown, proposed or accepted bytes. No map or source changes. Editorial and final verification pending.

## Final commentary accepted

[Editorial handoff](../commentary/progress.md) and [audit](../commentary/audit.json) after r1-iron. All 599 regions and 830 review pieces passed, fresh byte-identical verification, reading copy refreshed. No deferred ranges or lead IDs. Static saved-X caller and final boss identity remain unresolved.

## Round 1 terminal handoff

Whole-ROM structural classification and current-source editorial review complete at [pass-001](../maps/pass-001.json). The [current map](../maps/current.json), [state](state.json) and frozen commentary inputs are identical to the verified checkpoint. The configured binary accepted both store and map validation. [Pass verification](pass-001-verification.json) and [editorial audit](../commentary/audit.json) both report byte-identical rebuilds. All 599 regions have evidence, and reviewed units cover each code interval without gaps. See the [reading copy](../commentary/reading-after.asm), [review handoff](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [redirect review](redirect/r1-iron/notes.md) supports retaining the static return and skipped non-code pairs. Local stack contracts and dispatch boundaries support these decisions independently of a live caller. No [lead IDs](leads.json) consumed, produced or pending. The union of physical ROM instruction starts in ctx*.json and the four redirect trace summaries totals 4,520 of 9,732 starts (9,323 of 20,270 code bytes), including artificial routes. These later observations supplement the original checkpoint provenance. Boss identity and natural victory remain unverified. No hardware compatibility claim. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Document choices](../archive-options.json) retain the redirect review. results1.md is a duplicate staging copy of the pass results reproduced above. No archive or publication performed. Scratch 4 KiB, free space 23 GiB at handoff.
