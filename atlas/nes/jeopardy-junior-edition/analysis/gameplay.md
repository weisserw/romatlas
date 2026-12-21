# Gameplay research

- Title: Jeopardy! Junior Edition (NES). Genre: quiz / game show. Developer Rare, publisher GameTek.
- US NES release: October 1989 (https://www.giantbomb.com/games/3030-6988/). VGChartz gives October 1, 1989 (https://www.vgchartz.com/game/13469/jeopardy-junior-edition/summary); the exact day is probably a placeholder. Dates come from search-result summaries; the release page itself refused a direct fetch.
- The ROM's own credits screen carries 1988 copyrights; the manual says 1989. The difference is expected for a revised edition.
- Manual: https://archive.org/download/NESManuals/Jeopardy%21%20Junior%20Edition%20%28USA%29_text.pdf (scan with poor OCR).

## Controls and rules (manual; "confirmed" = seen locally)
- START begins the game (confirmed). SELECT is unused. A or B locks in a choice (A confirmed).
- D-pad moves the cursor with wrap-around (confirmed).
- Buzzing in: player 1 any D-pad direction (confirmed); player 2 the D-pad of controller 2; player 3 A or B on controller 1. The code at $9758-$9785 agrees.
- 1-3 players, empty places can be filled by the computer. Skill 1/2/3 gives 50/45/40 seconds (50 confirmed; $9526-$9534 holds 50/45/40).
- Jeopardy $100-$500, Double Jeopardy $200-$1000, Daily Double wager, Final Jeopardy wager by players with winnings (all confirmed; later rounds after RAM patches).
- Small misspellings may be accepted. In the ROM this is done with lower-case letters in the stored response, which match any letter (CheckResponse $C37D, confirmed).
- The manual says nearly 2,000 questions: the ROM holds 32 sets x 61 clues = 1,952, in 32 x 13 = 416 categories.
- Reset keeps a list of used question sets in RAM ($060E, signature $0609).

## Release date check (round 1 redirect)
- The year 1989 is corroborated by sources that were read directly: VGChartz lists the US NES release as "10/01/89" (https://www.vgchartz.com/game/13469/jeopardy-junior-edition/summary), VGTimes says "1989" (https://vgtimes.com/games/jeopardy-junior-edition/release-dates/), and the text layer of the scanned manual (link above) reads "Copyright ... 1989 Jeopardy Productions, Inc."
- October rests on VGChartz alone as a page that was read; the day is probably a placeholder. Giant Bomb (October 1989) and VGCollect were seen only as search summaries; Giant Bomb and Nintendo Life refused a direct fetch. Search summaries also give "1984" for Nintendo Life, which the 1988 notices in the ROM rule out.
- The Wikipedia list of NES games could not be read as far as the letter J.

## Seen in redirect
- Player 2 on controller 2 and player 3 on A/B both confirmed, with name entry and typing.
- A Daily Double left to time out costs the minimum of $5.
- In a game with three people who do not answer, the board ends naturally in Double Jeopardy.
