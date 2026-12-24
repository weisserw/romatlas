# Gameplay research

The US NES-9M-USA cartridge entry in [NesCartDB](https://nescartdb.com/profile/view/524/the-miracle-piano-teaching-system) dates the game to 1990. Both local chips match its PRG and CHR checksums (3349BA0E and DD3C40E8). The [NES manual](https://pianoeducation.org/Miracle-NES-Manual.pdf#page=21) describes how matching the note under a duck with a piano key scores a hit. The debugger ran the activity without an attached piano.

## D1 • The Miracle Piano Teaching System

Title, credits and 1990 Software Toolworks splash on local NES image, English, NTSC debugger. Market initially unconfirmed, later identified by the chip checksums above. [NES manual](https://pianoeducation.org/Miracle-NES-Manual.pdf#page=16) suggests Select opens lesson options, including Practice Room. [Nintaco keyboard FAQ](https://nintaco.com/faq.html) suggests port 2 pad for Start/A, B, Select, Up/Down with keyboard on 1. Confirmed port 2 in this image, $C402 shifts $4017 into $1C. Standard pads only, no real piano response tested.

See [routes](scenarios.json). Section menu A adult, B child, Up increments, Down wraps zero to 35 in $A2B9 bank 13. Section 36 lesson 13 Graduation proceeds to credits, also accessible directly with A+B during title ($8FA7). Practice Room offers piece selection, orchestra, rhythm/notes, Robo-Man and Shooting Gallery. No boss progression indicated.
