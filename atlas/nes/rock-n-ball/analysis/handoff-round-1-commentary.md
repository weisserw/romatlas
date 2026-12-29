# Handoff: round 1 commentary

- Scope: one commentary pass over all classified source. Redirect not started, map unchanged.
- Input: round-1-disassembly. Output: generated/round-1-commentary (copy of commentary/source).
- Verification: byte-identical, [report](round-1-commentary-verification.json). Reading copy refreshed.
- Remaining ranges: none. Pending: `editorial_audit`, reserved for final acceptance.

## Readability
- 1,245 routine, table and image labels plus about 1,370 local branch labels. The toolkit naming check finds no address-like names and no phase 1 labels remain.
- Every data label has a role or format note. Of 644 global code labels, 141 have no comment of their own: vectors, one-line stubs and short continuations with self-explanatory names.
- Buttons, sounds, game modes, ball states, awards and pointers are symbolic. Coordinates, tile numbers, palette rows and most CHR bank numbers remain numeric.
- Notes for repeated table formats (tile maps, attributes, masks, responses, sound streams) use shared wording by table type.
- Weakest spots: sound streams are described at stream level only; graphics banks are named by their users and a visual check, not tile by tile.
- This pass read code. It did no new gameplay tests.

## Questions for redirect
1. L04 has a static answer. `play_sprite_chr_bank` ($E:D637) supplies the sprite CHR bank once the ball leaves the launcher; Bomber and Attack use 0E, a 2 KB bank covering 0E and 0F. Confirm by watching the CHR registers during play.
2. `hole_record_ptrs` ($E:D8CA) has five valid pointers. Its last six bytes are the x column of pinball's hole record, so the region should be split.
3. Consumers or bounds to correct in the map: 0:8F2C (108 bytes) continues the flipper sprites; 0:9B54 (146) continues the flipper responses; 1:8F98 and 1:9560 are goalie leg masks; 1:9BE6 and 1:9C06 are goalie body masks; 0:9C02, 0:9C5C and 0:9CAC continue the tables before them; 3:9CE0 (800) is all $FF, because names are read at that address with bank 2 mapped.
4. The AND at the end of bank E takes its operand from the first byte of bank F. The map holds this as two regions.
5. Do the recolour items affect play? See [uncertainties](../commentary/uncertainties.md).
6. In the bonus room the first hit on an enemy should pay 1,000 and the second 3,000. Confirm in play.
7. `cpu_control` reads as 0 = CPU on top, 1 = two humans, 2 = both CPU. Confirm with WATCH, which is part of deferred G17.
