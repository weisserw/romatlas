# Commentary progress

Round 4 commentary: finished, including the final editorial audit. Input checkpoint: round4-disassembly.
The commentaries of rounds 1, 2 and 3 are kept in analysis/round-1, round-2 and round-3, each with checksums and a snapshot of the tools.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Of these, 262157 bytes are evidence-backed and 3 bytes are generic data by user-authorized fallback, not proven.

## How the source is maintained
- Edit commentary/notes/*.txt, not commentary/source: tools/cmt.py generates source/ from the notes and the ROM.
- `python3 -B tools/cmt.py build`, `tools/asmcheck.sh`, `python3 -B tools/cmt.py gaps`, `python3 -B tools/review_ledger.py`, then the toolkit's `verify`, `read` and `audit`, and last tools/archive_precheck.py.
- tools/annot.py PAIR|F START END prints code with its notes. The notes grammar is at the top of tools/cmt.py.
- After a new `prepare`, copy notes/ and uncertainties.md from the preserved copy, run the chain, and write the editorial notes in review.json. tools/review_ledger.py does not write those.

## This pass
- The notes and ledger entries of the three $60 bytes (file 0x4711, 0x9bb1, 0x16ba3) now say: generic data by user-authorized fallback, not proven, role not established. Their labels are unchanged.
- Three bank files began with data that had no explanation (banks 1, 7 and 9). Each now names the object that continues there.
- The main loop compares the exit request with EXIT_StepDone and EXIT_Terminal instead of numbers. The heading of bank 13 was reworded.
- No other comment, label or operand changed.

## Text objects
- The source holds no string literals of game text: the archive recipe refuses them. The 29 text objects are hex bytes, with one source line per typed row in pages and briefings ({page} in the notes) and one per record in the key map and default names.
- Each object's note says in our own words what the text tells the player. Codes are explained at TerminalPageNeedCard and BriefingWarning.
- `python3 -B tools/texts.py [NAME]` prints the decoded texts from the local ROM. Do not copy its output into notes or documents.

## Ledger
1161 entries (506 code, 612 data, 27 text, 16 image) with 857 units, all reviewed. Each summary in review.json ends with the basis of its credit in brackets.
- Round 4: only the 3 fallback bytes. Their map records and notes were reviewed; the bytes were not identified. They now count as data entries with one unit each, hence 857 units instead of 854.
- Carried from round 3: 493 code entries with listing and comments read, and 13 more whose unrolled body was only skimmed. 249 data entries with the note read and contents credited from rounds 1 and 2. 111 with the note read and contents by format only.
- Scripted from pointer tables, contents not read: 291. Header: 1.

Read in round 4: the source around the three bytes; 25 excerpts, about 1,800 lines, from all 16 PRG bank files; the CHR page notes and part of ram.inc; and the header notes of the longer routines with few inline comments. The rest was not read again.

## Checks
- The assembled source is byte-identical. All six gap counters are zero, and all 526 global code labels have a header comment.
- 385 numbered data labels have no comment of their own; the first of each family explains the format.
- The toolkit's `verify` and `audit` passed (commentary/verification.json, commentary/audit.json), and the reading copy was refreshed. The audit checks inventory, names and rebuild, not the quality of the prose.
- tools/archive_precheck.py reports a complete editorial status, no unselected document and an exact, byte-identical restore.

## Remaining
Nothing for this phase. Unresolved meanings are in uncertainties.md.
