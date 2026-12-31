# Gameplay research

## Identification
- Title: "Stanley: The Search for Dr. Livingston" (NES, MMC3, 128K PRG + 128K CHR). Source: title screen
  rendered locally from boot, plus the ROM's own text and credits.
- On-screen credits (messages 116-119): design Joe Hitchens; producer Hal Rushton, Sculptured Software;
  programming Ken Moore; artwork Lorin Nelson and Joe Hitchens. Title screen: 1991 Sculptured Software, licensed by Electro Brain.
- Release: October 1992 in North America, according to search results for Wikipedia (https://en.wikipedia.org/wiki/Stanley:_The_Search_for_Dr._Livingston), NESguide (https://nesguide.com/games/stanley-the-search-for-dr-livingston/) and VGCollect (https://vgcollect.com/item/5671), checked 2026-12-30. gamesdatabase.org says 1991, which is also the copyright year on the title screen.
- The date is the only external fact here. The exact revision of this ROM is not established; everything else comes from the ROM.

## Structure (local evidence)
- Boot -> title -> diary slides (May 11/14, June 2) -> Port Harken -> overworld map.
- Overworld: 16x16 cell map with cursor `$A0/$A1`. An unexplored cell is entered by itself after a short
  delay; an explored cell is entered with A. Explored cells are bits in `$0500-$051F`.
- Side-view rooms: `$55` = room (62 rooms), `$52` = area; up to 8 enemies (`$06CF`), 8 projectile slots (the first two are the player's), moving platforms and pickups.
- Doors: 59 records selected by `$059B`, with per-door input condition (table 0:B513).
- Passwords: 8 digits, two of them the checksum, 7 checkpoints; a separate fixed digit string jumps to the ending (3:B4E7).

## Progression as told by the dialog (messages 2-115; order partly inferred from text)
1. Get the grapnel north of town; supplies were stolen, including the machete.
2. Visit each Kelka (temple); a key or seal is needed to enter. Seals named: Chikta, Eneto. A keeper of the first gate is the Mortuk.
3. Water-stone quest: find three stones in a western cave, throw them into the fountain (room 36), rain returns, receive shield/seal.
   The item test at F:ECF6 is a different thing: it lets the seal (0E) be laid down for the gate keeper in room 08.
4. Gourd of water, lightning stones, the Gut (a guardian that drops a key), key to the portal under the lake.
5. Golden fist to defeat the Alnuk at the gates; four keys and the iron breast plate open the final temple.
6. Meet Dr. Livingston; he stays. Leaving the temple starts the ship/ending slides and credits.

## Useful debugger controls (work RAM; results are artificial evidence)
| Address | Meaning | Use |
|---|---|---|
| `$03` | game mode (1 play, 6 map, 8 gate, 9 slides, A continue) | read |
| `$27` | event: 1 to map, 6 death, 7 door, 9 shift tile columns, B quake, D ending | poke |
| `$057E` / `$057B` | health (max $38) / lives | poke |
| `$BF`, `$0491+`, `$04A1+` | selected item, inventory counts | poke |
| `$A0/$A1`, `$07E2/$07E0` | map cursor, return position | poke then press A |
| `$059B` + `$27`=7 | force any door 0-58 | poke |

Routes and observed results: analysis/scenarios.json, analysis/tour.json, analysis/scenario-runs.json.

## Confirmed late-game chain
- Room 1A (stone heads): four landings on the head (`$8C`) start event 9, the head sinks and the player drops into room 1B. Matches the "jump high ... reach the heads" hint.
- Room 39 doors (event A) need `$04B5-$04B8` all set (the four keys mentioned in dialog is the likely meaning).
- Room 3B: enemy type 5A sets `$AD` when `$04B4`>=2 and `$04B9-$04BB` are set; the summit trigger (event B) then runs the quake and the ending.
- Password screen: Select in play; left/right move, up/down change, Start/A/B accept. Digits 00 01 07 0B 0C 0D 08 01 go straight to the ending.
- Stats: `$057C` strength (added to melee damage), `$057D` shield (subtracted from damage taken).
