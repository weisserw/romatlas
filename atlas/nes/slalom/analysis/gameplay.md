# Gameplay research

## Identity
**Slalom** (NES), developed by Rare and published by Nintendo, US release 1987; genre: skiing/racing sports.
Local evidence: the title screen reads "SLALOM ... 1986 RARE LTD. LICENSED EXCLUSIVELY TO NINTENDO BY RARE
COIN-IT INC.", and PRG $8000 and $FFA7 hold Rare copyright notices. The month is disputed: Wikipedia and
djcube say August 1987, one search result said March 1987. 1986 is the copyright and arcade (VS. Slalom) year.

Sources (external text is background, not classification evidence):
- https://en.wikipedia.org/wiki/Slalom_(video_game) : release, developer, 24 runs on three mountains.
- https://almarsguides.com/retro/walkthroughs/nes/games/slalom/misc/controls/ : controls.
- https://djcube.co.uk/rare-review-slalom/ : hazards, time-out rule. Its "27 courses" conflicts with this ROM.
- https://archive.org/download/NESManuals/Slalom%20%28USA%29_text.pdf : manual, seen only as search excerpts
  (freestyle, solo bonus, 24 records).
- Not readable (HTTP 403): MobyGames page and the video-games-museum FAQ PDF.

## Controls
- Menu: directions cycle the mountain, Select toggles 1/2 players, Start begins (confirmed locally).
- Race: Up tucks (faster), Left/Right steer, Down snowploughs, A or B jumps, Start pauses.
  All of these were confirmed locally; see scenarios.json (S11 jumps, S13 pause, S22 snowplough).
- Freestyle (manual): ride a mogul without pressing jump, then hold Down in the air with Left/Right poses.
  Code agrees: $AF6C needs flag $68, set when a mogul launches the skier at speed; $833B adds to $0735.

## Progression
- 24 courses: Snowy Hill, Steep Peak, Mt. Nasty, 8 runs each. The menu can start on any mountain.
- Each run must finish inside its par time. The leftover seconds plus freestyle points become the solo bonus,
  which removes rival skiers from the next run. The code uses only the seconds digits; whole minutes are ignored.
  Running out of time ends the game (records, name entry).
- No ending exists in the code: $8CA7 advances run counter $0A, and after run 8 it switches to the next
  mountain and adds 7. Later mountains therefore resume at run 7, and $9648 cuts par time per lap.

## Useful RAM (patch recipes in scenarios.json, drivers in analysis/tour.py and analysis/coverage_run.py)
$02 NMI state, $0A run counter, $0C mountain, $0D player mode (bit 7 = player 2 active), $0F player state,
$10-$12 distance, $13 lane, $14 speed, $16 heading, $7D-$7F time, $0733 time bonus, $0735 freestyle,
$0739 solo bonus, $0790 song, $0793 race active, $0794/$0795 timers.
