# Gameplay research: Shatterhand (NES, US)

Identity: title screen and internal title read SHATTERHAND, (c) 1991 Jaleco/Natsume, licensed by Nintendo of America. US release: 1991-12. Genre: side-scrolling action / beat 'em up platformer. The Japanese counterpart is Tokkyuu Shirei Solbrain; whether routes match is unchecked.

## Sources
- Release, areas, robots: https://en.wikipedia.org/wiki/Shatterhand ; release month: https://videogamegeek.com/videogame/72492/shatterhand
- Controls: https://almarsguides.com/retro/walkthroughs/nes/games/shatterhand/misc/controls/
- Test-mode code: https://almarsguides.com/retro/walkthroughs/nes/games/shatterhand/ and https://www.gamespot.com/games/shatterhand/cheats/ (read as a search excerpt)
- tcrf.net gave no usable page text and is not a source.

## Controls
D-pad moves, Down crouches, Up+A climbs a fence, A jumps, B punches (robot attacks too), Start pauses, hold Down+A for the robot lift. Locally confirmed: move, jump, punch, robot attack, pause. Fence and lift: source only.

## Progression
Opening stage first (stage id $00), then five areas in any order from STAGE SELECT, then the last area. Coins ($05C6/7) buy an attack upgrade (10), life (30 for a full refill) or an extra life (200) when crouching on platforms; all three purchases were run in stage $00. The power punches last until the player has been hurt three times. Stage $07 has a second kind of life-refill tile (30). Letters alpha/beta fill $05C4, two bits for each of three places; $05C3 is the timer of the robot's arrival, not a letter (corrected in round 4). Three letters call one of eight robots, and repeating a combination merges into a timed suit. Losing all lives leads to GAME OVER with CONTINUE/END.

## Confirmed RAM
$02 game state; $55 stage id ($00-$13); $2D cleared-area bits; $80-$83 player position; $05A2 player state; $05A6/7 player metasprite id (pose; NOT boss life); $05C4 collected letters; $05C3 robot arrival timer; $05C5 player life; $05C8 hits left with power punches; $071C lives; $060C robot type; $0600,X object type; $06F0,X object life; slot 0 is the boss.

## Shortcuts
- Stage warp from play: $55=id, $2E=0, $02=$1D. Ending: $02=$4C (not $20, which idles in state $21).
- Test mode: at PUSH START press A,A,A,A,B,B,B,B,A,B,A,B,A,B,A,B.
- Start anywhere in a stage: use the warp, wait for $02=$3E, then set $80-$83 (player), $30-$33 and $05E0-$05E3 (camera) and $38-$3F (limits). Recipe: `warp` in analysis/redirect/round-1-integrity/rt.py.
- Shop tiles in stage $00: power punches at column $4C row $19, life $8C/$3D, extra life $90/$4C. Stand on the tile and hold Down.
- Reversed gravity: rooms $66 and $67 of stage $07 and the room of boss B; hold A to the top of a jump.
- Ending name entry: high score in $05FD-$05FF, then $02=$22; the staff roll leads there after about 6,500 frames.
- After the last hit, boss D needs about 720 frames until TEST MODE returns.
- Boss stage ids: A $08, B $0C, C $0D, D $0E, E $12, F $11; last boss $13. Boss lives seen: A/B 32, C 64, D 32 each twin then 6, E 80, F 64, last 64 then 224.
