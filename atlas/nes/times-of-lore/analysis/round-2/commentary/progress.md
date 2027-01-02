# Round 2 • pass-002 • current-source review complete

[Preserved round 1](../analysis/round-1/commentary/progress.md) before preparing the changed [baseline](manifest.json). Compared the frozen assemblies, physical regions, views and evidence. Only R01-A/B changed. [Review](review.json) carries the unaffected work and adds the two exits. Checked all 212 region records and 1,267 unit locations against [source](source/game.asm), correcting a line shift after a multiline insertion. All 13,996 instructions and classified data reviewed. No deferred source ranges. Two bytes remain unknown.

[Reading copy](reading-after.asm) checks include the following paths.

- Lines 889–932 and 1166–1178 show the restored voice index and operand cursor. SkipSoundArgumentAlt skips one byte like the $EB handler without assigning a new command.
- Lines 2569–2617 trace the left status push, right interaction and three possible carry results. ForceTileCarrySet would allow the step through TestEndBanked at 21480 and the branch at 12616. Existing branches choose only clear or restore.
- Checked longer stretches including the register reset and voice header copies. Clarified keyboard setup and navigation at 3301–3339 and 3669–3694, token case and prefix slots at 6005–6046 and literal transfer remainder at 16648–16682.

Fresh [verification](verification.json) returned byte_identical true, source SHA256 cbe52aed91c638f283a1eda4e4769224363ab07a3ffa1d53a5dff0dc721b6d88. Reading copy refreshed. [Uncertainties](uncertainties.md) retains R01-C/D. No new execution, lead IDs or toolkit issues. Final editorial acceptance pending.
