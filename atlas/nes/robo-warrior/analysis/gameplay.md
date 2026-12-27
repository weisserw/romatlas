# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 | RoboWarrior

[Title capture](pass-001/field.png) shows Jaleco 1988 and Nintendo of America licensing. The [manual](https://www.digitpress.com/library/manuals/nes/RoboWarrior.pdf) describes ZED's entry from a spaceship, Altile and Xur. The [walkthrough](https://strategywiki.org/wiki/RoboWarrior/Walkthrough) suggests eight periods, first boss at the end of period 3 and multiple bosses late. These are route hypotheses for the English NES game, exact revision unconfirmed. Local evidence confirms arrival, movement, Select inventory, Period 7-1 and a final boss encounter before the ending selector. Physical button recipes are in scenarios.json. Short Up+B and Right+A trials yielded active movement with a zero bomb count, insufficient to claim every weapon function. The title offers Start and Continue. Shop, treasure room, key collection and regular stage clearance remain untested.

For shortcuts, restore the clean frame 570 scene in scenarios.json. During the arrival cutscene, write the zero-based stage to $4A and set $94 to 1 to end the loop at bank 6 $A5BF. Fixed $C20A checks for $1B ending, $C5AC recognizes $06/$0C/$10/$13/$15/$19/$1A bosses, $C457 increments the stage after clearing. Boss and later play can begin with very few supplies because the inventory has just been initialized. The ending uses a separate scene phase at $94, then bank 3 staff pages at $0527. These are emulator edits only.

## Round 1 redirect | two side scenes

[Additional route scripts and observations](redirect/r01-contracts/review.md) use RAM shortcuts from the clean go snapshot. Stage $01 is a shop stage. Setting $01C0 to $27 at a stationary field frame led to the clearance tune. Clearing $FA bypassed the wait. The five-medal purchase at player X=$D0, Y=$90 lowered the injected $20 balance to $1B. The top-edge test instead enters a side room when Y=$1C. Matching stage $01 column $37 yields panel 5, room 1. After the arrival shortcut the death timer can already be running. Giving energy alone did not release it. Clearing $7E as well enabled movement up from the bottom and down through the exit, setting $01EA bit 1. See [scenarios](scenarios.json). These edited routes leave natural key collection, clearance and treasure acquisition open.

## US edition and public description

The local PRG CRC32 810B7AB9 matches the [US cartridge listing](https://gamehacking.org/game/30684). Jaleco uses RoboWarrior in its [US catalog advertisement](https://www.digitpress.com/library/manuals/nes/Hoops.pdf#page=24). [NES releases](https://www.mobygames.com/game/15084/robowarrior/releases/nes/) and the [US listing](https://dev2.vgcollect.com/item/5666) support the 1988 US release. The [game overview](https://www.mobygames.com/game/15084/robowarrior/) describes ZED's overhead movement, bombs and concealed supplies. These sources support the README wording only.
