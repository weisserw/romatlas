# Second commentary pass

The [previous review](../analysis/round-1/commentary/progress.md) is preserved in full. Map and state changed together from pass 001 to pass 002. Both now match their frozen copies. The [carry record](../analysis/c2/carry.py) compares both generated listings exactly after accounting for seven new RTS instructions. It retains review by physical range, kind, identity and matching phase evidence including CPU views. Updated source references follow the edits.

Reviewed all 1,055 regions over [0,262160), including 896 code regions, 153 data blocks, five text blocks and one explained unknown. All 1,657 units are reviewed, with complete code spans. No classified source deferred. The [location check](../analysis/c2/locations.py) confirmed 1,698 ordered positions, data extents and all 16,235 instruction mnemonics against the new baseline.

| Physical offset | Return in game.asm | Source line |
|---|---|---:|
| $280CC | DuelDispatchReturn | 1946 |
| $387A8 | ContactOrderReturn | 7530 |
| $3A363 | PaletteEndReturn | 9374 |
| $3A36F | AccentToggleReturn | 9385 |
| $3B7C2 | SmallHealReturn | 12229 |
| $3BCB0 | ActorUpdateReturn | 12738 |
| $3BFA5 | RoamingStepReturn | 13233 |

Reviewed each jump and the adjacent routine or data. The duel uses [20,21,30,31] and the other six use [28,29,30,31]. Each handler bypasses its trailing return. See [discovery](../analysis/d2/handoff.md) for evidence and [uncertainties](uncertainties.md) for outstanding interpretations.

Corrected contact axes using the signed differences and final magnitude comparisons. Documented the ineffective X threshold and carry into vertical reach. Separated the contact parity selector from source slot storage and actor names from health, corrected the simulated A press and sprite motion aliases, and named meter fields, palette request bits and blocked axes. Expanded explanations for duel movement, scene and party logic, exit overrides, unrolled PPU transfers, attribute merging, controller sampling and dialogue indirection.

Baseline and both edit batches rebuilt byte-identically. [Final verification](verification.json) covers game.asm SHA-256 4940418d6ca52a2d4060f55f2d776bec2f7393c19e7faebc50c175f42ad69cb3. The [reading copy](reading-after.asm) is refreshed. Final editorial audit remains pending.

## Final editorial acceptance

Accepted pass-002 commentary with prior review credit. Checked every region and unit, contiguous code spans, symbol definitions, numeric suffixes, references and loop exits. The remaining decimal suffixes identify trigger flags, message numbers and shift counts. Updated 98 branch labels, including loops that advance a slot, alternate drawing orders and the three Select waits. Added compact helper explanations and named duel action indices, button masks and shared scratch by use. Duel aliases are grouped at the end of game.asm to preserve the previously cited lines.

Corrected the weapon check at lines 3007–19. Strike steps zero and one skip the test, and facing decides the offset direction. The latch read is indexed but the set writes slot zero. Left acceleration can alternate between minus six and minus seven because the unsigned comparison includes equality before decrement. Also documented the shared-bit test that suppresses immediate direction reversal. Updated affected review summaries. No classified ranges deferred.

[Location checks](../analysis/c2/locations.py) passed for 1,698 positions and 16,235 instructions. Both the branch edit and the final source rebuilt byte-identically. The [final audit](audit.json) accepted 1,055 reviewed regions and 1,657 reviewed units, ran [fresh verification](verification.json) on game.asm SHA-256 35f45fdf8af55358bdc8b4becf62793f5677ae151343d134e3813677b7237c54 and refreshed the [reading copy](reading-after.asm). Structural classification remains incomplete solely at physical $3C094, as explained by the [redirect review](../analysis/redirect/r2/handoff.md).
