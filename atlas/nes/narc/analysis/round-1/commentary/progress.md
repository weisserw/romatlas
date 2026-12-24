# Round 1 commentary handoff

Pass-001 verified input. Frozen baseline and phase1-state match maps/current.json and analysis/state.json (SHA-256 59e9fddf65f2609d8065e632137523c99f909937ace4cb89b62b7c64cdb2bf9a). No incoming or newly promoted lead IDs.

All 1,070 scaffold entries assessed across the header and four PRG pages. [Review](review.json) has 1,243 unit records including continuations and subtables. [Source](source/game.asm) covers all 19,819 instructions, the other classified bytes and boundary notes on all five unknown ranges. No classified ranges deferred. Final editorial audit pending.

The pass combines hand-authored entry, RAM, data and mechanism notes with control-flow assisted branch naming. Direct destinations and memory operands are symbolic. Branch names generally describe local effects or tests, with shared continuations named for their use. Some names are necessarily mechanical, especially on minor paths. Numeric immediates remain for local arithmetic, selectors, graphics and timings. No CPU or physical address suffixes intended. Indexed displacements denote positions within arrays. The comparison copy is frozen. The scripts and specifications in analysis are historical working records, not an update procedure for edited source.

Examples include InstallBankCalls and the replicated reset mapping, MergeColumnAttributes and its two-bit field masks, ReadSpawnList and half-indexed costs, DrawActorFrame and the hidden tail marker, and StepEffect with the packed reload interval. [Uncertainties and redirect](uncertainties.md) covers the six unclassified bytes, shared storage and table limits. No structural changes made.

Final [verification](../analysis/commentary1-verification.json) byte-identical with input SHA-256 721be1420476d69359f0695b92cb998add9b7e09d765e322c9660e20d9e3609b. Refreshed [reading copy](reading-after.asm) after verification. All source locations present and in bounds. Ready for redirect.

## Final editorial acceptance on pass-001

Reused the full routine and data review. Checked branch targets, constants and the five residual boundaries against [r1-tail](../analysis/redirect/r1-tail/handoff.md). Corrected stale source links that landed before their regions. All region starts now follow physical page order, and internal unit links land on local labels. Updated [uncertainty references](uncertainties.md).

Named alternating frames by facing and pair position, including the short figure's seven pairs. Clarified the ordinary and contact variants, the wrapped contact interval, the frame terminator and remaining OAM slots. Distinguished route offsets from the group handler selector. Replaced ambiguous branch names for movement, index arithmetic, screen return and helper results. Uninterpreted selectors and local numeric arithmetic remain literal.

Final commentary audit passed for all 1,070 regions and 1,243 units. [Fresh verification](verification.json) reproduced the input byte for byte with the SHA-256 above. The [reading copy](reading-after.asm) includes the edits. No pending source review. Structural classification remains incomplete at 131,082 of 131,088 bytes, with all six residual bytes explained and retained. No map changes or new leads.
