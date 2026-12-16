# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 readability complete

The preparation above was the initial state. All 1,220 physical regions now have source locations and summaries, including the four explained unknowns. The 1,694 unit records include segments of routines crossing the evidence boundaries. Checked that code segments cover all 31,238 classified instruction bytes and all recorded locations exist. No classified ranges are deferred. Final editorial audit remains pending.

[Source](source/game.asm) and [reading copy](reading-after.asm) cover the title and stage editor, duel, driving, interiors, six area banks, shop, arena, fixed audio and engine services, and all 16 physical graphics groups. Scene-specific names distinguish RAM overlays. Calls and branches reference symbols in the mapped bank. Task entries, screen sources, menu choices, strings and palette records are visible at their consumers. The driver and rival routines explain fixed-point motion, contact and terrain changes. The route worker documents the shared request states and 51-node frontier. Remaining interpretation limits and redirect questions are in [uncertainties](uncertainties.md).

[Verification](verification.json) passed after the combined edits and again at handoff, including the final source digest 0f1852b269a5d9b86c8828df41bf2dad5c11dd881c718598d13ffc5cb284ba4a. The reading copy was refreshed after verification. Input, map and phase-one evidence were preserved. The local round-one editing helpers under analysis are tied to this frozen baseline. Reuse the reviewed source for later edits rather than replaying those helpers over newer work.

## Round 1 — final editorial acceptance

After redirect and coordinator review, the [targeted editorial checks](editorial-audit.md) corrected the identity of the DMC stream crossing $E000 and clarified the separate engine loop operands without shifting source references. The [final audit](audit.json) passed with all 1,220 regions and 1,694 units reviewed, a fresh byte-identical rebuild and refreshed [reading copy](reading-after.asm). Final assembly SHA-256 is 26ad8121b0a8f2c63b000888b87c22d9f04587446446e5c87be16ebc3e0a1687. No editorial work is pending. Classification remains incomplete at the same four isolated file bytes, $05957, $09928, $19781 and $1C117. The original input, accepted map and phase-one store are unchanged.
