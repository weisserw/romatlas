# Gameplay research

## Identification
- Title screen (observed locally, frame ~300): "Faria - A World of Mystery & Danger!", (c)1989 Game Arts / Colon /
  Hi-Score Media Work, 1990 Nexoft, licensed by Nintendo of America. NES, MMC1 (SNROM-style: 128K PRG, 128K CHR, battery).
  Version: assumed USA release (English text); revision unconfirmed.

## Sources (hypotheses until confirmed)
- Manual text: https://mail.nesworld.com/manuals/fariaman.txt (not read this round)
- StrategyWiki: https://strategywiki.org/wiki/Faria/Controls and https://strategywiki.org/wiki/Faria/Table_of_Contents
  (walkthrough chapters: Tower of Gelve, Tower of Broww, Man-Eating Elephant, North Tower, Phantom Towers, Ice Tower; not read)
- https://www.hardcoregaming101.net/faria-a-world-of-mystery-and-danger/ (search summary): towns, overworld with
  separate battle screen, dungeons (towers and caves) with in-window combat; caves need a flashlight with battery.

## Locally confirmed (round 1)
- Title waits for Start (pad read at $CA7F/$CA92 into $F7; debounced double read; uses $6809 PRG-RAM scratch).
- File menu: RESTART / NEW GAME / COPY / ERASE; NEW GAME -> SOLDIER1..3 slot list -> name entry grid
  (A types letter, Start jumps cursor, END at bottom-right; Left does not wrap).
- Long intro cutscene (sage portrait, text pages advanced with A) -> starting town (frame ~7266).
- Town: 8-way-ish walking; entering a door shows a portrait/dialogue screen ("Stay in the inn when you want to SAVE").
- Town west exit -> overworld (fixed coastline, tower icon, castle). Random battle occurred within ~300 frames of
  walking; the character died (no equipment) and woke at the inn ("Are you okay? Did you have a nightmare?").
- Start/Select/A in town did not open an obvious menu in the attempted timing (unresolved).

## Not yet done
- RAM contract for HP/gold/location/progress flags; later towers, bosses, ending (see leads L-005).
