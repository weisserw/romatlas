# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Fixed pair $1CA10–$1FF93 inspected. Range notes in ../analysis/cnotes.txt. Pending all switchable code, data, symbol application, review records and rebuild.
Pair 0 code notes complete. Remaining switchable pairs 1–5, data and application.
Pairs 1–2 inspected. Remaining code in pairs 3–5, all data, assembly naming and verification.
All PRG instruction ranges inspected. Remaining all data notes, naming, source application, review inventory and verification.
All data inspected, including header, fixed trailer and unknowns. All data summaries drafted in ../analysis/cdata.txt. Remaining symbol application, source checks, inventory and verification.

## Round 1 close • pass-001

Completed the current-source read-through and edits, with no deferred classified ranges. [Assembly](source/game.asm) and [reading copy](reading-after.asm) cover the iNES header, all mapped code in PRG banks 0–5, 7, 9, 11, 14 and 15, every data and padding range, all 32 physical CHR slices and both unknown intervals. The 1,109 inventory entries reference 1,058 distinct reviewed units, including routines spanning multiple provenance intervals. [Review](review.json) retains the original partition, evidence and execution views. Its editorial audit remains pending final acceptance.

All 19,848 decoded instructions retain their original encodings. The assembly now uses 793 symbolic words, 2,954 labels, named object arrays, shared RAM aliases, field offsets and hardware and control constants. Examples include the bank-switch retry, NMI queue, stage streaming and gravity collisions, display and audio bytecode, password conversion, demo routing and sprite grid rendering. Object names describe their measured handling. There is no claim to a character identity, exact playback length or natural selection of all static entries.

[Fresh verification](verification.json) rebuilt all 393,232 bytes identically with SHA-256 0c38fe5bf1d049b868f4d746cf804b18852ad8b2724c58603bed85e22418c0d6. The reading copy was refreshed afterward. Physical review ranges, source locations, source hash and inventory coverage were checked separately. No toolkit or phase-1 map changes.

[Uncertainties](uncertainties.md) documents the two three-byte candidates at $1E699 and $1FFED, the static paired-contact path, biased array bases and the questionable $CCCC service precondition. Whole-ROM classification is still incomplete. These are interpretation limits and redirect questions. No current-source readability work is pending.

Local editing records include [routine notes](../analysis/cnotes.txt), [data notes](../analysis/cdata.txt), [symbols](../analysis/csymbols.txt), [field names](../analysis/cfields.txt), [branch refinements](../analysis/cbranches.txt), [inspection](../analysis/cview.py) and the [pass-001 edit script](../analysis/capply.py). Preserve this edited source as authoritative. The script is specific to pass-001. For a changed map carry by physical interval, rechecking its dependencies and preserving a full prior copy first.
