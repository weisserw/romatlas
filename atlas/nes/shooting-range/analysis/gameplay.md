# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1

Title frame and 1989 US licensing screen identify Bandai Shooting Range, likely USA NES. Exact revision unknown. [Manual](https://www.digitpress.com/library/manuals/nes/Shooting%20Range.pdf#page=6) and [controller instructions](https://www.gamingalexandria.com/highquality/NES/Shooting%20Range/Shooting%20Range%20Manual%20-%20Original.pdf#page=8) suggested Start, direction and A, timed pinwheel shooting with a Zapper, and continue. Controller menus and timers confirmed locally. Normal offers three difficulty levels. Western, Ghost House, bonus bottles and Space precede results. Party has a separate target wheel game. See [routes](scenarios.json) and [frames](../traces/pass-001). No gun hits, continue or earned award demonstrated.

$42 chooses scene init and $43 chooses frame handler. $43=$34 routes via $89D7 to $8227. $82AC uses $45 to select the next scene from $82C2 and sets the restart flag $44. $8331 initializes its handler. $81E1 branches on normal vs party and $03CB/C digits when leaving high scores. Awards were inspected by choosing the next scene directly, bypassing these checks. $A429 polls bit 4 of port 2. Standard controller support limits natural play.

## Public title and release check

Bandai’s [US instruction booklet](https://www.digitpress.com/library/manuals/nes/Shooting%20Range.pdf) uses Shooting Range and identifies NES-ZS-USA. The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=11) and [US license catalog](https://www.thelegendofnes.com/licensed-games/s-licensed-games) agree on 1989 but differ on the month. Use the year alone. Horizontal scrolling with the control pad and Zapper shots at pinwheels are documented in the booklet. The shooting description comes from the manual.
