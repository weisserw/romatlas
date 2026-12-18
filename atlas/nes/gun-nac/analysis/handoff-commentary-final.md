# Handoff: final commentary acceptance

Status: complete for pass-002. Not interrupted, no ranges remain. Map, state and ROM are unchanged.

| Gate | Result |
| --- | --- |
| commentary.py audit | passed: 2130 regions, 860 units, editorial audit reviewed |
| Byte-identical rebuild | true, on the final source |
| game.asm sha256 | 1a724c6f...1d784 (full hash in commentary/audit.json) |
| Map and state | valid, 0 unknown bytes, identical to pass-002 (analysis/current-audit.json) |
| Address-derived names, bare memory operands, runs of 60+ uncommented instructions | 0, 0, 0 |
| Lead L-008 | verified |

analysis/current-audit.json is written by analysis/factcheck/current-audit.py. There is no analysis/annotations.json: no tool in this workflow produces it, and the archive script lists it as optional material only.

## Checked by reading
- All code routines of banks 0-7, 11, 14 and 15, in three parts: analysis/factcheck/part-a.md, part-b.md, part-c.md. Each lists its changes as old => new.
- All 69 corrections of redirect round 2. Two were partly wrong and are applied only in part: C02 and C15. Several are worded differently.
- Introduction, bank headings, RAM and field definitions, flags, constants, and the stage data formats against their decoders.
- All 73 sound streams were decoded for unknown commands (part B). Map rows, overlay rows, stage timelines and story texts were not described one by one.

Part C changed 194 notes, 108 of them corrections. It also found that the 16 bank headings and the heading of the character data had never reached the source. They are in place now, after a check.

## Checked by running
- Stage 0 can be chosen in CONFIG.SYS and runs, with the controller alone (analysis/factcheck/part-c-stage0.log).
- The keep-order test of the sprite list never failed in three runs of 300 frames (part-c-run.log). Two of these started from patched snapshots.
- Earlier runs used in comments: pictures of objects (mostly artificial spawns), tile banks by bomb type, the read in the NMI exit, the hidden shop money and NON DEATH. See the redirect handoffs.
- Everything else rests on code and data.

## Remaining uncertainties
- commentary/uncertainties.md has the full list: object names from behaviour or pictures, types $CC, $CE and $CF without a clear picture, types without a known creator, unused tables and routines, the left-over Japanese titles, and the purpose of stage 0.
- The intention behind tests that never succeed and other faults of the game is inferred.
- Each routine was read once in this fact check. A random second reading of 14 routines found no error, but single mistakes may remain.
- No full hardware or game compatibility is claimed. No new toolkit issue was found.

## If the text is edited again
Change commentary/notes/, run commentary/tools/apply.py --write and review.py, then commentary.py audit. apply.py refuses to write if game.asm was edited by hand. review.py keeps the editorial audit entry, so set it back to pending for larger changes.

## Archive repair (2026-12-17)

After this record, 177 quoted text rows of game.asm were respelled as equal hexadecimal
bytes so that the source can be archived. Lines, labels and earlier comments are unchanged; the
audit and the byte-identical rebuild passed again. Source hashes given above are
those before the repair; the current one is in commentary/audit.json. See
commentary/archive-repair.md.
