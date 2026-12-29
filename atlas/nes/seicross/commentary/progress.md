# Commentary progress

Final editorial review done on baseline pass-001. The map is unchanged and no range is deferred.

- Code: 4,909 instructions in 155 named routines, with 455 local branch labels. The final review read all of it against its comments.
- RAM, object fields, constants, hardware registers and VRAM addresses are symbolic. Shared scratch bytes have context-specific aliases. Some animation masks and small pixel offsets stay numeric.
- Data: tables are source rows with format notes. Course maps, metatiles, spawn lists, metasprites and songs were checked by format. Their entries were not judged one by one.
- CHR ROM and DevelopmentLeftovers stay as binary includes.
- Final changes: the eight redirect corrections, plus wrong or missing explanations found in the reread. They are listed in analysis/handoffs/final-acceptance.md.
- Open questions and confirmed bugs: uncertainties.md.
- Results: verification.json, audit.json and the editorial_audit notes in review.json.

## Editing
source/game.asm is generated from authoring/*.txt by authoring/build_source.py. The builder overwrites game.asm and the review.json entries but keeps editorial_audit. Either edit the notes and rebuild, or edit game.asm directly and stop using the builder.

## Archive repair
The iNES header and the warm-reset signature are now written as hexadecimal bytes so the archive script can store the source. The output is byte-identical. See archive-repair.md.
