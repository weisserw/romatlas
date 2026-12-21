# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

The Jetsons, Cogswell’s Caper! (Taito 1992, English title and dialogue in NTSC emulator, exact release not confirmed). [Manual](https://www.digitpress.com/library/manuals/nes/Jetsons%2C%20The%20-%20Cogswell%27s%20Caper.pdf#page=4) suggests B plus direction for throwing and a hearts, stars and power display. [Longplay index](https://www.youtube.com/watch?v=1ufIUq8VMao) suggests a late office confrontation. External numbering is not assumed to match RAM. [Scenarios](scenarios.json) confirm Start through dialogue, right movement, A jump and Start toggling the HUD/pause. B tested without a confirmed throw. Patched loads include hazards, enemies, a hovering boss and the staff sequence. No password required for these tests. $C0 mode, $C1/$C2 substate, $D0 stage, $D1 room and $B5 upload selector are the useful shortcuts. $CE29 splits a packed transition in $D4 into room and stage. $CB19 and $CB38 choose a bank and room record. $96C3 handles special stage $0E in dialogue.

### US edition metadata

[GameFAQs US listing](https://gamefaqs.gamespot.com/nes/587367-the-jetsons-cogswells-caper/data) gives The Jetsons: Cogswell's Caper! and December 1992. [MobyGames](https://www.mobygames.com/game/31763/the-jetsons-cogswells-caper/) corroborates the release month, platform genre and throwable crates that can conceal items or enemies. README wording describes published gameplay. The precise cartridge revision and a successful throw in the first test remain unconfirmed.
