# Round 1 commentary handoff

Status: complete, except the final editorial audit, which is left pending for final acceptance.

- Input checkpoint: `pass-001`. No classification change. Map, state and baseline files are unchanged (checksums compared).
- Verification: the source rebuilds byte-identical ([report](../../commentary/verification.json)). The reading copy is refreshed.
- Records: [progress](../../commentary/progress.md), [uncertainties](../../commentary/uncertainties.md), [review](../../commentary/review.json), [leads](../leads.json)

## Readability, measured

| Item | Result |
| --- | --- |
| Review entries with summary and location | 3449 / 3449, with 1686 units |
| Routines opening with a purpose comment | 549 / 549 |
| Address-derived names | 0; the 78 `sub_` names are gone |
| Immediate operands | 380 symbolic, 2197 numeric |
| Script branch labels named by their condition | about 160, such as `_unless_...` or `_loop` |

Zero page, RAM, registers, object types, sounds and songs are symbols. Scripts, maps, spawn lists, sprite frames, boxes, text and music use macros, and each format is explained once.

## Findings
- `cheat_flags` bit 2 stops the submarine at once; bit 5 doubles the score. This answers L2.
- The level-select menu exists but its branch is never taken.
- A wrong index in `warship_is_destroyed` seems to make one warship part immune and lets destroyed parts count twice (L8). This may help with L3.
- `spawn_object` may evict the wrong objects when all slots are full (L6).
- Script op $9F, the palette command, is disabled.

## Not checked
- No emulator run was made in this phase. Claims about game bugs come from the code alone.
- Data records were checked by format and sample. Names of sounds were not checked by listening.

## Unresolved
L1 (callers of unreferenced routines), L3, L4 (readers of a few byte runs), and L6-L8. See uncertainties.md for the rest.

## Deferred
- Editorial audit. Simulated with the pending flag set aside, its other checks pass.
- More symbolic immediates, mainly tile numbers and PPU addresses.

Edit the annotations in `analysis/tools`, not `commentary/source`; progress.md gives the commands. `cm_apply.py` needs `analysis/scratch/`.
