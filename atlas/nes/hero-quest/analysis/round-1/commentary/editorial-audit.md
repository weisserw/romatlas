# Final editorial review · pass-001

The working state and map match the frozen commentary input. Reused the review of the 369 code regions, 150 classified data, text and image regions, and 2 unknown boundaries. All 521 entries and 974 unit records retain their ranges and source locations. Edits keep the assembly line numbers used in the redirect evidence. Inventory summaries were updated for revised names and explanations.

## Corrections and checks

* Checked immediate address construction as well as direct operands. [ExpandSpriteFrame](source/game.asm#L8744) adds the scaled frame index to SpriteFrameRecords in pair 4/5. [PrepareFadeTargets](source/game.asm#L10909) uses SharedSpritePalette in the fixed pair. The menu and dungeon palettes, class names, click lists, default names, map and projection sources, digit divisors and pattern transfers now use symbolic low and high bytes. [Aliases](source/symbols.inc#L798) document the effective window. The first pair of default strings at CPU $FDD3 and $FDDB feeds name entry. Similar bytes at $FDEA are separate.
* Reviewed scratch use across mode changes. Corrected map marker, attacker count, grid, orientation, input and rendering aliases. The 33 BIT skips retain their exact operands and distinct immediate-load entries. Checked naming for generated placeholders and address suffixes. Small literal dimensions, counts, positions, arithmetic and unassigned values remain numeric where the surrounding instruction or structure gives the clearest reading.
* Followed [the five-byte decoder](source/game.asm#L16754) and [word controls](source/game.asm#L16623) to check 178 distinct packed text offsets. The script [messages.py](../analysis/editor/messages.py) reads consecutive five-bit codes from PRG 12/13, masks alternate glyphs for inspection and uses a bounded prefix. Message IDs describe their function. Updated spell, weapon, trap, quest, Death Mist and credits names. This establishes static content and consumers, without claiming all messages occur during ordinary play.
* The review does not establish individual sound tracks, every packed asset boundary or all quest-specific scratch meanings. See [uncertainties](uncertainties.md) and [redirect review](../analysis/redirect/r1/review.md). Physical $085A2 and $1C888 remain unknown. Neither fidelity nor editorial acceptance changes the classification.

## Credits route for the next bounded gameplay check

The [title loop](source/game.asm#L6713), CPU $B350 in PRG [0,1,14,15], tests $45 (held Select), $47 (held A), $46 (held B), then positive $42 (Right) before it tests Start. [Controller unpacking](source/game.asm#L10712) derives the axes from the raw d-pad bits. [ShowTitleCredits](source/game.asm#L7262), CPU $B7B5, draws eight packed strings for programming, graphics, additional graphics and music. Their bank-relative offsets are $3C57, $3C61, $3C6B, $3C73, $3C78, $3C87, $3C91 and $3C97. [Exit](source/game.asm#L7346) uses [WaitForConfirmation](source/game.asm#L11090) and jumps back to title setup.

Suggested unedited controller-1 experiment from fresh start, using [the saved conventions](../analysis/scenarios.json). Run 360 released frames, 4 frames holding Select+A+B+Right together, then 75 released. Inspect the rendered screen and instruction fetches at $B7B5 and the wait. Press Start for 4 frames, release for 90 and check the title loop. This is a static prediction pending the separate gameplay check. No evidence links this screen to either remaining byte.

## Acceptance

The [official audit](audit.json) checks scaffold identity, source references, naming and byte fidelity. [Verification](verification.json) and the [reading copy](reading-after.asm) accompany the current [buildable listing](source/game.asm). This is a source acceptance decision only.
