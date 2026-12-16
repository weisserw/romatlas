# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The symbols below refer to [game.asm](source/game.asm). Physical identity and observations are recorded in the [investigation](../analysis/investigation.md).

- DrawBrickAtX and DrawBrickAndAdvance match the direct renderer's interface. Their callers remain unknown. BlankTiles and AfterStages have clear boundaries but no established consumer. The logo's NOPs run in line with the drawing code. Their purpose is uncertain.
- RoundParameters indexes 21 countdowns directly by lap. Beyond index twenty the next lookup would cross into GuardMasks. Its natural reachability is unknown. Only eleven of the 21 three-tick schedules have dedicated selection offsets.
- The editor transfer spans RAM $0388 through $05FF, including terrain and score storage. The timing and population-count check are reconstructed from code. Actual accessory operation remains untested. Several scratch stores have no established later reader.

## Redirect results

- [Unmodified ladder replay](../analysis/redirect/r1-ladder/crossing.json) confirms that StepUp leaves both cells as ladders on the sampled ascent and StepDown writes the runner marker on descent. CollectGold leaves the active cell unchanged. CheckContact compares coordinates, while guard entry and hole closure also inspect markers. The evidence does not establish general collision immunity.
- [Accelerated demo](../analysis/redirect/r1-ladder/demo.json) used altered RAM timing. The pointer reached StageStream with eighteen uses of Up remaining. Those steps suffice to reach the top center on an uninterrupted climb. The end of that climb and return to the title are inferred. There is no demonstrated script fetch from the stage payload.

See the [redirect handoff](../analysis/redirect/r1-ladder/handoff.md) for the precise bounds and checks. No unreviewed source remains.
