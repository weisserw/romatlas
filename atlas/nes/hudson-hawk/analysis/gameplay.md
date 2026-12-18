# Gameplay research

Game: **Hudson Hawk** (NES, USA), Sony Imagesoft / Ocean, ROM copyright 1991; US release February 1992 (Wikipedia, VGCollect, NESguide and vgmrips agree; VideoGameGeek says 1991 without a month). Identified from the ROM itself:
bank banners ("HUDSON HAWK ** 28/10/91"), level bank titles and the on-screen copyright
(Tri-Star Pictures, Sony Imagesoft, "Developed and Designed by Ocean"). Music driver banner in bank 5.

## Sources (hypotheses until confirmed locally)
- https://almarsguides.com/retro/walkthroughs/nes/games/hudsonhawk/ - infinite-lives code for the USA version.
- https://almarsguides.com/retro/walkthroughs/nes/games/hudsonhawk/misc/controls/ - controls.
- https://en.wikipedia.org/wiki/Hudson_Hawk_(video_game) - premise (search-result summary only).
- https://www.tcrf.net/Hudson_Hawk_(NES) - returned HTTP 526; not consulted.

## Controls
| Input | Sourced | Local result |
|---|---|---|
| D-pad | move; up climbs/enters, down crouches | left/right movement confirmed |
| A | jump | confirmed |
| B | tap throws ball, hold punches | not individually verified |
| Start | begin / resume | confirmed: opens the pause/status screen and resumes |
| Select | source says it opens the status screen | in this ROM it cycles MUSIC+FX / MUSIC / ... inside the Start pause screen. $AE58 (bank 6) checks only Start, and one Select press in bank 1 room 0 did not pause |
| A+B while paused | quit | confirmed |

## Cheat (title screens)
Up, Up, Left, Left, Right, Left, Down, Select. The source lists a ninth press (another Select);
the ROM compares exactly eight bytes (bank 6 $8121) and sets $F6=$FF after the eighth. Confirmed
locally by inputs. $C75B skips the life decrement while $F6 is negative (static).

## Progression
Stage starts come from $C752, stage ends from the object code; both confirmed at runtime. The order of
rooms inside a stage is read from exit records and was not walked naturally.
1. Level 1, Rutherford's auction house: bank 0 room 8 (rooftop), 9 (street), 0-4 (floors), lift shaft
   bank 4 room 5, ducts bank 1 rooms 0-5, safe room bank 4 room 7, horse-statue screen bank 4 room 13.
2. Level 2, Vatican: bank 1 room 7, bank 2 rooms 4, 3, 5, 2, bank 1 room 8 (dome), bank 2 rooms 6-7,
   clear screen bank 4 room 14.
3. Level 3, da Vinci's castle: bank 3 rooms 2, 1, 5, 4, 3, 6, 7, 11, 0 (gold machine), crystal screen
   bank 4 room 15, ending text, top ten, title.
Bank 1 room 6 (pipe, start record only) has no incoming exit in the decoded records; its route is open.

## State useful for experiments
| Address | Meaning |
|---|---|
| $57/$58, $59/$5A | player x, y |
| $0231/$0232/$0233 | requested room / entry / bank; room $FF means no request |
| $0428-$042A | current room / entry / bank |
| $73 | level 0-2 (3 = ending) |
| $F2, $F3 | lives, energy |
| $F9 | continues |
| $EF-$F1 | BCD score |
| $1F | player state; $8D-$94 object types |
| $044B | negative value starts the life-loss path |

Release date sources: https://en.wikipedia.org/wiki/Hudson_Hawk_(video_game), https://vgcollect.com/item/5703,
https://nesguide.com/games/hudson-hawk, https://vgmrips.net/packs/topic/4731,
https://videogamegeek.com/videogame/85293/hudson-hawk (search results read, pages not opened).
