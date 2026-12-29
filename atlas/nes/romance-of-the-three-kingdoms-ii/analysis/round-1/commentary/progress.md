# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001, work in progress

Prepared byte-identical baseline. Interpreter tables and branch walk in ../analysis/r1vm.py covered 1,171 wrappers, 63,956 distinct decoded operations, no path conflicts, including the bank 15/16 crossing. Native notes and operand profiles in ../analysis/r1notes.txt and ../analysis/r1symbols.py. Source application and verification pending across 0..524304.

## Round 1 handoff • pass-001

Current-source readability completed across physical [0,524304). Covered the header, all 32 PRG and 32 CHR banks, native code, script and static data plus notes on the nine unresolved intervals. Inventory [review.json](review.json) has 4,192 reviewed ranges and 3,811 unit records including fragments of spanning units. Source locations checked against the physical headers. No deferred classified range. Final editorial audit still pending by design.

[Assembly](source/game.asm) and [reading copy](reading-after.asm) include boot and service gates, frame conventions, all 1,171 wrappers and their interpreted paths, masks and control destinations, message excerpts, tactical grid and ruler chain logic, video staging, sound and CHR. Examples include BuildProvinceChains, FollowCheapestHex, RenderString and CopyCheckedRecord. ConquestActions, MobilityCommands, DuelCommands and PositionCommands contain 13, 7, 4 and 6 consecutive local wrapper targets respectively. Working assumptions and redirect checks in [uncertainties](uncertainties.md). Flow-derived names and expressions supplement the hand-written routine notes. Individual gameplay intent and natural reachability remain partial.

The first source batch and refinements passed byte-identical verification. Final [verification](verification.json) rebuilt 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a from game.asm SHA-256 42ac5e069af8cf1e08f42669e683b133fa5687f0827777edead1cfdd77945c6d. Refreshed reading-after.asm. Frozen baseline and phase1-state compare equal to current map and store. Local helper files ../analysis/r1{read,vm,symbols,express,edit}.py and r1notes.txt describe the first-round transformation only. Preserve the reviewed source and inventory as authoritative. Do not rerun the transformation over later edits.
