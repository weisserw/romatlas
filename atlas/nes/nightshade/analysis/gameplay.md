# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 — Nightshade Part 1, The Claws of Sutekh

The 1991 Ultra/Beam English copyright screen (startup.png) supports NES North American release identification. Revision unconfirmed. Search excerpts only, direct guide reads failed. [StrategyWiki](https://strategywiki.org/wiki/Nightshade_%28NES%29/Walkthrough) suggests moving left behind the small wall before the bomb and avoiding the patrolling enemy. [The Lost Gamer](https://gamefaqs.gamespot.com/nes/587486-nightshade/faqs/30468) suggests moving to the candle after the blast. These are routing hypotheses. No password used.

Local tests in [scenarios](scenarios.json) show repeated Start progresses through logos and intro to room $28. D-pad shuffles the chair. A opened Examine, menu input led to an object response, Select opened action icons, Start paused and simultaneous all-button input progressed to restart. B then A showed Operate. The bomb and candle solution was not established. Fresh room loads reached the cemetery, cage, industrial rooms and Sutekh chamber. Combat uses separate actor state and health bars. Right+A and Left+B moved fighters. No claim about exact attack assignments. Victory shortcut reached Sutekh behind bars (epilogue.png). No natural completion, standalone credits roll, bonus route or death-trap progression established. ROM contains credit text at file $366DF. Initializing $0E alone supplies a combat selector but does not set up its background. Prefer death → arena → duel in the checklist (death is a snapshot name for room 52).

### Publication details

[US release record](https://gamefaqs.gamespot.com/nes/587486-nightshade/data) and [Nintendo Life](https://www.nintendolife.com/games/nes/nightshade) list Nightshade for NES in 1992. The copyright date precedes release. The [deathtrap continue mechanic](https://gamefaqs.gamespot.com/nes/587486-nightshade/reviews/163703) suggests losing a fight to test the timed escape puzzle. This description is external and does not establish local execution.

## Redirect 1

Assisted [scenario checklist](scenarios.json), same budgets and trace conventions as [D1](d1-report.md). From epilogue, release and tap A through the remaining cards to reach the [readable report](redirect/r1-returns/long.png). The $97A0 trial from play remained at the sprite handshake. Instead enter $FAD8 with SP=$FF from the initialized credits snapshot, reaching the [alternate report](redirect/r1-returns/shortafter.png). After the fade, press A during polling. Room 106 then combat presentation selectors $7F and $7E showed [programming credits](redirect/r1-returns/cast.png) and [the alternate actor](redirect/r1-returns/alternate.png). This confirms credits after both routes, without claiming a full roll or ordinary play.

Room $34 NPC script, PRG16 from death.json RAM $5B and $A2–A3, $AAFA → $AB09. [Decode first four condition groups](redirect/r1-returns/path.py) with predicate and action lengths. Fight actions at file $20B30 and $20B43 give $09 $34 $65. The loss branch adds TransitionCount to $65. With counter zero, applied the standard room transition from play to 101 and confirmed [conveyor press](redirect/r1-returns/trap.png) and [dialogue advance](redirect/r1-returns/press.png). This bypasses losing the fight and does not establish escape or a natural route.
