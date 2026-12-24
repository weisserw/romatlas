# Investigation ledger

## R1 method
All code comes from one bank-aware static walk (tools/walk.py) rooted at the RESET/NMI/IRQ vectors, cooperative-task
starts ($FC63 via $10/$11), IRQ handler installs ($16/$17), two 95-entry object handler tables ($EB9D spawn, $EC5B update,
bank per type $ED19), the per-stage palette tasks ($D151) and six inline/indexed jump tables.
It decodes with no overlapping instructions. Every opcode seen in the emulator falls inside it (tools/coverage.py, "outside walked code 0").

Data was assigned from consumers, not left over by default. tools/refs.py lists the operand that reads each gap; format parsers then tile the large areas exactly:

| Area | Parser / proof |
|---|---|
| Stage banks 0-9, $8000 up | Highest screen id ends at the room-map pointer; highest object index ends at the next code/data byte, for all 10 stages |
| Bank 9 text | Pointer targets partition the area; each string ends in $FF before the next |
| Banks 10-11 metasprites | 535 pointers parsed, no conflicting claims (tools/sprites.py); 98 bytes between claimed records are embedded pairs with no parsed user |
| Banks 12-13 sound | 54 sounds parsed with the interpreter grammar and end exactly at the next (tools/sound.py) |
| Bank 13 screens | Static call sites of $C8E4/$C917/$C941; streams abut (tools/screens.py) |
| $FFF0-$FFF9 | Internal cartridge header; PRG and CHR checksums and validation byte recomputed and equal |

## Corrected during R1
- $EFD7 is the high half and $F079 the low half of the animation pointers (first labelled the other way round).
- 4:$BC22: 64-byte start table plus five 25-byte vector tables, not one 189-byte table.
- 12:$8916: 8 octave limits, periods start at $891E.
- 5:$B98E: attract-mode input script, pointer set at e:c734-c73a, not residue.
- RAM $8D is locks remaining and $8E is lives (an external RAM map lists $8D as lives).

## Open questions (none blocks code/data classification)
- Direct bank-7 spawn entries for types $0A-$10 call $B7CF only for form 7; the target is valid in bank 8, not bank 7. Normal use calls these from form code. Whether the bank-7 dispatch is ever used is unknown.
- CHR banks $12,$13,$18,$19: no static literal select found. They are Image by PPU-only wiring and visible tile structure; which code selects them is unresolved.
- Player-form names in tables follow an external order (Nemo, Frog, Lizard, Mole, Crab, Fish, Gorilla, Mouse, Bee); only frog was matched visually.
- Runtime traces were sampled, so "not executed in saved traces" does not mean dead.

## R1 redirect (details: handoffs/r1-redirect.md, scripts and logs: redirect/r1/)
Answers to the open questions above:
- Types $0A-$10 are never spawned through the bank-7 table: no stage list holds them and form code calls the handlers directly. The mouse hammer's `jsr $B7CF` at 15:$E743 ran with bank 8. The map has no error here; the walk also followed bank 8.
- CHR $12/$13 come from table 14:$D1DE (chrBank0), $18/$19 from the toy train wheel steps (chrBank1).
- The 98 orphan metasprite bytes are lists of nine shapes no frame uses (64), ends of over-long shapes (30) and two cut-off tile pairs of animal frame $4B (4).
- Form names: movement of lizard (2), mouse (7) and bee (8) on the ground matches their code.

New facts:
- The game ends on "PRESENTED BY CAPCOM" with "The End" and never returns to the title.
- Sounds $0B, $13, $1D, $1E and types $0E, $4E, $4F cannot be selected by any value. Type $35 is never placed either.
- Confirmed in the running game (edited RAM): manta ray dive choice, leaking group count, bat, king orb facing, penguin rain index 11, one-pixel sprite offset.
- Opcodes seen running: 13,046 of 18,938 (redirect/r1/exec-redirect.json adds to evidence/exec-r1.json). None lies outside classified code, and 39 traced frames show no data read of code or padding.

## R2 disassembly (details: handoffs/r2-disassembly.md)
R1-META-01 was checked again from the ROM bytes (evidence/r2-apply.py stops if a check fails) and applied:
- 8:$B7CF: the code before it ends in `jmp $B810`, no branch crosses the boundary, and `jsr` at 15:$E743 is the only $B7CF operand in PRG.
- 14:$D1DE holds $0C, $10, $12. tools/chr.py has $14 typed in place of $12, which is why pass-002 missed banks $12/$13 and named the wrong table for $14/$15. Banks $14/$15 come from the stage 2 entry of $EE41.
- The code at 0:$B52E-$B539 steps chrBank1 through $16, $18, $1A.
- Metasprite leftovers: 4 bytes, and 64 + 30 bytes, recounted from the pointer tables. No code uses these bytes, so their reading as shape entries rests on the pointers and the space up to the next list.
- The zero runs at 9:$BFF6 and 13:$9FF4 follow a text terminator and a full 32-byte palette.

Known and left alone: 62 code records say fewer opcodes were "first seen in natural-input scenarios" than exec-r1.json supports. build_map.py looked at only one bank context per opcode. This affects evidence text only.

## R2 redirect (details: handoffs/r2-redirect.md, scripts and logs: redirect/r2/)
- No classification error. 49 of the 51 regions that had never run were seen running once all frames around their trigger were traced. Only the spawn entries of types $4E and $4F remain; no stage or code gives these types.
- Opcodes seen: 15,186 of 18,938 (redirect/r2/exec.json adds to the two earlier files). None lies outside classified code.
- 93 random comments checked: 1 wrong, 1 imprecise. Related error: intervals of enemies that pause were given without the pause (rabbit, eye dropper, vulture, puffer fish). Measured: 80, 93, 56 and 160 frames.
- In an effect's channel mask, bit 0 is square 1 and bit 3 is noise. The labels in game.asm have this right.
- Unused sounds decoded and played: $0B is a looping 17-second tune; $13, $1D and $1E are effects of 18, 51 and 53 frames. Their purpose is unknown.
- The US manual does not name characters B-F. The kana question needs the Japanese version and stays closed.

## Final acceptance (details: handoffs/final-acceptance.md, scripts and logs: scratch/fa/)
- Map, state and ROM unchanged. Only comments and one constant name (ANIM_KEY_BLINK, formerly ANIM_EXTRA_LIFE) changed.
- Measured with edited RAM: wall cannon volleys every 77 frames; tree monster shots 80, 108 or 228 frames apart; cymbal throws 17, 33 or 49 frames apart. A timer loaded with N and acted on at 0 gives N+1 frames.
- The beast of Nightmare Land 2 (type $13) is green and looks like a crocodile. The old comment called it purple.
- Item script $65 is the blinking key; the extra life is not animated.
