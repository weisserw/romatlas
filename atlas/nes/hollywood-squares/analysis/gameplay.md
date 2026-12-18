# Gameplay research

**Game:** Hollywood Squares (NES, USA). Identified from the on-screen title and copyright screen ("HOLLYWOOD SQUARES", 1986/1988 Century Towers Productions, 1988 GameTek/IJE, program and audio-visual by Rare Ltd./Rare Coin-It Inc.).
**Published title:** Hollywood Squares. **US release year:** 1989 (September 1989). The on-screen copyright year, 1988, is not the NES release year.

## Sources
- https://en.wikipedia.org/wiki/Hollywood_Squares_(video_game) (page read): title, Rare developer, GameTek publisher, NES North America September 1989.
- https://giantbomb.com/hollywood-squares/3030-18402/releases/ : September 12, 1989 (US NES), seen only in a search summary; direct fetch returned HTTP 403, so the exact day is unconfirmed.
- https://archive.org/download/NESManuals/Hollywood%20Squares%20%28USA%29_text.pdf : US instruction booklet NES-HL-USA (OCR text read). Source for the rules below.

## Rules from the manual, with local ROM status
- Controls: pad moves cursors, A confirms, A/B advance the quip and Secret Square question, Start starts, Select unused. Player 2 uses controller 2 (confirmed: $EFF4-$F000 selects the pad from $40/$3F).
- Three games per match: $500, $500, $1000; tie-breaker $200 (confirmed: table $CF68). Full board without a line: $100/$100/$200 per square (confirmed: $D087).
- A wrong answer or timeout gives the opponent the square unless that would win ("You can't win by default!"; confirmed).
- Game 2 has a Secret Square holiday prize (8 prizes, table $CDE9). Its value is not added to the score.
- Tie after game 3 leads to one tie-breaker question. Both outcomes resolve a winner ($CDF9 handles the wrong-answer case).
- Winner picks one of five keys and one of five cars. The manual gives car values of $13,750-$45,750; the ROM table $F554 holds 45760, 28750, 23560, 18450, 13750.
- The manual says used questions are cleared after play or on RESET. Locally, the bitmap at $0300 marks questions used; $C6B1-$C6CC clears it once 430 ($01AE) have been asked.
- Each question has a quip, a wrong answer and a right answer (confirmed by the four-field record format; 480 questions).
- No passwords or cheat codes were found in the sources consulted. The game has no levels or bosses; its milestones are the three games, tie-breaker, car round and high scores.
