# Editorial audit, round 1

## Scope
- All of game.asm was read once in a compact view: routine headers, notes, labels and operands. For the
  stub copies in banks 1-5 and the headers that only refer to an earlier format, the distinct
  comment texts were read instead of every copy.
- symbols.inc was read in full. Every name in a comment that looks like a symbol was checked
  against the definitions.
- The map is unchanged since pass-001. No byte changed kind.

## Redirect findings applied
- The triggered trap is a collapsing floor (LemmingWalk, AnimateTraps, TriggeredTrapTiles, TRAP_TRIGGERED).
- A shrug followed by a builder shows one wrong tile; a basher shows none (AssignMiner).
- A digger on a trap victim moves its height-table index to 6 (AssignDigger). The handoff says that
  this cuts the rise short. By the tables that holds for an early press only, so the note says so.
- Sources of BuildResidueBank0 to 5, and the age of StaleProgramImageInChr and StalePasswordText.
  The byte comparisons were run again before the text was changed.

## Other fixes
- LemmingBlock said that a new blocker may fall to solid ground first. A fall in fact loses the skill.
  LemmingWalk now says the same for all skills that still have to reach their place.
- LemmingTrapSwung reads its table only up to the last byte because the trigger tick advances the
  animation once; this is now noted.
- The wide trap's range and the menu's A, B and SELECT branch had no note.
- FollowGround named a bare 2 instead of FOLLOW_WALL. ScreenMessages announced three special
  characters and explained two.
- Names: TEN_SECONDS_MAX (was MINUTES_MAX_TENS), MAP_TOP_Y (was MAX_CEILING_Y), toTriggeredTrap
  (was largeOneShotTrap), SPR_MENU_POINTER for the menu pointer that was shown as SPR_PANEL_BOX. A duplicate
  constant was removed.
- New constants for menu steps, blank tiles, trap frame counts, the panel delay and password record sizes.
- gameplay.md: menu and password controls corrected and the briefing added.

## Menu buttons
The task for this pass stated that only A acts on the selected menu item. The code tests A, B and
SELECT together, and all three worked with controller input alone
(analysis/scripts/menu_buttons.py). The source comment was right and stays.
START begins the level from every choice.

## Accepted limits
- 533 immediates stay as numbers, stub copies included: distances, positions, tile phases, loop
  counts, attribute bytes, zero and one.
- Open questions and data of unknown origin are listed in uncertainties.md.
- Several behaviours were seen only with edited RAM; uncertainties.md says which.
- "No caller" and "unused" rest on static search and partial tracing.
- The region (US, 1992) is well supported, not proven.
