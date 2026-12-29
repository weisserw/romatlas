# Round 2 commentary handoff

Input: pass-003 (Shatterhand, US). Only this phase was run. Map, state, ROM, frozen baseline and toolkit were not changed.

## Scope
The whole current source is covered; no range remains.

| | count |
|---|---|
| Regions reviewed | 2239 of 2239 |
| Units reviewed | 1804 (1733 with their own text, 71 continuations of a commented routine) |
| Changed in this round and re-read | 274 regions (139 code, 135 data and padding) |
| Unchanged code, comments compared with the code again | 1278 regions |
| Carried from round 1, same range and kind | 687 regions (593 data, 87 CHR, 6 padding, 1 text) |

The `round2` field of each region in commentary/review.json says which case applies. Round 1's commentary is preserved in analysis/round-1/commentary/ (106 files, checksums in analysis/round-1/commentary.sha256).

## What changed
- New texts for the changed bounds and kinds, the 12 IntactMetatiles tables, the spawn headers and points in bank $09, inline palettes, break lists, attack-box tables, null slots, LeapSpeedTable and $06:8079.
- The step and dispatch tables now say what selects an entry, what the entries are and who reads them.
- Text errors from the disassembly handoff and Shot_GravityOrb are corrected.
- Final audit: every routine was read beside its comment in a condensed listing of the complete code. About 105 texts were corrected. Renamed: IrqFiveBandScroll, its slot and its constant (five bands, not four), BrakeStoredVelocityX (was AccelerateByFacing), FlyerBoss_PrepareRing and its step constant, State_StartDelay and its constant (was State_GameOverDelay), and six local labels.

## Verification
`commentary.py verify` and `audit`: ok, byte_identical true. reading-after.asm is fresh. commentary/tools/consistency.py: no routine without a comment, no address in a symbol, no comment that names a missing symbol. This proves the bytes and the form, not every explanation.

## Readability
Routines, branches, RAM, object fields and states have descriptive names, and every routine has a comment. File heads say what each file holds; formats are explained at their first use.
Weaker points:
- About 4,000 numbers stay plain: animation, tile, speed and timer values.
- Many data regions (animation scripts, texts, picture rows, level tables) have only a descriptive name.
- Routine names use both Shot and Projectile for the same thing.
- CHR names were carried over; the tile sheets were not viewed again.

## Uncertainties
See commentary/uncertainties.md: likely game bugs read from the code, code without a known caller, data without a known reader, and unclear meanings.

## Questions for redirect
1. Label-only sync: should the map take the 49 source names listed in commentary/uncertainties.md? The most misleading map labels are TestMetatileChangedBit and its two copies (nonzero means whole), IrqEndingPalette (blinks PUSH START), IrqFourBandScroll (five bands), State_GameOverDelay (title start delay) and AccelerateByFacing (a brake). The map comments at $02:8BA8, $03:A288, $0E:D699 and $0F:FAD9 need the same check.
2. Optional runs for bugs found by reading: Hazard_FallingEmbers with all sixteen shot slots busy ($02:8699, stack imbalance), and boss D attacking with no free slot ($06:84D6).
3. Can any input reach $0E:CB50 with a behaviour of $14 or more in a way that visibly matters? The table has only 20 entries.
No bound or kind is in doubt.
