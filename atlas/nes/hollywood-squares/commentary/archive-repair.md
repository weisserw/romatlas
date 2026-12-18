# Archive repair

## Diagnosis
The archive stores references to the baseline and the ROM, never copied ROM text. The commented source spelled out the quiz records and screen messages as quoted strings, while the baseline takes them from image.nes. The archive script therefore stopped at the first quiz question ("unrepresentable source edit"). The same applied to every other quoted string in the source.

## Edits
- 2014 text lines in banks 0 to 4 and bank 7 now use the macro RomText, or RomTextAt where a screen position comes first. Both copy the text from image.nes by file offset and length. Labels, terminators, screen positions and comments are kept.
- The macros and a short explanation are at the end of defs.inc.
- Each quiz line now names its field: question, joke, incorrect answer or correct answer. The three letter grid rows say what they hold. The header comment of each quiz file mentions the macro.
- The four signature bytes in game.asm are written as hex values.
- The files that review.json cites for text kept their line numbers, so no source location and no review entry changed. Its editorial notes gained one sentence about this repair.
- archive-options.json: this file was added as a final document and the backup copies as omitted ones. The game entry is unchanged.
- The edit was made by analysis/tools/commentary/romtext.py. It must run after build.py, which still writes the quoted form. The earlier source is in analysis/archive-repair-backups/ with checksums.

## Verification
- A separate comparison with the backup found that all 2014 slices equal the text they replaced.
- A diff against the backup shows only the edits listed above.
- The rebuild is byte-identical and the strict editorial audit passes: 1106 entries and 282 code units.
- The probe archive restored the exact source and the exact ROM, with editorial completion reported as true.

## Limitations
- The source no longer shows the wording of the texts. To read it, look at the given offset in image.nes.
- 488 region comments in the map and state files, and in the frozen baseline copies, still quote short openings of ROM texts. The archive contains these files unchanged. The frozen files were not edited. The owner should decide about this before publishing; see analysis/handoffs/final.md.
- Three bytes at bank 7 $C24C-$C24E keep their unknown meaning and the user-authorized fallback.
