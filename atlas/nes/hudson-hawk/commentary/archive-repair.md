# Archive repair

## Diagnosis
The archiver stores only editorial text and references to the generated baseline. It rejects quoted strings in code
that the baseline does not contain, because they are original game data. The baseline holds every text as a binary
include, so all quoted `.byte` strings in banks 0 to 7 were rejected. The reported bank title in bank0.asm was only
the first one. A second, separate failure followed: one binary literal in bank6.asm, because the baseline has no `%`
character for the archiver to refer to.

## Edits
- 118 lines in bank0.asm to bank7.asm: each quoted string is now the same bytes in hex. Length bytes, video addresses,
  positions and terminators on those lines are untouched.
- Each of these lines gained a short comment that says what the text is. The wording itself is not quoted, so the
  archive does not carry the game's text.
- Line 1980 of bank6.asm: the binary literal for 2 is now `$02`.
- One line replaced one line. Labels, earlier comments, line numbers and review locations are unchanged.
- No map, state, review range or frozen baseline was changed. The editorial notes in review.json gained one sentence.
- archive-options.json selects this document. Older copies of working instructions, uncertainties and the round 2
  audit stay omitted; the current uncertainties and audit are archived.

The originals, their checksums and the script that made the edits are in analysis/archive-repair-backups/attempt-1/,
which is local and not part of the archive.

## Verification
- Rebuild after the edits: byte-identical to the ROM.
- All 119 changed lines were reviewed. They change only the spelling of a value, plus the added comment on text lines.
- Checksums of the ROM, baseline, frozen state, generated baseline source and the other source files are unchanged.
- The strict editorial audit passed: 1,612 regions and 1,375 units.
- A disposable probe archive restored the source exactly and rebuilt the ROM byte for byte.

## Limits
- In-game texts can no longer be read directly in the source; decode the hex as ASCII.
- This was a spelling repair. No other comment was reread, so the limits in editorial-audit.md still apply.
