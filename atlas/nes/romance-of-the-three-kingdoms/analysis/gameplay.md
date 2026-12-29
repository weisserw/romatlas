# Gameplay research

Title: Romance of the Three Kingdoms (NES, US release, Koei, 1989). External statements are hypotheses until the "local" column confirms them.

Sources: manual scan text https://archive.org/download/NESManuals/Romance%20of%20the%20Three%20Kingdoms%20%28USA%29_text.pdf ; https://strategywiki.org/wiki/Romance_of_the_Three_Kingdoms ; https://nesguide.com/games/romance-of-the-three-kingdoms/ ; https://www.gamesdatabase.org/game/nintendo-nes/romance-of-the-three-kingdoms ; https://en.wikipedia.org/wiki/Romance_of_the_Three_Kingdoms_(video_game) . Version: US NES cartridge; the ROM's own title field reads ROMANCE-NES10.

## Rules and controls (source: manual) and local status

| fact | local confirmation |
|---|---|
| Five scenarios (189, 195, 201, 208, 215 AD), 0-8 players, 58 states | all five scenarios started, games with 0, 1 and 2 players run; year offsets are the four words at 0:$B5BC |
| Up/down changes a menu cursor or digit, right adds a digit, A confirms, B cancels or shows the map; left = first answer (Y), right = second (N) | used in every route below; bytecode at 15:$D85B, $EE51, $CD2D |
| Commands 1 Move, 2 War, 3 Send, 4 Recruit, 5 View, 6 Give, 7 Develop, 8 Train, 9 Search, 10 Diplomacy, 11 Trade, 12 Appoint, 13 Pass, 14 Quit/save, 15 Other | menus seen; dispatchers 2:$931D and 2:$A006 |
| Scenarios 1-2 need 30+ states with Loyang (20) and Ch'angan (21) and the master in one of them; 3-4 need 40; 5 needs all 58; a partial win continues with the goal of all 58 | bytecode 0:$813C matches exactly; both endings displayed (artificial ownership; see scenarios.json) |
| Battles last at most 30 days; move, attack (regular, simultaneous, fire), flee, pass, view, recon | loop bound at 1:$8F06; move and two attack types used |

## Useful shortcuts

- No password or cheat was found. Quit (14) then two confirmations reaches the "Produced by Kou Shibusawa" screen in ordinary play; it is an endless loop.
- `analysis/r1cases.py` builds artificial saves (unify, partial, gameover, succession, monthN) from a turn snapshot by running store bytecode in the game's own interpreter.
- With 0 players the game plays itself. At strength 10 and a warlike personality a watched battle came in the second month (scenario 2).
- With two players, player 2 answers and gives orders on controller 2.
- `analysis/redirect/r1-a01/win.py` ends a battle by taking the defender's rice; `load.py` in the same place exercises Load data. Both are artificial.
