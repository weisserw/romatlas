# Commentary progress

Status: complete on pass-004. No ranges remain.

Classification: 163853 bytes on evidence, 3 bytes as data by authorized fallback (not proven), 0 unknown. The fallback bytes are 5:A931, 6:A931 and 7:F0BD. Their meaning is unknown.

- Round 3: new baseline from pass-004. The three comments and review entries were rewritten. All other review credit comes from the final pass on pass-003, because nothing else in the map changed. The previous commentary is in analysis/round-2/commentary.
- Source: `source/*.asm` and `*.inc` are written by `tools/build_source.py` from `tools/notes/` and `tools/sound_names.py`. Edit the notes and rerun it. Do not edit source by hand. Named constants live in `tools/notes/constants.txt`, and the builder rejects a name whose value does not match the byte.
- Kinds: `tools/clist.py` takes the kind of each item from baseline.json. analysis/regions.json still lists the three fallback bytes as code. The tool overrides that and stops at any other mismatch.
- Review: `tools/make_review.py` fills `review.json`. Rerun it after a source build, because line numbers move. It writes "reviewed" for every region, so a changed map needs a new reading first. It leaves `editorial_audit` alone, so set that back to pending after a content change.
- Final pass on pass-003: all code of banks 0-4, 6 and 7 was read again. What was read, carried over and fixed is in editorial-audit.md. Leads L11 and L12 are applied and verified. Plain immediates: 1336 before, 1283 after.
- Verification is byte-identical, reading-after.asm is refreshed and `audit` passes.
- Text is written as byte values, because the archive recipe rejects new string literals. See the addendum in editorial-audit.md.
