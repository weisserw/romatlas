# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 local evidence
NFL (English NES, title shield and 28 NFL team names, region/revision uncertain). Local frames and debugger observations in [scenarios](scenarios.json) sufficed for route and clock tests, no external guide needed. Input is a whole buttons array. Start opens game type with one or two players, either with handicap or without. Default selections via A and Start go through league and team choice. Bills vs Falcons gave a kickoff decision, on-field play and ticking game clock. A/right, right and A were exercised during the live segment. Specific ball handling controls were not isolated. Scoreboard shows second half and a final score with replay prompt in edited scenarios. No password or boss route evident. Use $81 state $12 with $82 quarter 2 or 4 and $85-$88 zero during active play as in scenarios.json. Session snapshots require replay.

## US identification and play calling

CRC32 of PRG after the 16-byte header is 35B6FEBF, matching [NFL (USA), NES-FN-USA](https://gamehacking.org/system/nes/all/71). [Arcade History](https://www.arcade-history.com/game/55393/nfl-model-nes-fn-usa) dates the US release to 1989. [MobyGames](https://www.mobygames.com/game/17618/nfl/) describes the foldout playbook. A [playthrough](https://www.youtube.com/watch?v=0uVZyKQ852w) describes calling plays during the scoreboard and the Super Bowl option. [A gameplay review](https://americanluchalibre.com/nfl-football-nes/) suggests direction with B then direction with A. Check for changes to play selectors before a scrimmage down. These external control descriptions remain hypotheses until tested locally.

## Round 1 redirect

[Natural replay](redirect/r1-cuts/route.py) and [log](redirect/r1-cuts/route.log) with token, absolute frame, bank context, PC and hex RAM $80–88, $92, $A2–AA, $B2–BA. At 4027 the first down had already entered defensive revision ($27). B+Right then A+Up made $AA=$18 and $A2=$1C by frame 4038, before the repeated A chord. The direction row gives 12, column zero, defense adds 16. [18-frame trace summary and physical fetch starts](redirect/r1-cuts/chord.json) includes ReadPlayChord 120338, DecodePlay 120749, BiasDefense 120734, BuildFormation 127915. [Revised formation](redirect/r1-cuts/revised.png) and [first down at 4382](redirect/r1-cuts/down.png). This confirms a defensive call during revision, not the initial scoreboard timing or a specific play name.

## Round 2 restart
Use the full eleven 120-frame waits after frame 2707 in [logged scrimmage](redirect/r1-cuts/route.log). The script has only five. [Earlier branch](d2replay.py) used those five, then forced final score from frame 3662. After 490 released frames and Start for six, [game type](d2return.png) returned. See [scenario](scenarios.json).
