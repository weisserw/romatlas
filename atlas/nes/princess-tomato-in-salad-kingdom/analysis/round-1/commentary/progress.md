# Commentary progress

Prepared verified baseline. All semantic review entries are pending.
Round 1 commentary underway. analysis/editor.py indexes verified baseline. audio.notes, effects.notes, title.notes, play.notes and ram.names cover switch banks 11,13,14. Fixed bank C000-EFCF, data, source integration, inventory and verification pending.

## Round 1 · pass-001c · handoff

Completed current-source readability for all 696 scaffold entries (563 code, 131 data, one text, one explained unknown). The inventory records 1,064 unit spans, split at scaffold boundaries. All 11,113 classified instructions are covered. Source uses 1,518 control labels, 615 code explanations and symbols.inc for variables, scratch aliases, table bases, flags, counts and mode constants. Earlier pending notes above describe intermediate states only. No classified ranges deferred. Final editorial audit remains pending.

Manual review used instruction and target listings from analysis/editor.py, the phase-1 resource evidence and the physical ROM tables including return-minus-one targets. The notes and analysis/annotate.py record integration for this baseline only. The maintained files are source/game.asm, source/symbols.inc and review.json. Do not replay the scripts over carried work. The index and sources distinguish the low-window sound bank 11, interface bank 13 and play bank 14 from fixed bank 15 (MMC1 register units with physical pairs in review.json). In particular the reset call to $8000 starts audio and gameplay calls there enter a scene.

Examples in game.asm include DispatchEffect near 1595, SubmitPassword near 4337 paired with ShowPassword near 11680, ChooseWallStrips near 7834, DecodePatterns near 10904, OpenMessage near 12247, CheckCapacity near 15268 and DrawSprite near 16264. See uncertainties.md for residuals and the redirect question. All direct transfer targets and non-immediate addresses have symbolic operands. Ordinary literals remain for local values and uncertain content.

Preparation, integrated source, contextual naming and final handoff verifies passed byte-identical. Latest verification.json records game.asm SHA-256 8b889f9026a93cc22d8a64b5fe28028246ed9e93807405941adac56863ebb623 and symbols.inc 85b8e322b84542b5b2b5ecb508e08a3a41c7b31160fbdf0951765474c47d83d9. Refreshed reading-after.asm. Frozen state and map match the live phase-1 inputs exactly. No new gameplay, classification or reachability claims. No toolkit issues found.

## Final editorial acceptance · pass-001c

The [audit](audit.json) passed for all 696 regions and 1,064 unit spans. It refreshed the [verification report](verification.json) and [reading copy](reading-after.asm). The final assembly SHA-256 is a231aa508954482fd440ddccbd09901c34079361f17363b14515e93d9537422b and symbols.inc SHA-256 is 6b22cbfc86e69be82d6ad5fd3d7cf904f42c8abe764db41885cd3dd20424ec65. These supersede the earlier commentary hashes. Source and reading copy line positions were preserved for existing evidence.

Reviewed the [R1 redirect](../analysis/redirect/r1/review.md), artificial routes and corresponding code. MeasureCreditLine increments Y before comparing FF, so the separator is copied and only the spacing byte is skipped. Clarified the independent screen limit and final card, one-based rival rows, score limits and stationary motion return. Named the staff text pointer and timing, priority and meter constants. The source tree and reviewed inventory are authoritative. Integration scripts are single-use history. No further editorial gaps identified. The single structural unknown remains explained in [uncertainties](uncertainties.md). No toolkit issues found.
