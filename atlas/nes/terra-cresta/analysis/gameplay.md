# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Terra Cresta, NES USA

Title and menu confirmed locally. Headerless CRC32 2A46B57F matches https://gamehacking.org/game/31143 (USA). That list suggests $20/$21 lives, $E3 split charges and $6F weapon selection. Local $E6A7, $CFDB and $D002 support these roles. Its invincibility pair $78/$0278 looks like state and ship identifier, so not used as guaranteed protection.

https://strategywiki.org/wiki/Terra_Cresta describes periodic bosses, combining five parts into a phoenix and NES formation editing. General guide, some details may be arcade specific. [Scenarios](scenarios.json) confirm one-player Start, Select twice then Start for DESIGN, and a further Start for position editing. Controller reader $D73C supplies held and edge bytes. D-pad moves, B edge fires with cooldown, A edge requests formation with parts and charges, Start pauses. Tested movement and combined fire/formation inputs, including assisted $6F=3 and $E3=3. Two-player menu present. Phoenix, complete customization and two-player alternation not tested.

No stage password required. World progress $01:$00 advances every other frame and $D7FB wraps high $80 to $40, confirmed across the boundary. Sixteen script selectors at page 5 $8000. Re-enter checkpoint via $78=6, $75=0 and aligned progress. $DC16 tests next event via $03:$02 against progress (record high + 1). Boss types $59/$5A set $79=3/4. Both confirmed artificially, without proving normal traversal or correct graphics after skipping uploads. GAME OVER and restart confirmed. No separate credits route identified.

Release metadata for the README agrees across [Arcade History](https://www.arcade-history.com/game/55663/terra-cresta-model-nes-tq-usa) and the [NES software list](https://arcade.vastheman.com/minimaws/softwarelist/nes/terracrs). The US cartridge came out in 1990.

## Redirect r1-review

[Additional assisted scenarios](redirect/r1-review/handoff.md) confirm the full-set phoenix and two-player turn swap. The second encounter post-defeat state rejoins scrolling. No natural victory or separate credits claim.
