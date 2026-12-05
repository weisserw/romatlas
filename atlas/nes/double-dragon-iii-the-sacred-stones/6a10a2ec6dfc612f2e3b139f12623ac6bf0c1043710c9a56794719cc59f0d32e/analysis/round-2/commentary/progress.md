# Round01 commentary in progress

Prepared from pass-001-disassembly, map SHA256 58b3650f0f49c6d3d6a4a51359b76b4a903cb42693591ca74483838dd6ef96ee. Preparation independently verified byte-identical source. Frozen before/baseline/state preserved. No prior commentary.

Current scope: all 17369 classified code bytes, 49798 Data bytes, 131072 Image bytes and explanatory notes for 63921 unknown bytes. 1165 review scaffold entries partition the ROM. Source initially has 883 classified region boundaries with generated labels and numeric operands; full code naming/behavior review remains. Exact live frontier is review.json status=pending (physical offset/length). No entries have review credit yet. Continue same phase; this is not a successful handoff.

Final editorial audit remains pending. No toolkit issues found. No structural edits, archive, cleanup, publication or input changes.

## First coherent code batch

Reviewed object update/animation/movement and pair collision mechanics in physical PRG banks 4/5, with named routine/control-flow entries and shared RAM operands. 51 routine/structure groups recorded in analysis/commentary/code-groups.json. Source rebuild freshly byte-identical after edits. Generic data and CHR inventory now reviewed with source evidence/uncertainty notes. Exact remaining entries: analysis/commentary/remaining.json and live review.json status=pending. All classified code in banks 8–15 remains pending; crossing routine boundaries in banks4/5 require residual inspection before claiming complete bank coverage. Final editorial audit pending.

## Second verified code batch

Banks8/9 now have surface collision/probe algorithms, status-row queue formats, weighted choice, opponent target/decision/action and placement explanations with bank-local names. Compact target-related bytes $04a0/$04a2/$04a4 intentionally retain address-qualified role names: bank9 uses X=0/1 for slots2/3 and shifted fields, unlike the dispatcher. This prevents an incorrect universal array-base claim. Fresh byte-identical verification passed. Exact pending frontier refreshed in analysis/commentary/remaining.json; current pending code is banks10/12/13/14/15 plus any specifically listed boundary residuals.

## Third verified code batch

Audio driver bank10 now explains command/descriptor formats, eight logical channels/four hardware channels, timed bytecode, loop/call pointers, register shadows, RAM write trampoline, envelope and pitch interpolation. Consistent audio RAM symbols added. Fresh byte-identical verification and reading refresh passed. All bank10 classified code reviewed; pending scope now code in12/13/14/15 plus full unknown-boundary review. Exact pending JSON refreshed.

## Fourth/fifth verified code batches

Banks12/13 stage-script/spawn/player-input and bank14 background decoder, PPU command queue, camera constraints, palette transitions and metasprite renderer now mechanically explained with named control flow. The stage ending flag is explicitly distinguished from natural boss defeat. Byte-identical verification passed after each coherent batch. Remaining code is fixed bank15; exact frontier refreshed. Unknown-boundary review and final consistency pass remain in this phase. No editorial audit performed.

## Round01 phase complete

All17369code bytes and the full current data/image/unknown inventory have current-source readability review. All1165scaffold entries and326meaningful units reviewed; no remaining readability ranges. Final verification byte_identical=true, reading-after refreshed. See analysis/commentary/readability-assessment.json and analysis/round01-commentary-handoff.md. Structural classification remains incomplete with63921unknown bytes. Final editorial audit remains pending; no terminal/archive acceptance claimed. No toolkit issues found.
