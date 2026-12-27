# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 · Legends of the Diamond, Bandai Baseball

US NES title and 1990 copyright visible at frame 1364, revision unknown. [NES manual](https://www.digitpress.com/library/manuals/nes/Legends%20of%20the%20Diamond%2C%20The%20Baseball%20Championship%20Game.pdf) suggests A confirmation, random or custom player selection, lineup OK, tournament and official play, Down before A for fastball and lateral steering. The manual's eight opponents should not be equated to an eight-step internal counter. The bank 6 win path at file D7B3 compares incremented $0667 to four.

See scenarios.json. Start after the completed title animation opened mode selection. Repeated A with releases gave random selection, lineup OK, old field, matchup and first at-bat. Right and A during the pitch produced a ball call. Late defense and 3–0 game set were reached with RAM edits. The post-win counter threshold led to a plane flyover, without testing the whole tournament or establishing a credits endpoint. No separate boss system identified.

## Release and terminal routes

[MobyGames](https://www.mobygames.com/game/33472/legends-of-the-diamond/) and the [US NES listing](https://www.pricecharting.com/game/nes/legends-of-the-diamond) identify Legends of the Diamond as a 1992 release. The earlier copyright on screen does not establish the US release year. The 30-player pool and classic and modern stadiums are documented features. Only a sample of selections was exercised.

The [redirect review](redirect/r1-boundaries/review.md) and [scenarios](scenarios.json) record artificial visits to the final message and infield. For replay without the local scripts, use zero-based scenario indices. Start with 0–2 and save a clean snapshot at frame 2114. Restore it and clear trace before each branch. Replay buttons and writes in 5–10 for the ending branch alone. Disable tracing for the initial replay. Each following pair gives total frames and how many final frames to trace with aggregate collection and zero detail capacity. Release all buttons unless listed. Each step of n frames has a 31000n + 10000 operation limit and 30 second timeout. Addresses and byte writes are hexadecimal.

* Ending (14–15). Advance 300/1, save, write 066D=08, advance 44/2, 211/2, 132/2 and 95/2. Save at the roster, write 066E=0F and advance 104/1. Save again and write 007C=7F. Advance 204/2, 103/2 and 85/2. The middle window ends on SEE YOU AGAIN... at frame 3891. Hold A 3/3 and release for 129/1 and 12/3. Bank 13 at A000 during the presentation gives way to bank 11 after the fade. No separate credits roll established.
* Direct field attempt (16). Write 0043=02, advance 6/6, Right 42/3, Up+A 21/3 and Left+B 29/3. The field graphics were corrupt.
* Initialized field (17). Write 0043=01, advance 7/7, Down 40/3, Right+A 24/3 and Left+B 30/3. Bank 5 at A000 ran with banks 0 and 11 at C000. The final frame shows the infield and players. This bypassed ordinary hit setup.

The respective windows for 14, cumulative 14–15, 16 and 17 covered 999, 1339, 1689 and 2911 distinct physical instruction starts. All belonged to existing code. The counts overlap and exclude untraced frames.
