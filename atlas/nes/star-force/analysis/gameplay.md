# Gameplay research

Initial research brief. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Star Force, 1987 Tecmo NES

The title, licensing text and scrolling shooter match the western revision. Exact retail territory and revision remain unverified. [Star Force overview](https://en.wikipedia.org/wiki/Star_Force) suggested the sequel announcement after Omega and Infinity loop. [US cartridge profile](https://www.arcade-history.com/game/55587/star-force-model-nes-fo-usa) describes the changed logo and static blue stars. Neither establishes ROM structure.

[Experiments](scenarios.json) confirmed Start from the title, directional steering and firing during mixed A/B inputs, score, enemy waves and scrolling. Separate A/B semantics not isolated. The area name table indexes Alpha through Omega, then Infinity. The boss request uses bit 3 of $8F with $23 clear. The wave coroutine waits for $8D phases 3, 4 and 5 in sequence. Stage $33 low bits select the name, bit 7 signals target clear. The Omega clear tally led to Tecmo’s sequel notice then Area I under artificial conditions. Automatic repetition beyond Infinity untested. Game over was reached by supplying zero reserves at the death continuation. No password or level menu observed. Cleopatra message present but its activation untested.

The payload CRC32 FCE408A4 matches [Star Force USA, NES-FO-USA](https://gamehacking.org/game/30944). The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=12) dates Tecmo's US release to November 1987. This resolves the territory question above without specifying a manufacturing revision.

Round 2 review supersedes the earlier untested event status. The [edited gate](scenarios.json) produced the Cleopatra message. [Terrain analysis](r2/handoff.md) links section index $A4 to a possible type 9 to type 6 transformation and event request. Natural collision and numerical award remain untested.

Round 3 [static review](r3/handoff.md) establishes nominal displayed score increments of 100 for type 9 and 1,000,000 for type 6 before saturation. The shot columns for the modeled row are 17 and 18. Natural activation and actual payout remain untested.

## Later verification

[Redirect 001](redirect/round1-static/handoff.md) reached the Cleopatra screen with an edited event bit. The [scenario log](scenarios.json) retains both the premature sample and the completed display. [Pass 003](r3/handoff.md) explains the two-column test and nominal score. Neither natural activation nor the payout was observed. The Omega clear shortcut led to a Super Star Force announcement and resumed play in Infinity. These observations apply to the supplied US image.
