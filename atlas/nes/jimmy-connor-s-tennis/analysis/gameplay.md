# Gameplay research

Initial workspace note — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## NTSC Jimmy Connors Tennis • pass-001

Physical $10–80 identifies NMS title and NTSC March 19 1993 build (NMS also credited on screen). Local screens, disassembly and RAM experiments sufficed for all progression obstacles. No external guide used. See scenarios.json and r1/route. Start advances through music, players, Play/Practice/Resume, sets, skill and name entry. Default name CONNORS. The tour opens in Melbourne, then counts through 16 events ($FDD5). Movement and A/B during first serve produced a CPU point. Practice offers ball count, location and drills including Overheads. Down twice then Start after the drill menu loaded led to practice with 99 remaining. No boss mechanic indicated. Password screen and two-player options are alternative paths.

$E26F and $E242 use games at $243+ and set threshold $24D. $219=15 selects final results after the current match via $C335, without loading the last court. At the prize summary $E4D9 compares little-endian season totals at $25B and $25D. Patching the first above the second before Start produced the tour win screen despite the match loss. No inference of natural final victory.

## Release and feature check for README

[GameFAQs US NES release and description](https://gamefaqs.gamespot.com/nes/587368-jimmy-connors-tennis/data) and [The Legend of NES licensed catalog](https://www.thelegendofnes.com/licensed-games/j-licensed-games) identify Jimmy Connors Tennis as a 1993 US release. GameFAQs describes singles on grass, hard and clay courts. These are published feature claims, separate from the tested scenarios. The embedded build date alone does not establish retail release.

### Follow-up • two-player tour

Down on player count then Start selected two-player Play ($37=C2). Start on port 1 did not confirm Player 2's name, Start on port 2 did. Using the Player 2 name snapshot, set $219=15 just before confirming. Unlike the prior score-only shortcut this lets $ECFD load event metadata and $EDB2 set court parameters at $216–218 before $D1D6 uses $216 for the court palette. The map displayed UK-WIMBLEDON and ALL ENGLAND CHAMPIONSHIP with $216–219 = 00 41 64 0F. See [venue capture](r1/more/wimbledon.png).
