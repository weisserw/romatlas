# Commentary uncertainties

The [previous review](../analysis/round-1/commentary/uncertainties.md) is preserved with pass-001.

## Continuing limits

* [Audio boundary](source/game.asm#L5668) covers fixed PRG2 file $5E03, CPU $DDF3, slots [0,1,2,3]. The release command jumps to NextVoice. The sixteen words selected by [AudioDispatch](source/game.asm#L5598) resolve to header reload, register commands and release paths. None supplies an entry to the intervening $60 before AssignChannels. Its one-byte RTS interpretation is plausible, as is a leftover byte. The [redirect review](../analysis/redirect/r1-audio/handoff.md) checked stack ownership, stored addresses and comparable tails. No new discriminator emerged. A missing natural visit alone does not decide this.
* [ReadPatternSample](source/game.asm#L406), [ContinueAttackScan](source/game.asm#L2333) and [JumpToRetireEffect](source/game.asm#L2526) describe mechanical effects without asserting original callers. [PaletteAddresses](source/game.asm#L3116) repeats the base loaded by InstallDefaultPalette four times. Selection remains unclear. The demo samples inside terrain are an overlapping read, with no new physical class implied.
* [SecondPlaysAlone](source/game.asm#L3343) uses Y for a units write after an X-indexed borrow. The release code after [StartNote](source/game.asm#L5770) indexes claims and output registers differently. Intended behavior is uncertain. [TypeChecks](source/game.asm#L8421) has eleven bytes before FireEnemyShot despite a twelve-comparison bound. [TypeScoreIndices](source/game.asm#L8505) has 71 entries for 72 action IDs. The [type $47 preset](source/game.asm#L7818) retains the ID. A fresh hit can follow [ClassifyHit](source/game.asm#L8253) into [AwardTypeScore](source/game.asm#L8468), where the first opcode of AimAtPilot selects 150 points outside playback. A natural hit remains unobserved. Neither indexed read establishes another stored table entry.
* Activity bits have context-dependent meanings. Helper attachment, bomb animation and scripted object movement reuse flag tests. Names describe common operations and individual comments explain slot-specific uses. Exact object identities, names of musical pieces and original screen artwork assignments are unresolved.
* [AwardLife](source/game.asm#L1323) stores X in WorkValue when [AdvanceLifeThreshold](source/game.asm#L1239) has X set to the player index. AwardTypeScore reloads that value as Y on this path. Whether callers rely on the resulting Y is unclear.

## Pass-003

The user authorized Manual Data for [UnresolvedAudioByte](source/game.asm#L5679) alone. This records the exception without resolving the byte's role. The [second redirect review](../analysis/redirect/r2-boundary/handoff.md) found no new discriminator for that boundary or dependent use of Y after a bonus life.
