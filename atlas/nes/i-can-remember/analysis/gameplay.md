# Gameplay research

Controller routes and edited scenarios are separated below. Cartridge identification follows the initial local observations.

## Pass 1 · Fisher-Price I Can Remember
NES mapper 3, 1990 IJE title and copyright screens. Region and revision unconfirmed. Local menus, instructions in ROM and source resolved routes without external research. [Checklist](scenarios.json) records the actual experiments. NTSC debugger, fixed PRG slots 0..3. Set port 1 buttons array, [] releases all. Four short A presses with pauses after title lead via Game Play, One Player, Play Alone to spelling. D-pad moves, A enters letters, END after a nonempty name accepts. Level 1 has 12 active cards, Level 3 has 20. Move and select with A to reveal toys. Round counter $0433 starts at three, decremented after praise. Completion check $BF6D reads $0430 after turn. Artificial completion branches reached total then Hall of Fame. No separate boss system apparent. Two players, computer opponent, instructions, play again and legitimate perfect-score completion untested. No outside shortcut needed.

## Cartridge identification and public description

The CRC32 of the combined PRG and CHR after the 16-byte header is 267DE4CC. It matches the US NES-F5-USA CNROM entry for [Fisher-Price: I Can Remember](https://nescartdb.com/profile/view/1032/fisher-price-i-can-remember). [The Legend of NES](https://www.thelegendofnes.com/licensed-games/f-licensed-games) lists a US release in March 1990 and two cartridge label variants. This identifies the software without assigning a physical label variant. The local instructions describe matching hidden toys to uncover a background toy. The public description uses the release year and that rule. These catalog facts supply no structural classification.

## Redirect r1-bank

[Route](redirect/r1-bank/route.py) selects computer by Down at the solo menu, enters A and edits END cursor. One Down selects level 2 (16 cards). Editing the active offset to four before Right brings in the computer. Select during its walk reaches replay and A restarts with the same players and level. [Checklist](scenarios.json) records the branch. Only the computer choice through first letter was unpatched.
