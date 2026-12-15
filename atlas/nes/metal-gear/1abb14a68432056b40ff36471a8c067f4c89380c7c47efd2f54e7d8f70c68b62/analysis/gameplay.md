# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Metal Gear, English NES

The Ultra Games title and fixed-page ASCII name identify the release family. NTSC debugger, UxROM, no revision inferred. [Console Database](https://www.consoledatabase.com/cheats/nes/metalgear/) and the [password list](https://metalgear.fandom.com/wiki/List_of_Metal_Gear_passwords) suggest a final-stage ELLEN code. The first reference also suggests a Y1111 code. They are scenario hypotheses. Exact input and result records are in [scenarios.json](scenarios.json).

On this image Start interrupts the demo, Start again begins a drop sequence through mode 7 and room initialization through mode 4. D-pad moves, Select opens the mode menu. Down twice and A selects the radio. Equipment and radio tested separately. Select at title then Start reaches password entry, where A commits the current grid index. Page 3 $BB45 stores that index at $A8,X. $A6 counts entries to $19. RAM injection of ELLEN DIANE JENNI FERBI GBOSS passed the validator but began in room $74, short of the boss. The Y code as entered did not validate. No password entry by 25 natural key presses claimed.

The room byte is $30, position $35/$36. Mode $08 substate zero starts a fresh area transition using $C458 and $C460. $F4AC scans page 6 $8CBC for ten encounter rooms. $6F and $71 mark cleared encounters. $43 showed a tank, $76 the computer room and $77 the final opponent. Mode 5 with $2C=$0C selects page 5 $BE6A via $D903. Ending radio, text, frequency change and return to title were tested with $60 substate and timer shortcuts. The intervening story and a separate credits roll are unconfirmed. The patched visits do not establish ordinary progression.

## Release metadata

[NesCartDB](https://nescartdb.com/profile/view/79/metal-gear) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587449-metal-gear/data) list Metal Gear for the US NES in 1988 under Ultra. The [US manual record](https://frameadvance.net/sources/metal-gear-nes-manual-us/) and the tested radio route support the public description.

## Round 1 redirect

[Room $EF experiment](redirect/r01-fixed-tails/transition.txt) using [the prior password snapshot](pass1/endplay.snap) and [RAM recipe](redirect/r01-fixed-tails/transition.py) verified that setting Y to zero during active play in room $EF triggers ending script $0C without writing the script. Up+B alone had left Y unchanged. This is an artificial shortcut, with no claim of an ordinary route to that edge.
