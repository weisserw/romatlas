# Round 3 commentary complete for pass-003

Both structural inputs changed. Preserved [all Round 2 work](../analysis/round-3/commentary/) before preparation. Each input matches its new frozen copy. Carried the earlier review by physical position and decoded instruction boundaries, revisiting script continuations, changed data lengths, cross-references and new aliases.

The [inventory](review.json) accounts for 3,258 code regions (107,717 bytes), 1,444 data regions (622,734 bytes including header) and 799 unknown intervals (55,997 bytes). All 6,157 unit records have source locations. No classified ranges deferred. The final editorial audit remains pending.

The [source](source/game.asm) separates PrepareTimedEffect from its timer-only entry and SelectSpecialArea from the preceding script list. The paired motion routines explain the signed step and limit tables, the X and Y combinations and why tempIndex is reloaded. Collision entries describe the stacked vectors and cell arithmetic. Script notes include native argument counts and the credits request. Shared scratch names, conditional window assignments, unknown callers and ambiguous payloads are discussed in [open questions](uncertainties.md). Draft helpers depend on the frozen inputs and archived source. Do not replay over later edits.

[Fresh verification](verification-round3.json) matched the input byte for byte, SHA256 b0d74f4270ad5855f10224c460956f6dfe41d6673a38262ad0d37aa9ce103dd5. Refreshed [reading copy](reading-after.asm). No new toolkit issues.
