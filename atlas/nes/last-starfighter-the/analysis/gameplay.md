# Gameplay research

## Round 1
The Last Starfighter, NES, Mindscape. US likely from Nintendo of America notice, revision unverified. The [manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/The-Last-Starfighter-Game-Manual.pdf) suggests 15 command ships. A [NES playthrough description](https://www.youtube.com/watch?v=I9FI6kxb6_E) suggests horizontal speed control, waves and a rightmost landing strip for destruction and escape. These guided the index and landing search.

Local confirmation in [scenarios](scenarios.json). Start enters selection and starts play. Select sets two-player flag. Idle enters demo. Vertical movement and B shooting agree with $98EF and flight score. $6F is zero-based level, $70 lives and $71 player task. $95A5 counts down $6E to land prompts, $9774 checks player and pad and $9796 jumps into landing. The edited task shortcut tests bonus and escape separately from terrain navigation. Last index $0E skips part of landing scroll, successful escape resets to level one. No separate credits or boss confirmed. Game Over leads to Hall of Fame. No passwords tested.

### Cartridge identification
Both local CRC32 values (PRG CAF9CC4C and CHR F6EFA754) match [NesCartDB NES-LM-USA](https://nescartdb.com/profile/view/1254/the-last-starfighter), confirming the US version. The 1990 release agrees with [The Legend of NES](https://www.thelegendofnes.com/licensed-games/l-licensed-games). [Kotaku](https://kotaku.com/games/the-last-starfighter-1) describes the scrolling shooter and the ship's ability to turn in either direction.
