# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for the current source

The frozen map and state both have SHA-256 dd747ce1d3bd3c37b964170aa2b2246ae9b0a9e26d6cf6a5f4ff0c8b9ddfe461. The [pass-001-classified handoff](../analysis/progress.md) supplies the unchanged classification and execution counts. Preparation verified the initial source. The [maintained assembly](source/game.asm) and refreshed [reading copy](reading-after.asm) cover all 16,964 instructions, all classified data and five gaps totaling seven bytes. All 917 inventory entries have summaries and source locations, with 1,057 reviewed unit records including continuations split at scaffold boundaries. Editorial acceptance remains pending.

The review traced direct branches, task continuations, inline arguments and handler tables across the five code-bearing PRG selections. The source has 555 named routine or phase explanations and 2,211 code labels in total. Separate CPU, cartridge and hardware symbols distinguish task continuations, per-screen actor fields, market quotes, land use and production. Examples include [overlapping price lines](source/game.asm#L10607), [power shortfalls](source/game.asm#L16252), [wealth and ranking](source/game.asm#L17486), [task dispatch](source/game.asm#L22452) and [pattern replacement](source/game.asm#L22897). Opaque graphics and audio remain local binary spans with format notes. Text and inline words are readable in place. See [uncertainties and redirect questions](uncertainties.md).

The integrated source verified byte-identically, then field aliases, named constants and branch notes were reviewed and corrected. The [fresh handoff verification](verification.json) reports original ROM SHA-256 b924c76d441634c3cb31cdc6577ed62197a10e04b446a21118faf7ffe6d0ce18 and game.asm SHA-256 12d31fefe67df2ed26f1a2d4c0c8e729f0b6adf264d870703f39c1a8bfd24812. The reading copy was refreshed afterward. A local check matched all named code labels, all code-region lengths and the recorded line ranges. No classified-source backlog remains. No final editorial audit was run.

Round-specific working notes under analysis include notes2/4/5/6/7, paths2/4/5/6/7, memory1, aliases1, lookups1, graphics1, text1 and detail1. The one-time integration script edit1.py depends on this exact baseline and rewrites source and review from that baseline. Preserve the maintained source for subsequent work and do not rerun that script over later edits.
