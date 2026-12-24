# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — Mickey Mousecapade

The English title at [frame 100](r1/title.png) credits Capcom U.S.A. and Hudson Soft in 1988. Five stage names, stage select and controls match the [U.S. NES-MI-USA manual transcription](https://www.world-of-nintendo.com/manuals/nes/mickey_mousecapade.shtml) and [manual scan](https://www.digitpress.com/library/manuals/nes/Mickey%20Mousecapade.pdf). Exact dump revision unverified. No structural decisions depend on a guide.

The manual describes a pair of characters, A to jump, B to throw stars after acquisition, and a key to advance through the Fun House. It suggests acquiring stars from blue rooms and a wizard key. Item routes untested. Title Start enters Fun House. Select and direction with Start chooses Ocean (right), Woods (left), Pirate Ship (down), Castle (up). Confirmed all five from a frame-100 title snapshot with a 40-frame hold, including movement and jump attempts and later-stage star shots. Four frames did not sustain the Castle chord through the second button test at $DE4B. The select route gives $BC=2 and $07FE=1. The latter bypasses both advancement and the ending at $926B/$D959. See [scenarios](scenarios.json) for the tested artificial ending and game-over routes, sample windows and images. Gameplay-only captures and snapshots stay local.

### US publication check

[Capcom's US manual, pp. 4–6](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Mickey-Mousecapade-Game-Manual.pdf) identifies Mickey Mousecapade, the five-stage journey and single-controller pairing. The [GameFAQs release record](https://gamefaqs.gamespot.com/nes/587452-mickey-mousecapade/data) dates the US NES release to 1988, corroborated by the [NES-MI-USA catalog entry](https://www.arcade-history.com/game/55359/mickey-mousecapade-model-nes-mi-usa). The captured title screen itself reads “Mickey Mouse”. The published title is used for the README.

The [US cartridge record](https://nescartdb.com/profile/view/1189/mickey-mousecapade) and [MobyGames release listing](https://www.mobygames.com/game/18356/mickey-mousecapade/releases/) also support 1988. The [post-ending test](redirect/r1-audio/review.md) extends the artificial ending route through the End screen and title restart after clearing the track request. See the final entry in [scenarios](scenarios.json) for inputs and timing.

Pass-002 publication check confirmed the 1988 US release with [NesCartDB, NES-MI-USA](https://nescartdb.com/profile/view/332/mickey-mousecapade) and [Arcade History](https://www.arcade-history.com/game/55359/mickey-mousecapade-model-nes-mi-usa). The [manual](https://www.world-of-nintendo.com/manuals/nes/mickey_mousecapade.shtml) confirms the title, paired characters and five stages.
