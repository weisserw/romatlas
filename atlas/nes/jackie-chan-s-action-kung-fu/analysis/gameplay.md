# Gameplay research

Research notes distinguish guide information from local observations.

## Round 1

[r1/title.png](r1/title.png) confirms Jackie Chan’s Action Kung Fu, Hudson Soft 1990 and Nintendo of America licensing. Coordinator matched PRG CRC32 6C42B2C6 to [NESCartDB](https://nescartdb.com/profile/view/1029/jackie-chans-action-kung-fu) and [US release data](https://gamefaqs.gamespot.com/nes/563426-jackie-chans-action-kung-fu/data). No finer revision assumed. [Ethereal Games](https://etherealgames.com/nes/j/jackie-chans-action-kung-fu/cheats-secrets-tips-tricks/) suggests three resets and controller two Up Up Down Down Up Down B A. Local D049 compares the eight matching bytes at D071. Reset count and actual menu activation untested. This pointed to the title history and adjacent selector code. Avoid mixing in the RUN/Button II recipe from GameFAQs for this controller.

[Scenarios](scenarios.json) record frame budgets and exact inputs. Start enters the waterfall story and progression to the mountain. Right with A/B pulses produced airborne and attack poses. Some scenes run automatically. D042 stores area in $C5, D0EB initializes it using F220 sound selection and D227 sets actor bank $30. $0707 controls the next mode after fade. Clean start.sav from frame 93 supports substituting $C5 before initialization. RAM-assisted scenes include ice, lava, forest, castle, cloud combat, reunion and special training. No assertion of reaching the ending through ordinary play. Further credit timing and bonus scoring untested.

## Release and late progression

[Nintendo Life](https://www.nintendolife.com/games/nes/jackie_chans_action_kung_fu) also lists the North American NES release in December 1990 and describes spin kicks and the Tornado attack. [VGCollect](https://www.vgcollect.com/item/4798) describes kicking frogs to obtain power-ups. These gameplay details inform the public description, without serving as structural evidence. The [late route](redirect/r1-contracts/review.md) subsequently reached the end inscription and area $22 with assistance. Staff credits remain unconfirmed.
