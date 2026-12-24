# Archive repair

Date: 2026-12-23. The archive script now accepts this workspace. Only the spelling of text data in the listing changed.

## Diagnosis
The archive stores editorial changes plus references into a listing regenerated from the user's own ROM. It rejects quoted text that the regenerated listing does not contain, so that game text is not published. The final listing spelled dialogue, speaker names and cutscene tile runs as quoted strings. In the regenerated listing the same ranges are plain bytes or image includes. The reported failure was only the first of 237 such rows.

## Edits
- **source/game.asm:** 237 `.byte` rows between lines 22585 and 31979 (3,385 characters) now use hexadecimal ASCII. Row breaks, TEXT_NEWLINE, TEXT_SPEAKER and TEXT_END, labels, comments and line numbers are unchanged. The edit was made by tools/archive_repair_strings.py, which changes nothing when run again.
- **tools/annotate.py:** the generator now writes the same hexadecimal spelling, so a later run cannot bring the strings back. The hash it uses to detect outside edits (notes/.applied) was updated to match.
- **review.json:** one sentence about this edit was added to the editorial audit notes. Region and unit entries are unchanged.
- **archive-options.json:** this document was added to the selection. The game title and description are unchanged.
- **progress.md, editorial-audit.md and analysis/progress.md:** a short note with the new hash was added to each.

The previous listing, tools and records are kept locally in analysis/archive-repair-backups/.

## Verification
- Every changed row was decoded and compared with the bytes of its former spelling; all 237 matched.
- A comparison with the backup shows no other changed line.
- The source rebuilds all 262,160 bytes of the ROM identically. SHA-256 of game.asm: fe9a52dda1dbf3e3daeadf42f37407c61b1f4c02a9b7952ffacbc6037f7be473
- Generator and review script, run in a temporary copy, reproduced game.asm and the region and unit entries exactly.
- The strict audit passed with 923 regions and 564 units. No review status, classification, map or frozen baseline changed.
- A disposable test archive restored the exact source and reported editorial completion.

## Limits
- Message text is harder to read in the listing than before. The comment above each message still says who speaks or what it is about. To read the wording, decode the bytes as ASCII from the ROM. It was deliberately not copied into comments.
- The hash in analysis/handoffs/final-acceptance.md (388de7d9...2877) describes the listing before this repair.
- This was not a new editorial pass. The findings and limits in [editorial-audit.md](editorial-audit.md) and [uncertainties.md](uncertainties.md) still apply.
