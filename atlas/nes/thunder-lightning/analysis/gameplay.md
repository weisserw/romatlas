# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 • Thunder & Lightning

The ROM title shows Romstar, 1990, licensed by Nintendo of America. Tested with the NTSC adapter. Exact revision undetermined. The [NEStalgia NES episode](https://nestalgiacast.com/episodes/419-thunder-and-lightning/) at 22–25 minutes suggested a direct Game Over following round 30, alternating two-player A and simultaneous B. This guided the pair and ending routes in [scenarios](scenarios.json). No password was needed.

Locally, Up wraps the solo cursor to simultaneous B and Start confirms. A advances the start sequence, and the sampled play loop accepts left/right and serves with the tested route. Two players and disappearing blocks are visible in r1pair.png and r1pair2.png. Mode A alternation is supported statically at $8887. Artificial stage entry used the per-player round index at $60, with $49 selecting the active side. Frame 303 is after player setup but before the loader. Stage 16 shows the cloud encounter, and the stage 30 grid-clear shortcut leads through ascent and Game Over without a separate boss in this route. Natural full-game completion remains untested.

## Release and manual cross-check

The local PRG SHA-1 f5a294a0d3cf7fdd39a3b6eef67d62451cee8269 matches the [US NES listing](https://nesdir.github.io/D80B44BC_USA.html). [MobyGames](https://www.mobygames.com/game/26088/thunder-lightning/) also dates the NES release to December 1990. The [US manual transcription](https://www.world-of-nintendo.com/manuals/nes/thunder_and_lightning.shtml) describes hitting carriers with the ball to release power-ups. The carrier examples in the public description are sourced gameplay details. The local routes document their own observed results separately.
