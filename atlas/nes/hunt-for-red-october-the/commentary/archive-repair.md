# Archive repair

## Diagnosis
The archive stores source only as references into the generated baseline plus editorial text. It rejected `bank_9.asm` because the commentary phase had written message bytes as quoted strings, which the baseline spells in hex. The reported line was only the first: 186 rows in `bank_9.asm` (176), `bank_c.asm` (9) and `game.asm` (1) had the same problem.

## Edits
- The 186 strings are now the same bytes in hex. Each row stayed one row and no line moved, so the source locations in `review.json` are unchanged.
- The text can no longer be read in place, so 39 message labels in `bank_9.asm` got a short gist. Two format comments (`bank_9.asm`, `bank_c.asm`) now say that the text is ASCII in hex. The button codes are listed in [gameplay.md](../analysis/gameplay.md).
- Labels, boundaries, classification and other comments are untouched. Strings the baseline also quotes were left alone.
- `progress.md`, `editorial-audit.md` and the audit notes in `review.json` mention this step. `archive-options.json` lists this document; its game text is unchanged.
- The conversion is the script `analysis/tools/cm_archive_text.py`. It must run after `cm_apply.py` if the source is ever generated again.
- The files as they were before are in `analysis/archive-repair-backups/` (local, not archived).

## Verification
- A comparison of every changed row with its backup gave equal byte values; all other changes are comments. All changed lines were reviewed.
- The source rebuilds byte-identically, and the strict editorial audit passes: 3449 regions, 1686 units.
- ROM, maps, state and frozen baselines have the same checksums as before the repair.
- A disposable probe archive was built and restored to the exact source and the original ROM bytes.

## Residual limitations
- Messages are harder to read in the source. The gists are paraphrases. Speakers are named from the dialogue and the portrait commands; where that was unclear, no speaker is named.
- The iNES header is written out as bytes, two of them in decimal. Restoring from a ROM copy with a different header may therefore fail; the original image works.
- The open questions in [uncertainties.md](uncertainties.md) and the limits of the [editorial audit](editorial-audit.md) still apply.
