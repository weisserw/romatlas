# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — Stadium Events

[Title](r1/title.ppm) identifies Bandai Family Fun Fitness, 1987, English,
Nintendo of America license. NTSC debugger, likely US version. Revision not
independently identified. [Manual pp. 5–6](https://www.digitpress.com/library/manuals/nes/Stadium%20Events.pdf#page=5)
suggests six tournament opponents, single player as default, player/name
registration outside Tournament and a mat with different starting positions.
These informed [experiments](scenarios.json), not structural decisions.

Confirmed Start enters Tournament against Turtle. Select cycles through
Dash, Long Jump, Hurdles, Triple Jump, Olympics. Three Start edges after
choosing Olympics accept default registration. Select during an event
yields a foul, then Select on the results advances. Olympics final scores and
tournament prizes are distinct. A prize appeared after the assisted sixth
opponent hurdles win and the game returned to title. No separate credits
observed. $0392 low bits identify the opponent, $8C identifies the event
in race, hurdles, long, triple order. $2E bit 7 enables computer input.
Mat buttons are unavailable in the standard debugger. No password needed.

## Release identification

[GameFAQs US listing](https://gamefaqs.gamespot.com/nes/587781-family-fun-fitness-stadium-events/data)
dates Bandai's NES-SD-USA to 1987. [Bandai's manual](https://www.digitpress.com/library/manuals/nes/Stadium%20Events.pdf)
distinguishes the Stadium Events game from the Family Fun Fitness mat brand.
The public title and description use the Bandai release, distinct from the
later Nintendo reissue.
