# Gameplay research — round 001

ROM startup copyright Taito 1993 and title screen confirm The Flintstones:
The Surprise at Dinosaur Peak (NES); exact regional revision remains unverified.
Local title capture: round-001/intro-end.png.

Manual search: https://www.digitpress.com/library/manuals/nes/Flintstones%2C%20The%20-%20The%20Surprise%20at%20Dinosaur%20Peak.pdf
Select switches Fred/Barney; A jumps, B weapon; Up+A special item.
These controls are sourced hypotheses until locally tested.

https://www.gamemite.com/games/the-flintstones-surprise-at-dinosaur-peak/cheats/
reports title code A,B,Right,A,Down×4,B,Left×2,B,A,Start opens Debug Mode,
Normal/Nohit followed by starting level select. Test planned as ordinary input
shortcut; no Game Genie ROM modifications permitted or used.

Local confirmation: corrected cheat accepted. Debug Mode appeared after an
additional Start and 180-frame transition. Down selects Nohit; Right increments
hexadecimal starting stage. Start with index00 initializes house/yard gameplay.
Durable selector snapshot: round-001/level-select.snapshot; successful stage00
snapshot: round-001/level0.snapshot. Reassert buttons:[] after restoration.

Selector confirmation:00 house;05 surfing;09 story dialogue;60 purple cave;
77 quarry.40 malformed repeated tiles. Numeric selector order is not established
as chronological levels. Last selectable candidate did not yield ending. Each
visit exercises right+jump6, right+weapon6, switch2, right+jump+weapon6, release2
frames with tracing. Full recipes/results in stage-N-result.json and visit.py.
No RAM/register edits used: built-in selector supplies initialized transitions.

Redirect r001-a source-guided progression correction: bank10 $8139 reads78-entry slot→StageId table$8881. Slots35/36 produce IDs$23/$24 and special initialization compares. Prior60/77 actually map to$13/$09. These are concrete experiment targets; chronological interpretation remains tentative until screens.
External targeted research (2026-12-11): https://strategywiki.org/wiki/The_Flintstones%3A_The_Surprise_at_Dinosaur_Peak/Dinosaur_Peak_Interior describes final two-phase fire dinosaur fight, final cutscene after defeat; https://tasvideos.org/GameResources/NES/TheFlintstonesTheSurpriseAtDinosaurPeak notes two input frames before final boss text. These are version-unspecified hypotheses, not ROM structure evidence. They motivate inspect35/36 for boss text/arena and transition flags instead of repeating high numeric selectors. No ROM/assets downloaded.

Round002 redirect local confirmation: recovered ending wait8769/877F on first ScriptMotionMode0698. Artificially clearing it from prior ending-cutscene snapshot advances to Kids reunion, volcano family joke and staff credits (Programmers through Presented by). Exact source-guided wait/delay patches and bounded inputs in scenarios.json and redirect/r002-a/credits.json. This supersedes prior unvisited-credits status; natural boss/script completion and final reset remain unproved. No new external gameplay claim.
