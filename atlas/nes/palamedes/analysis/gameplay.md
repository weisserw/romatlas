# Gameplay research

[MobyGames US NES release record](https://www.mobygames.com/game/28739/palamedes/releases/nes/) lists Palamedes in November 1990. The [manual](https://www.digitpress.com/library/manuals/nes/Palamedes.pdf#page=7) describes using dice combinations to eliminate descending rows. During play Down claims a combination.

## Round 1
Palamedes, Nintendo of America license screen, copyright 1990 HOT-B. Region likely USA, revision unconfirmed. The [NES manual](https://www.digitpress.com/library/manuals/nes/Palamedes.pdf) suggests solo, versus with handicap and tournament against CPU opponents. Confirmed the menus and separate boards in [scenarios](scenarios.json). Down selects, Start accepts and toggles pause, horizontal input moves, A launches, B changes the die. Menu level is distinct from stage. Stage index 19 triggers the solo finale. Four tournament wins trigger a separate ending. These thresholds and RAM shortcuts derive from local code and edited runs, no password required.

### Round 1 static shortcut leads
[OpenGame](../commentary/source/game.asm#L7952) tests the second held pad outside demo play. Hold pad two A+B when entering setup to route to the audio selector, or A+Right to preview scenes. The sound test has priority. The initial scenarios left pad two idle. [Redirect](redirect/r1/handoff.md) confirmed both shortcuts with ordinary controller inputs, playing and stopping BGM 2 and entering the second scene.
