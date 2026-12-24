# Gameplay research

At initialization, no research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Monopoly

US English dollar board, title and license in traces/3.png and 30.png identify
Parker Brothers 1991. Revision unconfirmed. The [NES manual](https://www.gamesdatabase.org/Media/SYSTEM/Nintendo_NES/Manual/formated/Monopoly_-_1991_-_Parker_Brothers.pdf#page=8)
suggests Start, directional selection and A, computer opponents, B for a timed
game, and preset scenarios in the editor. Used to design the route in
[scenarios.json](scenarios.json). Locally verified Start interrupts the demo,
two players by default, A confirms, and the H/C picker needs a separate OK.
At the name grid Up from A and Right twice reaches OK. Left from the portrait
page selector selects a computer. A on the short-game question selects unlimited,
then B opens the editor. Up wraps Finished to Load Prepared Game. Two A presses
load The Big Boys Game, then Down and A leave via Finished. The setup leads to
property-rich play and a building purchase with a timed opportunity for others
to object. B joins that process, then backs out of deed selection. The demo
independently shows dice, successive board views and Community Chest. A natural
full match and all presets were not tested. This board game has no stage boss
route apparent. The timed game result is the terminal milestone to target.

From the roll prompt (traces/timed.snap), $C06C decrements a five-byte
timer with $C08E reloads. $A664 in selection 2 tests $6B for $FF. Setting
$6B–6F to 00 00 00 00 02 induced the result at traces/113.png and A went
back to title. This proves the artificial route only. Restoring the unedited
prompt and pressing A led to owned Baltic Avenue and the opponent's Oriental
Avenue purchase prompt. See [scenarios](scenarios.json) for frame budgets.

The [US release listing](https://gamefaqs.gamespot.com/nes/587467-monopoly/data) confirms 1991 for Parker Brothers' NES release. The [instruction booklet](https://www.digitpress.com/library/manuals/nes/Monopoly.pdf) describes an optional deal of two random deeds per player in a short game. This README detail comes from the manual, separate from the tested preset.
