# Round 3 commentary handoff

Pass-003 baseline and frozen state match the checkpoint and analysis/state.json. Preserved all prior materials under analysis/round-2/commentary. The generated assembly delta was confined to the two former gaps at physical $3D21A and $3D684–5. Confirmed unchanged length, type, physical identity and phase evidence for 1,686 regions before carrying review. Reviewed the three new entries and their dependencies. The pass-specific carry3.py is historical and rerunning it would overwrite subsequent edits.

Surveyed the complete 524,304-byte partition and 50,614-instruction listing using prior review, a baseline comparison, checks of label locations, routine openings, long units with brief summaries, symbols and unknown notes, and targeted manual review. All 1,689 regions and 2,564 units including 1,994 code entries and continuations reviewed. No current readability ranges deferred. Editorial acceptance remains pending.

WaitVideoIntervals, PrepareShortCaptionRows and SharedNoOpReturn distinguish display work from the called and inferred returns. Corrected the CheckEnemySwap comparison, explained the six-field swap and DispatchBattleEffect selector, and distinguished effect exits, field menu branches and dialogue tests. See uncertainties.md for seven unresolved bytes and remaining interpretation limits.

Fresh verification matched SHA-256 8b783f6dfef1402fc48701b6a3490f55b7ca17e7b859d2703dff015e0f2a5854. Source SHA-256 3a0ef7c598555d3f81eeed8dfd8cc3aed6c14c632f69812f3744c71661169cc1. Refreshed reading-after.asm. No new toolkit findings. NES-01 remains nonblocking.

## Final editorial acceptance · pass-003

Accepted the current listing after the coordinator’s R3 review. Reused the reviewed partition and checked all 2,564 unit names against their source lines. Revised duplicate branch tests and tile positions, the menu frame and cursor paths, the seven-step scroll and its final reset, actor marking, wall sampling, weighted party shares and $7F tile runs. ReadMarkedActorField now explains the indirect flag check. BlinkWaitIndicator distinguishes drawing from erasing. Numbered fields still have uncertain game meanings. No readability ranges deferred. The seven bytes in uncertainties.md remain structurally unresolved.

The first audit overlapped the last source save. Checked the reported line and reran on the stable files. [Final audit](audit.json) passed for 1,689 regions and 2,564 units. The standalone verification and audit rebuild both matched the original SHA-256 above. Final game.asm SHA-256 35a29adc5987080d4290126c06101c7be5f5005883908110457e846523c2a448. Refreshed reading-after.asm.
