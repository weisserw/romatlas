# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — MagMax, likely US NES

[Title capture](d1/title.png) shows Nichibutsu, 1988 FCI and Nintendo of America. Region is inferred, exact revision unverified. The [NES-MM-USA manual transcription](https://www.world-of-nintendo.com/manuals/nes/magmax.shtml) proposes Select for player count, Start for play and pause, D-pad movement and A or B fire. It describes collecting parts, switching layers via Warp Hall, forest, desert, sea and city, and Babylon after desert and city. The [NES playthrough description](https://www.youtube.com/watch?v=FBtqX0OmnO8) suggests no ending and a hidden message after three loops. These are route hypotheses only.

[Scenarios](scenarios.json) confirm controls, attract play, two-player selection and first waves naturally. Staged tests show distinct scenery, both boss layers, the warp transition, Game Over and title return. The paired scripts contain two boss events per 428-distance repeat. The scroll check at $D042 sets $06B7 to $55 and rewinds $0510 to $0363. The [hidden text](d1/secret.png) appeared with that counter shortcut. No credit sequence identified. No claim of a full unassisted loop, part collection or a boss defeat. No password was needed.

## US release identification

[MobyGames](https://www.mobygames.com/game/15094/magmax/releases/nes/) lists MagMax for NES in October 1988. [NesCartDB](https://nescartdb.com/profile/view/236/magmax) also dates the FCI release to October 1988, and the [US box transcription](https://dev2.vgcollect.com/item/5527) describes assembling the robot from parts. The public description uses the year and the published title. These sources describe the release, without identifying this dump's precise revision.

## R1 — edited component contacts

[Both layers](redirect/r1-c1/handoff.md) accepted the last pickup with equipment 2, then installed equipment 4 and resumed play. A staged final hit on an armored surface object also created a pickup. No unassisted acquisition or natural overflow claimed.
