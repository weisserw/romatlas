# Gameplay research

External statements are hypotheses until marked "confirmed locally".

## Release and genre (sourced)

- Adventure Island II: side-scrolling platform game for the NES, developed by Now Production
  and published by Hudson Soft. US NES release: 1991, in January (Wikipedia) or
  February (Time Extension); the month is not settled. The ROM's title screen carries a 1990 copyright date (confirmed locally).
  - https://en.wikipedia.org/wiki/Adventure_Island_II
  - https://timeextension.com/games/nes/adventure_island_ii (search summary only, page not read)
- Distinctive feature: rescued dinosaur friends that can be stored and ridden: a blue camptosaurus
  (heart), red camptosaurus (spade), pteranodon (clover) and elasmosaurus (diamond), each with its
  own movement and attack, plus a skateboard and stone axe. (Wikipedia, same page.)
- Eight islands, each with a boss. Losing to a boss moves it to another stage (Wikipedia; code below).
- Hidden eggs hold keys to bonus zones, item rooms or shortcuts to the next island (Wikipedia). Confirmed locally in round 3, see below.
- Warps are used on islands 1, 3 and 5 (speedrun wiki; locations are not given in text).
  Confirmed in the ROM: the only warp room eggs are in the spawn lists of stages 37, 21 and 22, on islands 1, 3 and 5:
  https://kb.speeddemosarchive.com/Hudson's_Adventure_Island_II/warps

## Codes (sourced)

Source: https://almarsguides.com/retro/walkthroughs/nes/games/adventureislandii/

| Claim | Local status |
|---|---|
| World select: Right, Left, Right, Left, A, B, A, B, then confirm with A | Code bytes confirmed: A:A79E holds 01 02 01 02 80 40 80 40, compared with title pad history at $0320 by A:B1A6. Confirmed in play: the code opens WORLD SELECT MODE and A starts the chosen island. |
| Keep items: hold Left and press START at game over after finding a hidden bee room in the first cave | Confirmed in code and with patched RAM (round 3): the stock survives CONTINUE only if any direction is held and the bees were found. The item room entered from stage 20, on island 1, gives the bees first. |

## Locally confirmed model

- Main state $70, substate $71; a fade (state 0A) moves to $8C/$8D.
  0 title, 1 map/item select, 2 play, 3 life lost, 4 final win, 5 ending/credits, 6 warp room (skip this island),
  7 item room, 0B debug select, 0C debug menu.
- Stage id $D2, world $D0 (1-8), map node $D1, boss node $F5. Boss stage id is $4F + world (F:F674).
- Lives $07D2, energy $07D3, mount $7C (high nibble: 0 none, 1-5), score digits $07D8-$07DC,
  carried items $07C8-$07CC, debug flags $F8.
- Boss relocation: A:BD01 moves $F5 to the next open node when a life is lost at the boss node after the boss
  scene has begun. If there is no open node the boss stays. This matches the sourced description (static reading, not observed in play).

## Sources that failed

- StrategyWiki and GameSpot returned HTTP 403.
- tcrf.net returned a page whose content was mostly instructions addressed to AI agents and no game
  facts. Nothing from it was used or acted on.

## Added in redirect r1-semantics

- Confirmed in play with patched RAM: heart card blue, spade red, club pteranodon, diamond elasmosaurus. Hidden eggs give keys;
  a touched key calls a cloud that lifts the player to the bonus area, item room or warp room.
- Bosses by island (names from the picture): 1 plant pod with vines, 2 hermit crab, 3 pincered insect in the sand, 4 octopus,
  5 blue beetle, 6 blue bird, 7 scorpion, 8 caterpillar that turns into a winged insect.
- TV Tropes also calls the second boss a large hermit crab (search summary): https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/AdventureIsland
- No natural route to the debug menu was found in the code, so it needs a changed ROM or RAM. The Cutting Room Floor gives file offset 14A68 (search summary, page not opened):
  https://new.tcrf.net/Hudson%27s_Adventure_Island_II_(NES) . That byte is the substate operand at A:AA58, confirmed locally.
- No online list of enemies was found.

## Added in redirect r3-acceptance

With patched starting points, so these show mechanics, not natural reachability (scenarios.json):
- Hidden egg, key and lift lead to the bonus areas (stages 59 and 5E). Falling out returns to the saved screen without losing a life.
- The item room returns to its stage. In the warp room NO returns to the stage and YES leads to the next island.
- Stage goal, energy tally, egg pick, island walk, item screen and the next stage follow each other.
