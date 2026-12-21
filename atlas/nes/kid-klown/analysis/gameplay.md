# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, NES USA

[Title capture](d1/t290.ppm) at frame 290 shows Kid Klown in Night Mayor World, ©1993 Kemco. The coordinator matched local PRG, CHR and combined payload CRC32 values 95649977, E7D7099F, 8EE7C43E to [NES-NM-USA](https://nescartdb.com/profile/view/1252/kid-klown-in-night-mayor-world). No finer revision claim.

The [NES manual](https://www.digitpress.com/library/manuals/nes/Kid%20Klown%20in%20Night%20Mayor%20World.pdf) describes acceleration by holding a direction, A to jump, B to inflate and release to throw, up for vertical aim, and directional aiming in the air. Right, jump and balloon use were exercised in forest and arena. Start on title advances to the opening dialogue, another Start skips it, Start during play pauses. Use the full buttons array per step. No external stage code relied upon.

[Scenario log](scenarios.json) includes clean play3 and artificial castle, arena and ending-dialogue snapshots. Exact patch steps are there. Internal stage order from $06FF is introductory forest, flower forest, ice, vines, pink obstacle area, cakes, castle. This describes selector values. The map at pair 3 $9156 reads $9165 in order 1,4,3,2,5. Its cursor uses $CA and $C9 masks. The final selection path at $911A writes 6. The first completion mask is $80 in $C8. Tested post-clear mirror dialogue, forced stage setups and arena, sampled ending dialogue and staff roll. Normal progression beyond the opening level, a full final boss fight, hard mode, bonus play and exact menu behavior remain unverified. The alternate defeat at $0458=3F led only to a transition in the test.

## Round 2 route review

[Redirect routes](scenarios.json) supersede the earlier bonus deferral. Edited state demonstrated a charged B release, one map selection with A and final arena movement with setup skipped. The prelude stayed black during the bounded wait and bypass graphics were incomplete. No normal route or full fight established.

## Follow-up and US release

The [US cartridge record](https://nescartdb.com/profile/view/1252/kid-klown-in-night-mayor-world) and [release listing](https://www.mobygames.com/game/28861/kid-klown-in-night-mayor-world/releases/) agree on April 1993. The [instruction booklet](https://www.digitpress.com/library/manuals/nes/Kid%20Klown%20in%20Night%20Mayor%20World.pdf#page=9) describes eight directions for airborne throws. The [game overview](https://www.mobygames.com/game/28861/kid-klown-in-night-mayor-world/) identifies the side-scrolling platform genre. These sources inform the public description. The tests sampled balloon use without trying all eight directions.

The last five [scenario entries](scenarios.json) extend the initial pass. Artificial routes reached a bonus shot, confirmed a map choice and exercised the final encounter with its prelude skipped. That bypass left incomplete graphics. The ending and staff roll were sampled separately. No continuous playthrough or ordinary final victory is claimed.
