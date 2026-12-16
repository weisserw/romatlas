# Round 2 redirect · pass-002

[Plan](plan.md) and [check](check.py), run with python3 from workspace root,
[results](results.txt). SHA-256 of analysis/state.json is
7fd1aab57ea916c118357a84aea446bfb02be033e59a698cc3dc20b2aed5efc2.
The 17,015 starts including alternate views cover exactly the mapped code.
No holes or conflicting direct targets. All 157 non-code entries have named
source blocks, including those without map labels. No unreviewed ranges in
the [handoff](../../../commentary/progress.md). The unknown-spell label is
the out-of-range index fallback at [20794](../../../commentary/source/game.asm#L20794).

Of 4,055 direct transfers, 61 need context beyond the single recorded start.
Apply the [bank contracts](../../investigation.md) only at those sites.
42 actor-pair calls or jumps use 2/3. Five bank 3 transfers instead use 0
after [room transition](../../../commentary/source/game.asm#L10936) or
[interior exit](../../../commentary/source/game.asm#L12152). Three audio
edges use 6/7. Fixed calls use 0 for room setup and world-map dialogue,
7 for shop entry/input and 4 for demo input. The [pair wrapper](../../../commentary/source/game.asm#L23927)
restores both slots after sound. Each resolves to a known start under its
contract. These are static consistency checks, not universal slot claims.
[Room copy](../../../commentary/source/game.asm#L2703) uses a sixteen-byte
stride and Y=15 down to zero. The [room handler](../../../commentary/source/game.asm#L19682)
uses separate terrain and behavior indices. Earlier [indirect and plane
checks](../r1-tail/results.txt) remain applicable. No new selector, missing
callee or evidence of execution inside data. Finer resource subdivisions
need independent endpoints and offer no current code/data correction.

File 00746, 04E58 and 0567B remain Static RTS only. The [controls](../r1-tail/handoff.md)
and [local inspection](../../r2/check.txt) support compatible stack and
independent successor entries. Indexed proximity of 04DC2 to 04E58 alone
does not show a read there. Data after other jumps is common, so a jump
alone cannot settle the role. Single-byte placement, repeated short-exit
form and bypasses together favor code over isolated constants. No direct
edge found, and forced entry would supply the missing caller artificially.

[Checklist](../../scenarios.json) already covers areas 1–9, inventory,
opponent, victory and mountain epilogue, including patched visits. The
[rank branch and restart](../../../commentary/source/game.asm#L4714) queue
room 91 hex or progress to input and reset. No independent credits entry
identified or reset observed in that route. Inconclusive guild and spell
attempts do not select any disputed path. No replay warranted.

No added or updated leads. Zero unknown bytes. Final editorial and fidelity
acceptance remain with the coordinator.
