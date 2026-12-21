# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff

[Assembly](source/game.asm) and [reading copy](reading-after.asm) cover pass-001 in full. All 336 scaffold entries reviewed, including boundary notes for both unknowns. [Inventory](review.json) records 472 distinct physical units with source locations. Fixed PRG context throughout. Dispatch words now name handlers, including the scene, move, pose, bonus and sound command tables. Added field, mask and task names, explanations for NMI dispatch, paired controller reads, arena expansion, fighter timing and hit profiles, decimal scoring, sample and sequencer paths. Decoded the HUD alphabet and distinguished referee layouts from fighter tiles.

[Fresh verification](verification.json) byte_identical true, reading copy refreshed. No deferred classified ranges. [Remaining uncertainties](uncertainties.md) include the same four sound bytes. No change to classification. Final editorial audit pending. Maintain the source directly. editor.py records only the initial transformations. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.
