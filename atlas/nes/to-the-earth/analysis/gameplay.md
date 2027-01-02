# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

Title and copyright confirm Nintendo To the Earth, 1989. English text, NTSC profile, exact region/revision uncertain. [NES manual](https://www.digitpress.com/library/manuals/nes/To%20The%20Earth.pdf) identifies a Zapper-only shooting mission to deliver medicine to Earth. This suggested testing the gun trigger independently of controller Start. No external code or password used. The manual is contextual evidence only.

Local results in [scenarios](scenarios.json) show attract play, the four mission prompts to Uranus, Saturn, Jupiter and Earth, a Moon waypoint, a final craft and letter. Title requests a shot. Start alone did not launch a mission, but holding Start in mission paused. Gun trigger mask at E4CE is separate from light sensing at E5A8. The controller-only interface cannot reproduce aimed shots directly. RAM E2=80 supplies a pending trigger to BD1F for scene starts and targeting, not a successful hit. Stage 0100 plus change request 0101 initializes the desired script, including ending selector 09. C6-C9 sets script address, position and wait to skip long transitions. See below-linked routes for exact parent states. No natural progression through those missions demonstrated.

## Public game profile

[NesCartDB](https://nescartdb.com/profile/view/190/to-the-earth) lists the US cartridge in November 1989. [MobyGames](https://www.mobygames.com/game/8545/to-the-earth/) confirms the title, NES date and temporary barrier from shooting a comet. The comet mechanic is sourced externally. Aimed play remains untested locally. [Redirect](redirect/r1-static/review.md) confirmed the signed letter with shortened waits.
