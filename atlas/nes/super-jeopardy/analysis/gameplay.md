# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Super Jeopardy! • US NES, GameTek, 1991

The 1990 copyright predates the September 1991 US release listed by [GameFAQs](https://gamefaqs.gamespot.com/nes/587664-super-jeopardy/data). Local PRG CRC32 D3428E2E matches the [NES-7J-0 PRG](https://nescartdb-mirror.netlify.app/profiles/579/super-jeopardy).

The copyright screen [at frame 300](d1/at300.png) and tournament menu agree with the US [NES-7J-USA instruction booklet](https://www.gamingalexandria.com/highquality/NES/Super%20Jeopardy/Super%20Jeopardy%20-%20Manual.pdf) pp. 4–8. The guide suggests directional selection, A/B confirmation and winner codes to progress past the quarter-final. This was used as an input hypothesis only. Three tournament tiers differ from the three quiz stages within each game. The debugger supplies two ordinary controllers, so four independent human controllers were outside this run.

[Scenarios](scenarios.json) record Start to open setup, A to accept, Right to choose no computer opponent, directional name keyboard and END, face choice, category and value selection, buzzing with A and typing. The first grid values are 200–1000. The second has 500–2500. The Final wager accepts Up in the hundreds field. Later grids and awards were tested under edits. No legitimate tournament password or uninterrupted championship run has been verified. The quarter-final result text offers a code. No claim that the edited result produces a valid password. No boss mechanics indicated. For later tests prefer d1/pick.snapshot and the $D025/$D28A transition over a long manual game.

## Round 1 redirect

[Screen $23](redirect/r1-returns/screen.png) is a memorial. The [artificial route](redirect/r1-returns/review.md#sequence-screen-follow-up) uses name entry and the sequence index. Forcing the timer comparison led back through cold start. The ordinary input sequence remains unconfirmed.
