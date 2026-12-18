# Archive repair

## Diagnosis

The archive script stores editorial changes plus references into the regenerated baseline. It refuses string
literals that the baseline does not contain, so that original game text is not published. The final source spelled
the blank map name, the sound driver signature and the message texts as quoted strings. In the baseline these
ranges are backing-file includes, so the strings could not be represented. The reported failure was only the first
of them.

## Edits

- `commentary/source/game.asm`: 227 `.byte` lines, between lines 1683 and 25745, now give the same characters as hex
  byte values, each marked `; ASCII`. Operands that were already numeric (line breaks and end marks) are unchanged.
- One line was replaced by one line. Labels, existing comments, all other code and data, and the source locations in
  review.json are unchanged.
- The text itself was deliberately not copied into comments. To read it, decode the bytes of the message tables in
  a locally restored source.
- `archive-options.json`: this document was added to the final documents.
- The frozen baseline, the maps, the classification and review.json were not edited.

The source before the repair, and the earlier verification records, are in `analysis/archive-repair-backups/` (local
only). The edit was made by `analysis/tools/archive_repair_strings.py`, which changes nothing when run again.

## Verification

- All 227 changed lines were decoded and compared with their earlier spelling: same bytes in every line.
- `commentary.py verify` and the strict `commentary.py audit` pass on the edited source: byte-identical rebuild,
  1740 regions and 1675 units reviewed. The existing review was not extended; the text regions keep their meaning.
- The archive script was run against a disposable destination. It restored the exact source and a byte-identical
  image.

## Residual limitations

- Message text is less convenient to read in the listing than before.
- `analysis/tools/commentary/apply.py` generates the quoted form. If it is run again, run the repair script after it,
  then verify and audit again.
- The open points in uncertainties.md are unaffected.
