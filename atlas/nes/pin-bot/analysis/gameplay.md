# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Pin Bot

[Title](d1/title.png) confirms Rare 1988, English Nintendo of America screen, NTSC debugger. Exact retail revision unverified. [NES manual](https://www.digitpress.com/library/manuals/nes/Pin%20Bot.pdf#page=4) suggests D-pad and A flippers and B pause. [Controls](https://wiki.consoleclassix.com/nes/pinbot.html) suggest Start/Select nudges. [Review](https://nerdbacon.com/pin-bot-nes/) suggests planets, extra balls, six color stages via Solar bonus during multiball, enemies after stage one. Treat as hypotheses. No built-in password used. The [cheat page](https://www.consoledatabase.com/cheats/nes/pinbot/) mentions an external cheat device, excluded.

[Replay](scenarios.json) confirms scrolling attract screens, 1–4 player menu, Start for solo, B held then released from plunger, A and left together during play. B pause unverified. Input bit checks at 84F4/8501 support nudges, repeated presses risk a penalty. A047 switches palette sets via D4, with 1F becoming 7F then increments of 20 up to FF. This is separate from planets and does not establish a campaign ending. Two balls, DF playfield and bonus bursts, final animation and scores visited using shortcuts. No dedicated boss or credits route established.

The headerless PRG+CHR CRC32 D19ADDEB agrees with the [US NES catalog entry](https://nesdir.github.io/D19ADDEB_USA.html) for 1990. The [Nintendo manual](https://www.digitpress.com/library/manuals/nes/Pin%20Bot.pdf#page=3) uses Pin Bot and describes six levels with threats to the flippers and ball. The title copyright year differs from the US release year.

## Redirect r1

[Edited route](redirect/r1/route.py) repeats prior menu, live and drain with tracing off. After the drain snapshot at 3177, [scenarios](scenarios.json) ff uses DF as the stage input to the known transition, reaching FF and live play. The next snapshot starts zone3 under [14,0,1,15]. [Log](redirect/r1/route.log) arrays show $04,4A,D4,DB,6B7,6B9..BB. EF83 packs [1,1,0] to 05, CAD5+5 gives 13, 8650 computes variant 3 or 4 and this run selects 3. [BONUS](redirect/r1/zone1.png), [travel](redirect/r1/zone2.png), [replacement](redirect/r1/zone3.png) and return to play accompany first slot replacement by type 2. [Aggregate](redirect/r1/zone.json) after restoring ff covers five three-frame suffixes only. RAM PCs lack ROM identity. A type change and upper palette stage do not establish a natural Solar award, distinct boss or campaign ending. No further distinct terminal path evident beyond the previous final-ball score sequence.

## Round 2 · variant timing

[Edited trials](d2/zone.py) and [results](d2/zone.log) delayed the variant 3 setup from ff by one to three frames to test the random bit at 8660. All three repeated variant 3 at state 52. No new milestone, no variant 4 exclusion. Reuse the longer zone3 sequence. The remaining isolated bytes lack any link to further zone play.

## Redirect r2 · first-place credits

The earlier scores route missed the [first-rank test](../commentary/source/game.asm#L21076). E1C0 checks owner <4 after sorting, then E1C7 jumps to [scroll setup](../commentary/source/game.asm#L3425). Pair four A033 indexes two 159-byte arrays at file 80C6 and 8165 with camera / 8. Row seven gives A248, file 8258, the first credit heading. [Replay](redirect/r2/credits.py) uses the scores branch plus $600=63, decimal 99 in the leading score group. [Log](redirect/r2/play.log) shows first rank 00, state 3A, camera 0031 then 00F4 and [credits](redirect/r2/credits.png). After a snapshot at 3912, set the camera to 0580 with timer 1 per [exit check](../commentary/source/game.asm#L3512), reaching state 24. A advanced the [initials cursor](redirect/r2/entry.png) to 1 and wrote A. Both patches in [14,0,1,15]. No natural reachability claim or evidence of a separate boss. This supersedes the earlier unavailable credits assessment. The first outer process budget of 80 s expired without usable output. The completed run allowed 250 s.
