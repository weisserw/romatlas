# Archive repair

## Diagnosis
scripts/archive.py stores the final source as references into the frozen baseline source plus editorial text. It does not store new string literals.
The baseline includes the iNES header and the warm-reset signature as raw bytes, so two quoted strings in the annotated source could not be represented:
- `InesHeader`: the header tag. This was the reported failure.
- `WarmSignatureText`: the signature string. The same rule would have rejected it next.

## Edits
All edits are in the workspace. The toolkit was not changed.
- commentary/source/game.asm, lines 497-498: the 16 header bytes are now two `.byte` rows in hexadecimal. The `.res` padding is written out as well, because the archive's header adaptation only recognizes consecutive hexadecimal `.byte` rows. The text form is kept in a comment.
- commentary/source/game.asm, line 766: the signature is now hexadecimal `.byte` values, with the text in a comment.
- commentary/authoring/build_source.py: the same three spellings, so the generator still matches the source. It was run only in a temporary copy, where it reproduced game.asm and review.json exactly. It was not run in the workspace.
- archive-options.json: this document was added. The game object was not changed.
- commentary/progress.md: a note about this repair was added.

No line was added or removed, so review references did not move. Labels, instructions, existing comments, the map, the frozen baseline and review.json are unchanged.
The previous versions are in analysis/archive-repair-backups/.

## Verification
- commentary.py verify: byte_identical true.
- The three changed lines were reviewed against the original bytes and the surrounding comments.
- commentary.py audit: passed with 257 regions, 273 units and editorial_audit true. The existing review credit still applies; none was added.
- Hashes of input/game.nes, maps, analysis/state.json, the frozen baseline files and review.json are the same before and after.
- Source SHA-256 after the repair: e10a74d116fc65ed3f7c20ff7724af502f7b274882983c88d4fe73f934d96496. The hash in analysis/handoffs/final-acceptance.md is that of the source before the repair.
- archive.py, run against a disposable destination with the documents in archive-options.json: ok, exact_source, byte_identical and editorial_complete all true.

## Residual limitations
The repair changes spelling only. The open questions in commentary/uncertainties.md and the sampling limits in the editorial audit notes still apply.
