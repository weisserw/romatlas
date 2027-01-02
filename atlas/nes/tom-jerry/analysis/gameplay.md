# Tom & Jerry (and Tuffy) · NES

NTSC debugger, mapper 4 iNES, English title and story, Hi Tech title family.
Exact territory and revision unverified. Sources supply hypotheses only.

- [NES manual transcription](https://world-of-nintendo.com/manuals/nes/tom_and_jerry.shtml) describes variable-height A jumps, B for the chosen weapon, Select to cycle items, climbing, hidden mouse holes leading to bonus areas, cheese, and rescuing Tuffy from Tom. Start, pause, motion and jumps tested. The cheese room was loaded by RAM, with no natural mouse-hole route claimed. Item cycling and climbing not independently confirmed.
- [CaH4e3 cheat list](https://cah4e3.shedevr.org.ru/cheatsbase_t.php) gives a title-screen infinite lives sequence Right Right Up Left Up Right Down B A Select. Bank 2 $A5C6 compares edges at $2B to matching masks at $A5F9, setting $015A on success. Effect not tested. The ordinary title route and RAM shortcuts made the cheat unnecessary.

See [scenarios](scenarios.json) for exact timing. Use emulator.input with a
buttons array. The generic single-button protocol example leaves the NES port
neutral. From reset, 240 neutral then eight cycles of 4 Start and 44 released
reach the first get-ready screen (replay snapshot pass1/ready.snap). For late
visits write $04A7 there, then tap Start. The directory at bank 2 $BD5B uses
six slots per world, indexed by (world-1)*8 + substage on the RAM side. Slots
0..3 include an exit/interlude scene in slot 3, and 4..5 can be bonus, blank
or aliases. Avoid RAM selector $0D, whose record is zero. Loading a stage
directly preserves some initial player state. These tests establish scene and
mechanic samples, not successful ordinary completion or fidelity.

## US edition and catalog title

[GameFAQs release data](https://gamefaqs.gamespot.com/nes/587712-tom-and-jerry-the-ultimate-game-of-cat-and-mouse/data) lists the US NES release as Tom & Jerry: The Ultimate Game of Cat and Mouse! in December 1991 (NES-5Y-USA). [VGCollect](https://www.vgcollect.com/item/5614) corroborates the box title and date. The [manual](https://www.digitpress.com/library/manuals/nes/Tom%20%26%20Jerry.pdf#page=6) describes unlimited marbles and alternative defensive items such as bubble gum and a hammer. The catalog year describes the US edition and does not identify the precise revision of this dump.
