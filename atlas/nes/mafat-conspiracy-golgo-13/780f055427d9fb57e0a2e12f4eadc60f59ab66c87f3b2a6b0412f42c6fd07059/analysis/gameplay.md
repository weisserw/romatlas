# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, English NES

Title frame [act](r1/act.png) identifies The Mafat Conspiracy, ©1990 Vic Tokai / Saito Pro, licensed by Nintendo of America. USA likely, exact revision unconfirmed. NTSC debugger. [Cheat compilation](https://es.scribd.com/document/602882100/Manual-de-Trucos-Family-NES) warns the Japanese act-select trick does not work in the American version. Unverified. The local stage selector at $E18B is structurally present. $C327 loads zero before an unconditional branch. No natural selector entry established. No password used.

Tested the title's Start prompt and Select to skip regular sequences, with fresh presses after releases. $8B45 in banks 4/5 makes skipping conditional on scene and pending state. A plus Right jumps in 1-1. Right advances, B and directional variations exercise action logic. See [scenario checklist](scenarios.json). Natural route reaches Act 1 in Paris and street gameplay. Modes 0,1,2,3,4,6,7 yielded street, train, road, first-person maze, wind display, boss duel and cinematics respectively. Mode 5 dispatches to pair 6/7 at $80CC. Natural trigger unresolved. Scene $25 displays an ending sequence with staff captions and suppresses the regular skip. These are game observations, with later sections reached by debugger as detailed in the checklist.

## Round 1 redirect • Stage Select

[Mode 5](redirect/r01-tail/menu.png) was reached through an artificial scene transition. The first row VISUAL opens the [scene selector](redirect/r01-tail/sceneid.png) after the fade and launches [scene 01](redirect/r01-tail/visual.png). B enters mode 9 and the second controller changes audio request indices. [Inputs](scenarios.json) and [RAM summary](redirect/r01-tail/supplement.txt) confirm both controls. No ordinary activation established. [Writer review](redirect/r01-tail/review.md) covers stage, maze, scope and script candidates.

## English title and release

The [English instruction manual](https://www.scribd.com/doc/277610329/The-Mafat-Conspiracy-Manual-NES) calls the game The Mafat Conspiracy. [MobyGames](https://www.mobygames.com/game/10275/the-mafat-conspiracy/releases/) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587429-the-mafat-conspiracy-golgo-13/data) list the US NES release in 1990. The [game overview](https://nintendotapes.info/game/the-mafat-conspiracy/) describes the switch between side-scrolling action and first-person mazes. The local street and maze scenarios confirm both perspectives. These sources identify the release, without establishing the precise cartridge revision.
