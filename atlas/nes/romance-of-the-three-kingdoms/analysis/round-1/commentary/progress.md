# Commentary progress

## Round 1

Input: checkpoint `pass-001-final`. The map did not change. All 2,822 entries of [review.json](review.json) are reviewed, with 799 code units. The final editorial audit is still pending and belongs to final acceptance.

[source/game.asm](source/game.asm) holds the complete program with commentary:

| part | amount | treatment |
|---|---|---|
| bytecode procedures | 468 | purpose header, named arguments and locals, a comment for each statement, symbolic calls, fields, texts and branch targets |
| bytecode operations | 30,693 | written with mnemonics; 3,169 direct calls |
| native routines | 331 | purpose, named branches and operands; notes inside the longer routines |
| data, text, picture and padding regions | the rest | format, limits and consumer |
| unknown byte | 1 | note at `UnexplainedByte` |

The decoding was scripted. The 468 purpose texts were written one by one from the decompiled procedures. Summaries for groups of similar records (texts, animation frames, songs, portraits, opcode handlers) share their wording because the records share a format. Picture data is described from its size and consumer; most pictures were not drawn one by one.

The interpreter, its calling convention and the frame layout are explained once at `VmEnterProcedure`. The opcode list stands with the other constants at the top of the file.

## Sources of the text

- `analysis/r1notes/` holds the authored notes for procedures, native routines and data. `analysis/r1cmt.json` holds names, types and record fields.
- `analysis/r1src.py` built the first version of the source from these files. The source is now the maintained copy. Running the script again would overwrite later hand edits.
- `analysis/r1review.py` copied the summaries and line numbers into the review inventory.
- `analysis/r1rec.py` checks that the archive recipe can reproduce the source. It passed, and no label looks like an address.
- `analysis/r1-decompiled.txt` is the decompiled text of all procedures.

## What is still numeric or generic

- 160 word constants of 256 or more are plain numbers, mostly limits and amounts.
- 20 constants are cartridge RAM addresses or block lengths. 18 are in the save and load procedures, and 2 are limits in `ClampDeltaTo30000`.
- About 290 of 2,404 branch labels have a general name such as `@ChooseValue` or `@Continue`.
- A few variables that the original never uses are named `unused`.

## Verification

`commentary.py verify` rebuilt the ROM byte for byte. The result is in [verification.json](verification.json). The images and settings next to the source are unchanged. Open questions are in [uncertainties.md](uncertainties.md).
