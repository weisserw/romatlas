# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

Names describe mechanical roles inferred from this image. The exact in-game terms for the contest response types, event locations, portrait IDs, score variants and some player stat categories remain uncertain. A scripted route or a named policy entry does not establish that normal play selects it. The field layouts describe accesses at their call sites. Some temporary registers have several uses within one routine, and RAM overlays differ by mode. Sequence directories, graphic pages and mixed data are documented at known consumers and anchors. A named start inside a larger binary span need not own every trailing byte. In particular, the variable-length dialogue, sprite and sound records have no claim of exhaustive internal subdivision. CHR page numbers are pattern selections.

### Questions for redirect

Preserve the six gaps from [D1](../analysis/investigation.md) and compare the following constraints with the original annotations under [evidence policy](../evidence-policy.md). All offsets below include the header.

* $01D2A–$01D2B, [source](source/game.asm#L5662). The known random-side path skips the possible comparison with carry live. Compare other threshold-to-team code and alternate entries for an independent branch contract.
* $03229–$0322B, [source](source/game.asm#L9128). The constant-return shape follows the last scene selector. Check the 22-word inline selector list against command-eight operands and neighboring pure selectors. The existing list does not name this start.
* $1402B–$1402D, [source](source/game.asm#L18556). The apparent slot nine jump is surrounded by slots eight and ten in pair five. Check the high and low nibbles reaching CallBankEntry, including register-based callers, and whether a table convention supports an empty slot independently of RAM execution.
* $14380 and $14395, [motion source](source/game.asm#L19072), plus $14503 [argument hook](source/game.asm#L19392). Both motion types two and three explicitly point to NoMotionArguments, and SkipMotionArgument calls MotionArgumentHook. Compare the exact four-handler footprints and the directory boundary to determine whether consecutive returns could be additional independent stubs. Their position after active returns is insufficient to establish an entry by itself.
