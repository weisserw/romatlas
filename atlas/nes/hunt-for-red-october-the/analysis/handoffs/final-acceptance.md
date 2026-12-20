# Final acceptance handoff

Status: complete. `commentary.py audit` passes: byte-identical rebuild, 3449/3449 review entries, editorial audit reviewed. No classification or boundary change. The coordinator still has to write archive-options.json and build the archive.

## What changed
- The seven corrections from [round 1 redirect](../redirect/r1-behavior/comment-corrections.md) are in the source, constants, RAM names and review summaries. Every place that repeated a corrected claim was searched for.
- Six further mistakes found while reading the code are fixed; the list is in [editorial-audit.md](../../commentary/editorial-audit.md).
- 1217 of 2581 immediates now show a name or character (384 before). Notes were added where long stretches had none.
- `../investigation.md` has a section with later corrections. `../leads.json` has a history entry for L2 and L4-L8; no status changed.
- The generator gained `cm_imm.py` (constants and rules for immediates) and `cm_note.py` (adds notes) in `../tools`.

## Open uncertainties
Full list: [uncertainties.md](../../commentary/uncertainties.md).
- Whether the keep-flag test in `spawn_object` is inverted, and whether two odd object scripts are mistakes: intent, not visible in the ROM.
- Purpose of `irq_surface_split`; CHR bank meant for `no_object`.
- About 25 routines and a few small data runs without any known reference.

## Not checked
- No new emulator run. Behavior marked as seen comes from the redirect runs with edited RAM.
- Scripts of banks A-F, records of banks 0-8 and CHR were sampled, not reread in full.
- Sounds were not listened to. Sabotage rooms 2-4 and a natural playthrough were not played.

## Integrity
ROM, maps, state, `commentary/before`, baseline files and earlier evidence match the checksums taken at the start. No toolkit issue was found.
