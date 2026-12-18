# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Nintendo Golf, NES

Title menu, 1984 Nintendo copyright, wind, club display, OUT 1 at 390 yards par 4 and 18 records identify Golf. Exact localization/revision unconfirmed. The [NES manual transcript](https://www.world-of-nintendo.com/manuals/nes/golf.shtml) and [NES-GF-USA booklet](https://www.manualslib.com/manual/4577227/Nintendo-Nes-Gf-Usa.html) suggest the 18-hole course and three A presses for backswing, downswing and impact. See [scenarios](scenarios.json) for tested timings. No external content was used for classification.

Locally Select advances mode ($0D) through single stroke, two-player stroke and match, Start launches. Controller strobe routine $C578 and $C59D sample A and direction on the current player's port. Up/down select clubs off the green, left/right change aim. A edges switch handlers from aim through the meter to flight. $17 is the club, 14 is PT. Green mode uses a short swing. Holes $2B=0..17, strokes $2C/$2D, player $7A, player phases $7B/$7C (2 green, 3 finished). $C481 settles scores, advances by $C4E8 and goes to $C0E5 or end sequence $C501. No bosses or separate credits path identified. $C575 returns to title. Artificial branches exercise later holes and results without a full natural round.

### Public title and US release

[GameFAQs release records](https://gamefaqs.gamespot.com/nes/578275-golf/data) list Nintendo's US NES release of Golf in 1985, consistent with [Nintendo of America's release list and player's guide as documented by Frame Advance](https://frameadvance.net/claims/golf-history/). The three-press timing description applies to irons and woods. The release year describes the game in the US market and does not identify this cartridge revision.

### Redirect 001

[Controlled trials](redirect/r1-nrom-01/results.md) confirm a synthetic final match win and return to the title, player-indexed bunker exit and carry-dependent second best check. See [scenarios](scenarios.json) for exact patches. No new external claims or natural completion.
