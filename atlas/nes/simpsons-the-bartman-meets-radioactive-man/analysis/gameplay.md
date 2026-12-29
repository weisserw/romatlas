# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

The copyright screen run1/title.ppm identifies Bartman Meets Radioactive Man (Acclaim, 1992). NES, English text, debugger NTSC. Exact retail revision and territory unconfirmed. [Scanned NES manual](https://www.digitpress.com/library/manuals/nes/Simpsons%20-%20Bartman%20Meets%20Radioactive%20Man.pdf) pp. 5, 7, 12 suggests directional travel, A jump/flight, B attacks or acquired powers, Start pause, a timed Limbo warp and left/right Continue selection. [Prototype comparison](https://tcrf.tiago.zip/proto/Proto-3aThe_Simpsons-3a_Bartman_Meets_Radioactive_Man_%28NES%29) suggests Brain-O and distinct credits. Prototype pause cheats unverified and not relied on. No passwords used.

Local tests in scenarios.json confirm Start skips the intro after Springfield appears, also pauses in play, and A/B with directions exercise movement and powers. Left then Start on Continue returned to the first stage. The timed space area and brain in a tank are consistent with the guide, no timed warp success or boss victory demonstrated. Direct setup branches independently reach credits and the epilogue. The game uses RAM $30 for mode, $31 for next mode, $0725 for area and $076F for chapter progress. At g0.save the transition is pending so changes to $31 take effect through the normal dispatcher. $0618 also matters when continuing. Representative later destinations include m7_0 swimming, m8_0 cold attack, m9_3 timed space, m10_3 boss, m11_0 cavern. No claim of natural order from these patches.

The headerless CRC32 5991B9D0 matches the [US NES-RN-USA listing](https://gamehacking.org/game/30862). For the release year and English title see [Nintendo Life's US release listing](https://www.nintendolife.com/guides/best-simpsons-games-on-nintendo-systems) and [MobyGames](https://www.mobygames.com/game/7514/the-simpsons-bartman-meets-radioactive-man/). The catalog filename date is unreliable for release dating. The published US NES year is 1992.
