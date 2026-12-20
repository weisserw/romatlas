# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — NES Jeopardy!

The title crawl, 1987 credits and matching US menu text support original NES Jeopardy! The coordinator reports PRG CRC32 B5D10D5C matching [NES-JP-USA](https://nescartdb.com/profile/view/1370/jeopardy). Exact revision not independently determined. The [US instruction booklet, setup page](https://www.digitpress.com/library/manuals/nes/Jeopardy.pdf#page=4) suggests Start, A/B to confirm number of players, skill and computer choices, wraparound name entry and character choice. Tested Start, A, directions and name A then Left, Up, A for END. Right and A on the portrait changed the image, Left and A advanced. B and multiplayer remain untested.

The [exact route](scenarios.json) confirms single-player category then value selection with A. Right on the clue buzzes in, and A enters letters. Evidence after frame 1799 is RAM-assisted. A wrong or timed-out response reveals the answer, exhausting the last available square advances the round. The Daily Double opens wagering before the question. Final Jeopardy uses Start after a delay, then wager and response phases, another delayed Start after the correct answer and individual results before winner display. No bosses or campaign map. No external password needed. The title carries credits. No separate credit roll established.

## Release identification for the public description

The 128 KiB program after the 16-byte header has CRC32 B5D10D5C. [NesCartDB](https://nescartdb.com/profile/view/1370/jeopardy) lists this chip as NES-JP-0 in NES-JP-USA, released in September 1988. [MobyGames](https://www.mobygames.com/game/27969/jeopardy/) also lists Jeopardy! as a 1988 NES trivia game. The [recorded route](scenarios.json) confirms the Final Jeopardy wager phase.
