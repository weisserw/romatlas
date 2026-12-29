# Commentary progress

## Round 2 (complete, with final editorial acceptance)

Input: checkpoint `pass-002`. The map did not change. The round 1 commentary is preserved in `analysis/round-1/commentary/`. Its source, names and review credit were carried forward by physical range.

- All corrections of the redirect table are applied. Each was checked against the code first.
- `UnreferencedReturn` (0x3C254) is described as an inference.
- About 1,150 branch labels have new names. No numbered label is left. 86 `@ReturnResult` and 85 `@Return` remain as shared exits.
- Record sizes, map widths, limits, video addresses and save pieces have symbols. 21 word constants and 6 long constants of 256 or more stay plain, because they are factors in formulas. No raw address-like constant is left.
- 24 procedure headers, 12 argument notes and 16 native descriptions were corrected.
- The strict audit and a fresh verify passed: 2,822 regions, 800 units, byte-identical. [Editorial review](editorial-audit.md).

The scripts and label lists used are in `analysis/r2notes/`. The edit scripts are records and must not be run again. After an edit of the source, `review.py --audit` recalculates the locations. `analysis/r1src.py` must not be run, because it would overwrite the source.

## Round 1

Input: checkpoint `pass-001-final`. The map did not change. All 2,822 entries of [review.json](../analysis/round-1/commentary/review.json) are reviewed, with 799 code units. The final editorial audit was left to round 2.

[source/game.asm](../analysis/round-1/commentary/source/game.asm) holds the complete program with commentary:

| part | amount | treatment |
|---|---|---|
| bytecode procedures | 468 | purpose header, named arguments and locals, a comment for each statement, symbolic calls, fields, texts and branch targets |
| bytecode operations | 30,693 | written with mnemonics; 3,169 direct calls |
| native routines | 331 | purpose, named branches and operands; notes inside the longer routines |
| data, text, picture and padding regions | the rest | format, limits and consumer |
| unknown byte | 1 | note at `UnexplainedByte` |

The decoding was scripted. The 468 purpose texts were written one by one from the decompiled procedures. Summaries for groups of similar records (texts, animation frames, songs, portraits, opcode handlers) share their wording because the records share a format. Picture data is described from its size and consumer; most pictures were not drawn one by one.

The interpreter, its calling convention and the frame layout are explained once at `VmEnterProcedure`. The opcode list stands with the other constants at the top of the file.

### Sources of the text

- `analysis/r1notes/` holds the authored notes for procedures, native routines and data. `analysis/r1cmt.json` holds names, types and record fields.
- `analysis/r1src.py` built the first version of the source from these files. The source is now the maintained copy. Running the script again would overwrite later hand edits.
- `analysis/r1review.py` copied the summaries and line numbers into the review inventory.
- `analysis/r1rec.py` checks that the archive recipe can reproduce the source. It passed, and no label looks like an address.
- `analysis/r1-decompiled.txt` is the decompiled text of all procedures.

### What was still numeric or generic after round 1

- 160 word constants of 256 or more are plain numbers, mostly limits and amounts.
- 20 constants are cartridge RAM addresses or block lengths. 18 are in the save and load procedures, and 2 are limits in `ClampDeltaTo30000`.
- About 290 of 2,404 branch labels have a general name such as `@ChooseValue` or `@Continue`.
- A few variables that the original never uses are named `unused`.

### Verification

`commentary.py verify` rebuilt the ROM byte for byte. The result is in [verification.json](../analysis/round-1/commentary/verification.json). The images and settings next to the source are unchanged. Open questions are in [uncertainties.md](../analysis/round-1/commentary/uncertainties.md).
