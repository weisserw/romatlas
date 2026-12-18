# Commentary uncertainties

Names and comments describe what the code does. Where the purpose is a guess, it is listed here.

## Meaning not settled
- 4:9A27: Baragon state $4x is a complete two-picture flinch, but no located code sets it. The search covered immediate stores to objState only.
- 4:9A51: the second branch repeats the first condition and is never taken. What was intended is not known; the other states suggest CPY #$04.
- 4:844A: the mask of TickAiButtons also clears the mark that should hold back a repeated A press, so only B is held back. Read from the code; probably a slip, the intent is not known.
- 2:9450: service $FC is past the table of bank 4. The effect is traced and harmless; the intended service is not known.
- 7:FC32: operand of a cut branch. Live DrawEpilogueRow (6:BC33) has a BEQ with the same operand at the same place, so it was most likely that BEQ.
- sceneExitFlags bits 0, 4 and 5: the effects are known (EXIT_ constants), but no located code sets them. They look like debug keys.
- King Ghidorah, Varan and Gezora fetch a random number and then ignore it. Reason unknown.
- 3:BC00-BC04: five bytes $0A behind the life table. They could be the end of an older, longer table; not proven. The three bytes before them are explained: a stale piece of bank 2.
- 7:F0C8: the first 16 bytes of the story text are never read. Only some of them are letters of the story font.
- 0:86E0, 1:81D0, 1:9D52, 3:9C24, 4:81BE: no located reader.
- The residue at 7:FC61 and before the reset stubs (BFC2/BFC4) belongs to another program of unknown origin.
- CHR page $0C: named only by unused Rodan; its upper rows are not identified.

## Descriptions, not official names
- Object and scenery names (leaper, carrier, splitter, gate gun, warship gun, rock core, helper bomber ...) describe behaviour, appearance or the levels they stand in. The game does not name them.
- Level terrains (rock towers, mountains, ruins, stone heads, tentacles, machine, warship, living rock) are named from maps rendered with the located CHR pages.
- The story formations are named from sprites drawn with the CHR page of their scene. "Craft in front of King Ghidorah" is the least certain.
- Sound names give the place of use, not a listening test. Only sounds with an identified use have a constant.
- Planet order comes from the name records in bank 7 and the password words.

## Unused content, reached only by force or not at all
- Messages 34 and 35 (no text), sprite numbers $E7-$EF (pointers into an attribute list): never requested by located code.
- Playable Rodan (monster 2) and Angilas (monster 3). The Rodan entry $1A of PlayerBodyTypes is stale; his routine is type $0F.
- Level 7 repeats the map of level 0. No board cell leads to levels $06, $07, $0E, $1B, $1C and $24.
- Sound commands $9A/$9B and drum bytes $B0-$BF: none of the 70 sounds uses them.
- End page at 3:9CB1; credit screens at 7:F96A; staff roll at 7:DCEB, which has no font in this ROM.
- Routines marked "No located caller" were searched for direct calls and the known tables; an indirect call through an unknown table is not excluded.

## Stale tails
- Banks 0, 2-5 end with an older build of bank 6; bank 1 has a copy of bank 2 up to BDDF and then the older bank 6. All these tails are byte-identical to the end of the bank 4/5 tail. A script compared every stale instruction with its live original: same opcodes and lengths everywhere, apart from moved addresses and a few edited data bytes. Most of these are names on the cast pages that were corrected later: GEZORAH, VARAGON, HEDRAH and MECHAGODZILLA became GEZORA, BARAGON, HEDORAH and MECHA.GODZILLA. The two longer names explain the shift of two bytes.
- 5:A472-A47F is a stale piece of BuriedCannonHidden (bank 2), 3:BBFD-BBFF one of live 2:BBFC. 7:FC33 is a similar fragment.
- Operands that point outside a tail stay numeric with a note.

## Settled by runs of round 2, no longer open
- The helper of type $34 does not strike the player, but bombing shot-like targets costs him life (level $08 by play; the single cases with patched objects).
- A volley has up to eight shots, one per frame (patched duel starts, then untouched play of the computer).
