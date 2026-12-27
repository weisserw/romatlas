# Gameplay research

See [scenarios](scenarios.json) for tested routes and the distinction between natural and RAM-assisted play.

## Round 1 — Power Blade II

Taito 1992, English title and Nintendo of America licensing, likely US NES, exact revision unconfirmed. [Manual](https://www.digitpress.com/library/manuals/nes/Power%20Blade%202.pdf#page=5) suggests lives, power meter and Continue/Password after defeat. [Walkthrough description](https://www.youtube.com/watch?v=1Ijcl8NxVu8) suggests controller 2 Left+A+B when starting and a final-stage icon password. Neither shortcut verified. RAM stage selection made password entry unnecessary. Local title cursor uses Select then Start for password grid. Start skips story and confirms first stage. D-pad moves, A jump and B attack tested in combination. Stage 1 starts near right edge so move left. Stages 1–4 selection, $5B completion mask, stage 5 and stage 6 gates inferred at $8746 and $8969. Later stages tested artificially. $53=5 and $9C index a series of rooms. Bank 10 $88F0 tests final index and dispatches the villain scene, then the ending path via $A03A in bank 1. See scenarios.json for exact inputs.

### US edition and README

The [Taito manual](https://www.digitpress.com/library/manuals/nes/Power%20Blade%202.pdf#page=2) spells the English name Power Blade 2. The title screen uses a Roman numeral. [GameFAQs release details](https://gamefaqs.gamespot.com/nes/587521-power-blade-2/data) and [NesCartDB](https://nescartdb.com/profile/view/653/power-blade-2) agree on the US NES release in 1992. The [manual controls](https://www.digitpress.com/library/manuals/nes/Power%20Blade%202.pdf#page=4) describe how a fuller power meter extends the range of Nova's boomerang. This feature is sourced for the action platformer's description, independent of the sampled attacks.
