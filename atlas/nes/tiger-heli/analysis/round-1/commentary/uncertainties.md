# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* [Audio boundary](source/game.asm#L5660) covers fixed PRG2 file $5E03, CPU $DDF3, slots [0,1,2,3]. The release command jumps to NextVoice. The sixteen words selected by [AudioDispatch](source/game.asm#L5590) resolve to header reload, register commands and release paths. None supplies an entry to the intervening $60 before AssignChannels. Its one-byte RTS interpretation is plausible, as is a leftover byte. For redirect, compare the control and stack contract at this boundary with neighboring return tails and check for independent address formation. A missing natural visit alone does not decide this.
* [ReadPatternSample](source/game.asm#L406), [ContinueAttackScan](source/game.asm#L2329) and [JumpToRetireEffect](source/game.asm#L2522) describe mechanical effects without asserting original callers. [PaletteAddresses](source/game.asm#L3109) repeats the base loaded by InstallDefaultPalette four times. Selection remains unclear. The demo samples inside terrain are an overlapping read, with no new physical class implied.
* [SecondPlaysAlone](source/game.asm#L3336) uses Y for a units write after an X-indexed borrow. The release code after [StartNote](source/game.asm#L5762) indexes claims and output registers differently. Intended behavior is uncertain. [TypeChecks](source/game.asm#L8404) has eleven bytes before FireEnemyShot despite a twelve-comparison bound. [TypeScoreIndices](source/game.asm#L8483) has 71 entries for 72 action IDs. Whether type 71 reaches the score path remains open. Neither indexed read establishes another stored table entry.
* Activity bits have context-dependent meanings. Helper attachment, bomb animation and scripted object movement reuse flag tests. Names describe common operations and individual comments explain slot-specific uses. Exact object identities, names of musical pieces and original screen artwork assignments are unresolved.
