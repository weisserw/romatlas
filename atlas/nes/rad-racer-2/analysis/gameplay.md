# Gameplay research

The observations below distinguish controller routes from RAM-assisted tests.

## Round 1, Rad Racer II

The [title](d1/boot.png) identifies Square 1990, licensed by Nintendo of America, consistent with the US NES manual. Revision unconfirmed. [Manual, stage selection and music](https://www.digitpress.com/library/manuals/nes/Rad%20Racer%20II.pdf#page=7), [alternate scan](https://www.gamingalexandria.com/NES/Rad%20Racer%20II/Rad%20Racer%20II%20-%20Cleartype.pdf#page=4) and [manual transcription](https://www.world-of-nintendo.com/manuals/nes/rad_racer_2.shtml) suggested timed driving over eight stages, two checkpoints per course, Select on the course screen for music, and B taps numbering stage minus one followed by Left+Up+Start on the title, with eight more taps for Midnight Practice.

[Scenarios](scenarios.json) confirm Stage 1 and seven taps for Stage 8, music change, Start pause/resume, acceleration with A, steering and B braking sequence. Stage 5 night used a patched count equivalent to twelve taps. The timeout route and congratulations/credits used RAM edits. At disassembly handoff, checkpoint play and natural race completion remained untested. [Investigation](investigation.md) gives RAM and code contracts.

## Release and final route checks

The combined PRG and CHR CRC32 of 404B2E8B, MMC3 board configuration and four-screen mirroring match the US [Rad Racer II cartridge record](https://nescartdb.com/profile/view/4555/rad-racer-ii). The [NES release entry](https://www.mobygames.com/game/18283/rad-racer-ii/releases/) independently dates the US release to 1990. The [controller instructions](https://www.digitpress.com/library/manuals/nes/Rad%20Racer%20II.pdf#page=3) describe charging at rest with Down and pressing A at the peak. This manual description supplies the turbo start feature for the public game description.

[Redirect r1](redirect/r1/README.md) subsequently confirmed a 40-second Stage 8 checkpoint award and the final card with RAM-assisted tests. An uninterrupted race through the finish was not tested.
