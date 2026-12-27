# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1
RoboCop 2 for NES, likely US release (English Data East USA 1990/Ocean splash, Orion branding). NTSC debugger. No independent revision match. https://gamefaqs.gamespot.com/nes/587575-robocop-2/cheats and https://www.gamemite.com/games/robocop-2/cheats/ describe the two-controller stage shortcut. Local code at $EB08 confirms the held Up+Right on port 1 and Down+Left on port 2 test, B edge advances $59 modulo 14, A resets. The input chord itself was not played. Down then Start on Continue with RAM $59 chosen directly was tested. Start on the top choice clears it. See scenarios.json.
Menu also shows Hi Score, player count, music and sound options. Start advances briefings and dismisses the ending. Right plus A/B moved, jumped and fired in side view. The first mission shows River Rouge. $59=10 reaches Civic Centrum, 12 reaches Centrum Roof and 13 reaches three successive boss fights. The engine compares $59 against 14 after increment and enters $F841. $065C=1 at each fight loop simulates a positive exit. End screen with credits confirmed. Stage index 20 is a face puzzle outside the menu selector domain. Forced stage entries test only the mechanics of the underlying dispatch, without establishing legitimate bonus prerequisites. No password needed for the experiments.
Stage index 24 initialized the shooting gallery with ammunition display and crosshair. Stage 20 displayed the gridded face scene, no puzzle solution or interaction confirmed.

### Release and manual cross-check
The US NES release of RoboCop 2 dates to April 1991 per https://nescartdb.com/profile/view/1280/robocop-2 and the US NES-2C entry at https://gamefaqs.gamespot.com/arcade/568620-robocop-2/data . The earlier copyright year on screen is distinct. The NES manual at https://www.world-of-nintendo.com/manuals/nes/robocop_2.shtml describes steering jet platforms with the control pad while pressing B for thrust to reach Nuke supplies. Manual-based, no claim of a local jet test.
