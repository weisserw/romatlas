# Gameplay research

Initial workspace note — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Sky Shark · NES · pass-001

US title screen shows Taito America 1988 and Software Creations. NES-2S-USA [manual transcription](https://www.world-of-nintendo.com/manuals/nes/sky_shark.shtml) and [manual scan](https://www.nesfiles.com/NES/Sky_Shark/Sky_Shark.pdf#page=6) are likely applicable. Revision unverified. The manual gives directional steering, A guns, B bombs, Select one/two players, Start play/pause/continue, five levels and a heavy bomber in the fifth. B and S drops extend bomb supply and weapon strength. This guided [routes](scenarios.json) for combat, checkpoints, course wrap and credits. No password needed. The [cheat listing](https://gamefaqs.gamespot.com/nes/587626-sky-shark/cheats) mixes platforms, so do not infer a level selector from it.

Start play confirmed. Joint A+B combat and steering produced visible shots, explosions and score. Individual button assignments remain manual guidance. Continue reached Get Ready after Start in an edited session. Player zero's $61 is a modulo-five progression/audio counter. Position and respawn data are separate, so $61 alone does not select terrain. See [investigation](investigation.md). No verified heavy bomber kill, independent bonus stage, separate victory screen or natural end-to-end run. The ROM loops scrolling in the late checkpoint test.

US NES release year 1989 per [NesCartDB](https://nescartdb.com/profile/view/750/sky-shark) and [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/sky-shark). The earlier title copyright is distinct from release.

## pass-002 · late combat

The [edited $83EF checkpoint](redirect/r1-flow/results.md) produced a large aircraft fight consistent with the manual's heavy bomber. The health edit and A input led to destruction and Get Ready. No separate victory sequence or natural route established. Reused [scenario](scenarios.json) and saved traces.
