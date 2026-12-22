# Gameplay research

## R1 NES US
Disney's The Jungle Book (Virgin / Eurocom, 1994). Title and stage captions locally confirmed. Coordinator matched PRG E17E3B54, CHR 22BB5B08 and combined 61179BFA CRC32 to [NES-JJ-USA](https://nescartdb.com/profile/view/881/disneys-the-jungle-book). No separate revision claim.

The [NES manual](https://www.digitpress.com/library/manuals/nes/Jungle%20Book.pdf) suggests Select for options or changing weapons in play, Start to begin or pause. The [playthrough description](https://www.youtube.com/watch?v=IybPi2dXkk8) suggests collecting gems then finding the stage character. The [NES cheats entry](https://www.consoledatabase.com/cheats/nes/junglebook/) suggests playing sound tests 40,30,20,19,18,17,16,15 for cheat mode and identifies lives and health at $032F and $0337. Sequence untested. No external description used for classification.

Confirmed Start from frame 500 then again during story, right for movement, A jump, B projectiles and Start pause. Select at frame 780 opens the horizontally scrolling options including difficulty and sound, unlike early taps. See scenarios.json. Level name string and $035D/$035C setup copies identify 0–9 main stages, 10 final, 11 photo, 12 intermission, 13–17 bonuses. Timed Baloo and elephant routes and bonus confirmed. Forced gem count and defense flag alone failed to locate Shere Khan. Current lead is the bank 7 object tests of $0336 and the stage-specific spawn list, before retrying any boss shortcut. The ending route bypassed the boss and produced final score plus level 11 and a return to tips. Some tiles were corrupt and the full narrative ending and credit sequence remain unconfirmed.

### R1 redirect

The [artificial stage 9 encounter](redirect/r1/report.md) synchronized camera and player at the right edge after locating descriptor 72. [Shere Khan visible](redirect/r1/rdy7.png), meter state $80, no victory or confirmation of ordinary access. Reproducible inputs and sampling in scenarios.json.

### R2 tiger exits

[Scenarios](scenarios.json) document meter zero and accelerated rollover trials. Both returned to stage 9 after the encounter. [Level restart](r2/r2win2.png) confirms no intact ending by this route. Prior final score and tips route remains the strongest available ending observation.

### Round 3 release check

[NesCartDB](https://nescartdb.com/profile/view/881/disneys-the-jungle-book) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587374-disneys-the-jungle-book/data) agree on Disney's The Jungle Book for the US NES in August 1994. The PRG, CHR and combined checksums above were recomputed from this image and match the US cartridge record. [MobyGames](https://www.mobygames.com/game/50983/disneys-the-jungle-book/) describes the platforming stages and jewel requirement for Nintendo's 8-bit version. These checks support the public game description only.
