# Commentary 001 → redirect

Current-source readability complete for pass-001. ROM classification: 99.93% (261982 / 262160 bytes classified; 178 bytes unknown). No map changes. [Review](../commentary/review.json) covers 848 classified regions and explains all 12 gaps. [Source](../commentary/source/game.asm), [fresh byte-identical verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm), [progress](../commentary/progress.md). Editorial audit remains pending.

Examples in game.asm include CheckVictory at line 1758, the winning sequence table at 2325, ChooseChallenge at 4440, script dispatch at 5206, sound vector halves at 9332, palette stack handling at 14996 and DrawObject at 15264. Controlled and natural behavior remain distinct. No new runtime tests.

Follow [specific questions](../commentary/uncertainties.md) alongside [the residual list](investigation.md). Prioritize the four BIT overlaps, the reset copies against the surviving older setup and serial fragments, and credit interruptions. Also evaluate the lone return independently. Unresolved payload semantics remain documented. No lead IDs consumed or issued for disassembly by commentary. [Leads](leads.json) awaits redirect. No toolkit issues found in [report](toolkit-issues.md). 21 GiB free and no scratch directory.
