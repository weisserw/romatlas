# Round 2 disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

- Input pass-001, output pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json). Byte identical.
- Lead R1-C1: verified and applied. No byte moved between code and data.

## Changed regions
Region ids are kept. The other 594 regions are identical to pass-001, and next_id is unchanged.

| Id | Before | After | CPU range now | Kind | Label |
|---|---|---|---|---|---|
| 183 | offset 32369, length 160 | offset 32369, length 144 | bank 1, $BE61-$BEF0 | Data | PeriodTable |
| 184 | offset 32529, length 47 | offset 32513, length 63 | bank 1, $BEF1-$BF2F | Padding | none |

The comment and evidence fields of both regions were rewritten.

## Why
- PlayNote ($DB7E) reads word 2*note with no range check. It is the only reader of the period pointer; the header loader is the only writer.
- The 72 words fit the pitch formula from C2 within 4.4 units: 12 notes for each of 6 octaves. The next word is $FFFF.
- The highest pulse entry in any stream is 71. Entries 72-74 and 76-79 are never read.
- Sound $14 reads entry 75 ($BEF7-$BEF8): triangle note $3F at $BBAA, with the triangle pointer at entry 12. The formula would give
  about 21 there, and the ROM has $FFFF. This is a read past the table end, so the word stays in the fill.
- No instruction operand names an address in the fill. The bank reset vector ($BF00) does point into it; see R1-T2.

## For commentary
- Carry the records of regions 183 and 184 over by id. In commentary/source/bank1.asm, move the last 16 $FF bytes from PeriodTable to the
  fill, and correct any text that says 80 periods.
- Mention at the fill that sound $14 reads one word of it.
- R1-T1 to R1-T5 are untouched and still ready.

## Open
Nothing in classification. Toolkit issues: none new; TK-001 still stands.
