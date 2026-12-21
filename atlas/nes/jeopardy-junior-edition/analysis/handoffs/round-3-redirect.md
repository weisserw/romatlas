# Handoff: round 3 redirect

Input: checkpoint pass-003. 131,088 of 131,088 bytes classified, 0 unknown, 685 regions. ROM SHA-256 d38914e3...bd89, unchanged.
Proposed: 0 bytes and 0 labels. Accepted: not applicable. ROM, map, state, source, commentary and toolkit were not changed. No emulator was started.
Script and log: `analysis/redirect/round-3/diff_check.py` and `diff_check.log`.

## Ready leads
None. An empty pass is recorded in `analysis/leads.json`, and R2-L01 stays verified.

## Checks
(a) **Labels.** `label_diff.py` lists 13 rows, and every one is an unlabeled Padding region: the map has no label and the source has none either. So map and source labels agree.
(b) **Unintended changes.** None.
- pass-003 differs from pass-002 only in the labels of regions 64, 170, 287, 329 and 657. `maps/current.json` and the regions in `analysis/state.json` both equal pass-003.
- The commentary source differs from round 2 in three places:
  - the `@ChooseAmount` comment in `bank0.asm`;
  - the $66 note in `game.asm`;
  - the five labels in `mapping.json`.
- `game.o` (a build intermediate) differs in size. `image.nes` still equals the ROM.
- In `review.json`, only the line numbers and the five phase1 labels changed.
- The old-label list in `commentary/progress.md` is marked historical there.

(c) **Rejection review.** The review in `analysis/handoffs/round-2-redirect.md` is reused as the terminal review. Its decisive artifacts are unchanged: the ROM bytes, region kinds, boundaries, provenance and evidence, and the `audit2.py`, `callerless`, `responses.py` and padding results. The only change since then is the label renames, which the review itself recommended. I reconsidered one row against the policy line "an unreferenced return opcode ... lacks sufficient structure on its own": `LoneReturn` 0:$907C. The verdict stands. Code/Static rests on more than the RTS:
- the byte sits in the code stream between two verified routines;
- the boundary was split and confirmed in R1-L03;
- no competing data role or consumer exists.

Making it Unknown would not resolve any ambiguity that a test could settle. No corrected premise, localized counterexample or new discriminating test was found.
(d) **Scenarios.** All 18 milestones are `visited`, including Double Jeopardy, Final Jeopardy, the winner screen and the return to the credits. None is attempted or deferred. `multiplayer` was deferred once and later completed.

## Remaining limits
These are not actionable:
- The caller-less entries (`LoneReturn`, `JumpToShowClue`, `DrawResponseAndWait`, `ReturnOnly`/`VecReturnOnly`, and the bank 1-3 `Delay` copies) and the unentered second half of `CheckResponse` need evidence of a caller. The ROM does not contain such evidence.
- How the low bits of `RandomB` are spread is unmeasured. That affects only a comment and has no structural effect.
- The archive policy for numeric data rows is the coordinator's decision.

## Is another cycle justified?
No. No lead is ready, no structural question is open, and commentary is complete and audited for pass-003. The terminal state is reached: proceed to final editorial audit and verification. The rejection review for that is the round 2 table, as reaffirmed here.
