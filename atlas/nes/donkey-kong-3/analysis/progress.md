# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 001 disassembly in progress
Baseline verified: [baseline-verification.json](baseline-verification.json). Saved static graph checkpoint in state.json: 42 regions, 19395 classified bytes; ROM unchanged.
ROM classification: 78.87% (19395 / 24592 bytes classified; 5197 bytes unknown).
Natural round 01 visited with A/up spray. Practical script-cursor round shortcuts in progress. Initial server exited 143; cause unknown (environmental interruption, no demonstrated toolkit defect). Recovered all successful annotations from saved RPC log. Phase is ongoing, not exhausted.

## Round 001 — disassembly complete; commentary next
ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

69 evidence-backed regions: code10,793, data5,607, CHR image8,192. Physical banks (8 KiB): PRG0 code6,951/data1,241/unknown0; PRG1 code3,842/data4,350/unknown0; header data16; CHR image8,192/unknown0. All ranges carry structural evidence and Static provenance. Retained execution evidence covers at least1,568 unique ROM opcode starts across natural/artificial scenarios, a separate lower-bound metric.

Validated internal state [state.json](state.json) and portable map [current.json](../maps/current.json). Fresh checkpoint [pass-001](../maps/pass-001.json), [verification](pass-001-verification.json), [source](../generated/pass-001/game.asm): valid, byte-identical true. ROM SHA256 unchanged. Baseline also verified. No unknown bytes remain; full current-source readability/editorial audit pending, so overall workflow incomplete.

Gameplay: natural title/Start/round01 and spray/up; practical corrected state3 shortcuts visited intact yellow R02, grey R04, blue R15 and GAME OVER. Failed state4 shortcut retained and superseded. All three arena layouts covered; ending unavailable as distinct target (booklet and local script loop), not claimed observed. Recipes/results/snapshots in [scenarios.json](scenarios.json); research [gameplay.md](gameplay.md).

No toolkit issues found; no blockers. [Persistent toolkit report](toolkit-issues.md). Initial serve interruption143 cause unknown; successful evidence recovered; no baseline rerun. No toolkit edits, archive/publication, ROM edits or workspace cleanup. All analysis artifacts retained locally.

Next phase: full current-source commentary using [disassembly-round-001.md](disassembly-round-001.md), then structural/editorial rejection review as required. Phase status: round001 disassembly complete; commentary pending; redirect not invoked by this worker.

## Round 001 — commentary complete; independent review pending

Full current-source readability completed across all 69 regions / 24,592 classified bytes, with descriptive routine/branch and RAM/object/hardware names, routine/control/data explanations and honest unresolved meanings. [Handoff](commentary-round-001.md), [source](../commentary/source/game.asm), [review inventory](../commentary/review.json): 69 reviewed scaffold entries and 258 reviewed routine/structure units. No readability ranges remain deferred. Final editorial audit remains pending.

Fresh final [verification](../commentary/verification.json) byte-identical=true; ROM SHA256 unchanged. [Reading copy](../commentary/reading-after.asm) refreshed. Concrete structural question retained for independent review: CPU [$CE3B,$CE52), physical [3659,3682), is classified Code but consumed as platform interval triples; see [uncertainties](../commentary/uncertainties.md). Classification still reports 100%, but this question requires assessment before editorial acceptance. No redirect/audit/archive/publication/cleanup performed; no toolkit edits.

## Round 001 — redirect complete; two structural corrections ready

Independent static research found two localized Code overdecodes: platform triples physical[3659,3682) (23bytes) and plant target X table physical[8731,8732) (1byte). Full proposed table scopes[3659,3719) and[8731,8736). Current map unchanged:24592 classified/0 unknown; proposed24 Code->Data corrections await independent disassembly. [Handoff](redirect-round-001.md), [research](redirect/r001-platform-20261204/findings.md), [leads](leads.json) R001-L004/L005 ready. Current source control/boundary and connected consumer audit completed; no new actionable unresolved structural avenue found. Overall workflow remains incomplete pending disassembly review, refreshed commentary and final editorial acceptance. No ROM/source/map/toolkit changes, cleanup or publication.

## Round 002 — disassembly complete; commentary next

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Independently verified R001-L004/L005 and corrected24 Code->Data bytes; zero newly classified.69 regions: Code10769/Data5631/Image8192. Physical8KiB PRG bank0 Code6928/Data1264/Unknown0; bank1 Code3841/Data4351/Unknown0; header Data16; CHR Image8192/Unknown0. Exact unknown complement[]. Static provenance retained; execution coverage lower bound1568 opcode starts unchanged, including prior artificial scenarios.

[Handoff and primary evidence](disassembly-round-002.md), [fresh verification](pass-002-verification.json), [checkpoint](../maps/pass-002.json), [source](../generated/pass-002/game.asm). Saved/validated state/current map; byte-identical=true, ROM SHA256 unchanged. Prior commentary source preserved in entirety for next commentary archive/rebase; fresh full current-source commentary and final editorial audit remain pending. Overall workflow incomplete; no terminal-exhaustion claim. No unchanged gameplay replay, toolkit/ROM edits, archive/publication or cleanup. [Toolkit report](toolkit-issues.md): no toolkit issues found; no blockers.

## Round 002 — commentary complete; final editorial acceptance pending

Complete current-source readability across 69 regions / 24,592 classified bytes; 69 scaffold entries and 258 units reviewed, no deferred ranges. Prior entire commentary preserved under round-002 before fresh supported preparation. Updated complete 60-byte platform interval and 5-byte plant-X tables, dependent aliases and source boundaries; reused valid physical-range review everywhere else. Full source inventory agrees with fresh scaffold. Former structural concerns resolved; zero-player-X fallthrough remains documented behavior uncertainty. [Handoff](commentary-round-002.md).

Fresh [verification](../commentary/verification.json) ok=true, byte-identical=true; ROM SHA256 unchanged. [Reading copy](../commentary/reading-after.asm) refreshed. Final audit remains pending; no redirect, toolkit/ROM edits, publication, deletion or cleanup. Overall workflow incomplete pending final editorial acceptance.

## Round 002 — redirect complete; final editorial correction ready

Input pass-002 unchanged:24592 classified/0 unknown; exact complement[]. Accepted24 Code->Data corrections and current69-region/258-unit readability credit remain sound. [Handoff](redirect-round-002.md), [research](redirect/r002-target-20261204/findings.md). Zero-X behavior followed through direct X writers and caller; natural reachability remains honestly unresolved without affecting bounded Data interpretation. No repeated unchanged experiments or complete source reread.

R002-L006 ready for final editorial acceptance: correct ChooseEnemyTarget summary's claim that plant search wraps; LDY04 makes following BEQ untaken and falls into selecting4 without retesting its flag. No structural/map change or next disassembly cycle needed. Overall workflow incomplete pending final editorial review/verification. No ROM/source/map/toolkit mutation, publication, deletion, cleanup or archive.

## Final editorial acceptance — complete

[Handoff](final-editorial-handoff.md): all69 regions/258 units reviewed, no deferred readability ranges. R002-L006 independently verified and corrected in source/review prose; stale baseline symbol comment corrected. Supported [final audit](../commentary/audit.json) passed ok=true, byte_identical=true, editorial_audit=true; reading copy refreshed. ROM unchanged; classification100%/unknown0. Zero-X natural reachability and finer semantic meanings remain explicit limitations, not readability gaps. Classification/fidelity/readability acceptance does not imply full execution or hardware compatibility. No archive execution/publication/cleanup/deletion/toolkit edits.

## Coordinator terminal verification — workflow complete

Two sequential phase rounds and final editorial acceptance have reached the whole-ROM complete terminal handoff, supported independently by current evidence, not merely orchestration completion. ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown). Final pass-002: Code10769/Data5631/Image8192; 69 evidence-annotated regions; 69 reviewed regions/258 units; fresh byte-identical final audit. No ready lead, blocked work or deferred readability range. Natural reachability/semantic limits remain explicit.

[Coordinator final handoff](coordinator-final.md) and [current-state verification](coordinator-verification.json) record requirement/gate evidence. Internal/current/checkpoint/frozen maps agree, ROM and audited source identities match, internal/portable map validation passes. Inspected archive.py contract; [archive-options.json](../archive-options.json) selects additional final handoffs/research and classifies duplicate/template omissions with zero unaccounted Markdown. No archive execution, cleanup, deletion, publication or toolkit edits. No toolkit issues found.
