# Pass 002 • incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

[State counts](counts.md), [frozen map](../../maps/pass-002.json), [verification](../pass-002-verification.json), [source](../../generated/pass-002/game.asm), [independent checks](review.log), [references](check.log), [investigation](../investigation.md). Both R1 leads verified as Static Data. No open ready leads. $94FA corrected from Data to Static Code. Keep the 14 overlapping entries and [NES-01 workaround](../toolkit-issues.md).

Update the commentary for $D3 (meaning unresolved), $15C44 (likely mask remnant), and SceneTransitionWords. The excluded tenth word at file $94F8 names SceneNullHandler at $94FA in PRG 4 only. Its RTS does not establish PRG 2's $54FA. See [redirect 1](../redirect/r1/handoff.md) for the eleven panel streams at $17AC8–17B97, the 203-record stride boundary and alias fields, and the 24 flag-bearing credit pointers and packed records at 15:FBCD–FF14. The first and terminal pages were reached through artificial actor state only. Retain uncertainty about the natural victory transition.

For redirect, distinguish the PRG 3 trap candidate from the PRG 4 null case. The latter preserves state and returns directly to the dispatcher. The former would resume on a routine that clobbers the command cursor. A reserved trap need not preserve a useful continuation, but the aligned word alone does not decide that intention or the following byte. Four isolated RTS candidates also lack a distinguishing contract. Prior comparison, dispatch and progression findings remain applicable. Further review needs a revised inference or new evidence.
