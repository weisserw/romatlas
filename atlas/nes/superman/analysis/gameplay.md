# Gameplay research

[GameFAQs US release record](https://gamefaqs.gamespot.com/nes/587673-superman/data) identifies Superman, Kemco NES-SN, December 1988 and the phone booth transformation. [MobyGames](https://www.mobygames.com/game/18148/superman/) describes the platforming and X-ray vision mechanic. These support the public description only.

## Round 1 observations

The title screenshot in [d1/title.png](d1/title.png) shows Kemco, First Star Software, 1988 DC Comics and Nintendo of America licensing. English NES Superman, likely US, revision uncertain.

[Instruction manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Superman-Game-Manual.pdf) and [StrategyWiki gameplay](https://strategywiki.org/wiki/Superman_%28NES%29/Gameplay) suggest diagonal up to jump, Start for powers, crystals for health and a chapter password system. For a password choose Continue, arrows to navigate, A to enter, B to backspace, A on END to submit. [Cheat list](https://etherealgames.com/nes/s/superman/cheats-secrets-tips-tricks/) gives G.I FBE CQSB IJA VYA LWVK, untested here. No ROM edits or game pack codes used.

[Scenarios](scenarios.json) confirm Select then Start for Continue, A on password grid, right to scroll the office, diagonal jump, Select for city map and Start for the six-power panel. In artificial state the alternate form is blue and the panel lists X-ray, flight, spin, heat and two breaths. The opening office appears in multiple chapters. Chapter setup at $E20A uses zero-based $05B4, then $800A in 16 KiB bank 6 starts action. $EF bit 1 controls interior selection, bit 3 the form, $05B3 the room, $05CF and $EC index exterior records via $DAE8. Patched chapter 4 areas include exterior, rooms with moving enemies and gunfire. No specific boss identity inferred. $EF bit 4 exits the action loop. $E219 tests 4 to choose the ending, whose text names Zod's gang. Loss uses negative $EF and cleared actor status. See d1/speech.png and d1/loss2.png. Completion of the ordinary route not established.

## Round 1 redirect

[Chapter records](redirect/r1-fragments/boss.py) give a final encounter shortcut. Scan PRG pair 0 chapter directory 84A4 and template directory 8742 with 10-byte rows. Chapter index 4 row 872E requires room 3 and bit 3 of 0593. Selector 3B points to 8E49. Packed byte 81 gives ordinary moving kind 1, unlike the special office character with the same low bits. DefeatStyles at 6:B5D4 maps this kind to handler 3, CompleteChapterDefeat at B71C. [Scenarios](scenarios.json) confirm movement and combat after bringing the enemy to player page 1. Disabling that slot artificially produced a burst, retirement and transfer to the ending bank. [Trace](redirect/r1-fragments/handler.json) confirms the defeat handler. This establishes the encounter role without identifying the character or a natural victory. The prior ending route and EnterEnding's direct restart after PlayClosingSequence give no evidence of a separate credits screen.
