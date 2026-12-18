# Final editorial review · pass-001

At pass-001 acceptance the working state and map matched the frozen commentary input. Reused the review of the 369 code regions, 150 classified data, text and image regions, and 2 unknown boundaries. All 521 entries and 974 unit records retain their ranges and source locations. Edits keep the assembly line numbers used in the redirect evidence. Inventory summaries were updated for revised names and explanations.

## Corrections and checks

* Checked immediate address construction as well as direct operands. [ExpandSpriteFrame](source/game.asm#L8744) adds the scaled frame index to SpriteFrameRecords in pair 4/5. [PrepareFadeTargets](source/game.asm#L10909) uses SharedSpritePalette in the fixed pair. The menu and dungeon palettes, class names, click lists, default names, map and projection sources, digit divisors and pattern transfers now use symbolic low and high bytes. [Aliases](source/symbols.inc#L798) document the effective window. The first pair of default strings at CPU $FDD3 and $FDDB feeds name entry. Similar bytes at $FDEA are separate.
* Reviewed scratch use across mode changes. Corrected map marker, attacker count, grid, orientation, input and rendering aliases. The 33 BIT skips retain their exact operands and distinct immediate-load entries. Checked naming for generated placeholders and address suffixes. Small literal dimensions, counts, positions, arithmetic and unassigned values remain numeric where the surrounding instruction or structure gives the clearest reading.
* Followed [the five-byte decoder](source/game.asm#L16754) and [word controls](source/game.asm#L16623) to check 178 distinct packed text offsets. The script [messages.py](../analysis/editor/messages.py) reads consecutive five-bit codes from PRG 12/13, masks alternate glyphs for inspection and uses a bounded prefix. Message IDs describe their function. Updated spell, weapon, trap, quest, Death Mist and credits names. This establishes static content and consumers, without claiming all messages occur during ordinary play.
* The review does not establish individual sound tracks, every packed asset boundary or all quest-specific scratch meanings. See [uncertainties](uncertainties.md) and [redirect review](../analysis/redirect/r1/review.md). Physical $085A2 and $1C888 were unknown in pass-001. Pass-002 maps them as Manual Data by exception. Their roles remain unknown. Neither fidelity nor editorial acceptance changes the classification.

## Credits route for the next bounded gameplay check

The [title loop](source/game.asm#L6713), CPU $B350 in PRG [0,1,14,15], tests $45 (held Select), $47 (held A), $46 (held B), then positive $42 (Right) before it tests Start. [Controller unpacking](source/game.asm#L10712) derives the axes from the raw d-pad bits. [ShowTitleCredits](source/game.asm#L7262), CPU $B7B5, draws eight packed strings for programming, graphics, additional graphics and music. Their bank-relative offsets are $3C57, $3C61, $3C6B, $3C73, $3C78, $3C87, $3C91 and $3C97. [Exit](source/game.asm#L7346) uses [WaitForConfirmation](source/game.asm#L11090) and jumps back to title setup.

The [fresh-start replay](../analysis/redirect/r1-credits/review.md) confirmed this route and both Start and A exits. No evidence links the credits to either byte.

## Acceptance

The [pass-001 audit](../analysis/round-1/commentary/audit.json) and [verification](../analysis/round-1/commentary/verification.json) apply to the previous baseline. The [current commentary handoff](progress.md) records pass-002 changes.

## Final editorial review · pass-002

The frozen state and baseline match the current state and [pass-002 map](../maps/pass-002.json). Compared the annotated assembly and symbols against the accepted pass-001 copy. Only the two boundary comments changed. The [audio jump](source/game.asm#L8170) skips physical $085A2 in PRG 4/5. The [palette return](source/game.asm#L10951) and ClearRuntimeRam entry bracket physical $1C888 in fixed PRG 14/15. The redirect review established no independent entry or consumer. Both bytes remain unlabeled Manual Data by user exception, with unknown meaning and reachability.

Retained the prior review of the unchanged names, explanations and dependencies. Checked all 521 regions and 974 units for nonblank source references and verified unit coverage of every code byte. No outstanding naming or explanation gaps found. The [documented uncertainties](uncertainties.md) remain open.

The [strict audit](audit.json) passed. It [rebuilt the listing](verification.json) byte-identically and refreshed the [reading copy](reading-after.asm). Pass-002 editorial review is accepted.
