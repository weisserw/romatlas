# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round one in progress
Local stage notes under analysis/notes1 cover PRG banks zero, two through six, eight, ten and twelve through fifteen. Remaining paths are seven and nine, shared operand names, data, source application, review and verification.

## Round one handoff, pass 001

Completed the current-source review of all 1,115 inventory entries, including 38,025 code bytes, 224,122 classified non-code bytes and explanatory boundary notes for 13 unknown bytes. [Review inventory](review.json) contains 1,338 unit records across 651 names, including spans split by evidence boundaries. The [buildable assembly](source/game.asm) uses context-specific zero-page aliases, named RAM arrays, constants, hardware ports, bank switches, dispatch destinations and local stage explanations. Numeric operands remain where they express counts, coordinates or immediate arithmetic. Binary data stays local. The [reading copy](reading-after.asm) is refreshed.

I checked the following paths in the reading copy. Source line numbers in game.asm are two lower.

- Lines 3692–3719 and 16349–16376 connect the script header, yield convention, split opcode table and bank nine action displacements. SeekSlot at 16607 explains approach and reversal on each axis. PhaseVelocity at 17844 covers three sample planes, phase wrap, scaling and sign inversion.
- ScaleSigned at 4657 covers parity correction in the difference of squares. DrawFlightActor at 5247 follows depth to a frame and sprite grid. CheckFlightHits at 5491 compares screen boxes and resolves an impact.
- RunAudio at 9228 and TickVoice at 9617 follow request ownership, duration, ties, slides and per-channel hardware updates. AudioPrograms at 14245 summarizes the bank eleven format.
- BuildColumn at 10069 and MergeColumnAttributes at 10383 explain tile and attribute wrapping. ScanSpawnCells at 14344 distinguishes the eight and seventeen probe budgets, bucket bounds and record marker. DrawGrid at 13796 covers clipping, paired fields and OAM stride.
- UnpackStream at 20489, ReadCopyAddress at 20617 and ReadBits at 20656 cover literal and indexed tokens, variable-width addresses, length, first-token constraint and separate RAM and PPU copy paths. ProbeBelow at 21949 and IntegrateSlot at 22548 explain the movement and contact dependencies.

[Verification](verification.json) passed with byte_identical true. Source SHA-256 is 28e904c11347fc748bebcf0f8ac17f4b7df76cb9ad37d6a8500eac8ab8879733. [Remaining ambiguity and redirect questions](uncertainties.md) concern the isolated bytes, mixed resources and tentative game meanings. No current-source ranges are deferred. No classification, emulator reachability or toolkit changes. The [toolkit report](../analysis/toolkit-issues.md) retains NES-01 with its workaround. Final editorial acceptance remains pending.

## Final editorial acceptance, pass 001

[Editorial review](editorial-audit.md) supersedes the pending status above. [Audit](audit.json) passed with all 1,115 entries and 1,338 unit records reviewed. Refined flight RAM names, directory scopes, packed boundaries and individual unresolved notes from the redirect evidence. [Fresh verification](verification.json) was byte-identical and [reading copy](reading-after.asm) refreshed. Source SHA-256 is 35346b99ac8eec257738f15e473fe85f96939cbd199449950e4b984c09d36bee. No remaining editorial ranges. Thirteen bytes remain unclassified.
