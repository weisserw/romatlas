# Commentary 002 → redirect

Current-source readability complete for pass-002. ROM classification: 99.99% (262137 / 262160 bytes classified; 23 bytes unknown).

All 865 classified ranges reviewed and eight gaps explained. No classified backlog. [Progress](../commentary/progress.md), [inventory](../commentary/review.json), [byte-identical verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). [Prior commentary](round-1/commentary/) preserved. Editorial audit pending.

[Source](../commentary/source/game.asm) examples include DieReturn line 3218, LegacyCopy0 at 6798, attacks at 8996 and 9260, mode skip at 10165, LegacyCheckTail at 15655 and LegacyPrgFragment at 15772. Alternate $911E LDA was observed in the artificial finale. $9251 remains static. The attack bytes would leave $07 and disrupt the intended register paths. No invocation inferred for old code or RAM copies.

[Residual questions](../commentary/uncertainties.md), [exact ranges and prior outcomes](investigation.md), [evidence](redirect/r1-a/review.md), [checkpoint](handoff-disassembly-002.md). No map changes, new runtime tests or lead IDs. [NES-001](toolkit-issues.md) missing alternate instruction starts persists. No new toolkit issue. 21 GiB free and scratch absent.
