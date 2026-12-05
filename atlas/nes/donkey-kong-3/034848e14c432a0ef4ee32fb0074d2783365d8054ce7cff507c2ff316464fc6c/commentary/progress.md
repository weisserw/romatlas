# Commentary progress — round 002

Full current-source readability is complete across all 69 regions / 24,592 classified bytes: Code 10,769, Data 5,631, CHR Image 8,192; unknown 0. All 69 review scaffold entries and 258 routine/structure units are reviewed. No readability ranges are deferred. Valid prior naming, branch/RAM/field constants and mechanics prose were reused across unchanged physical ranges rather than regenerated. Final editorial audit remains pending; whole-ROM classification and execution coverage are separate measures.

The entire prior commentary was copied to `analysis/round-002/commentary-prior-copy/`; the original working directory was also preserved as `commentary-prior-working/` before supported fresh prepare. Fresh before/baseline/state artifacts describe pass-002. Assets and linker layout were checked identical before carrying reviewed assembly; only accepted table spans, their source boundary notices and dependent indexed operand/CPU aliases changed. Review units were intersected with current physical scaffold bounds, locations refreshed, and the complete 69-range source inventory checked equal to the fresh scaffold. Rebase details: `analysis/round-002/commentary-rebase.json` and reproducible edit script.

`PlatformIntervalTable` now represents physical [3659,3719), five groups of four Y/minimum-X/exclusive-maximum-X triples. Nearby prose explains four-entry search, group selection and always-taken preceding branch. `PlantTargetXCoordinates` now represents [8731,8736), all five plant X coordinates with bounded index and the wrap path explained. Both use effective PRG slots [0,1,0,1]. Former platform-overdecode and RTI structural concerns are resolved by independently accepted evidence. A possible zero-player-X fallthrough remains a behavior uncertainty documented next to its real BNE, without inventing an interrupt entry or changing bytes.

Unresolved meanings elsewhere remain honestly explained: actor working names, reused scratch aliases, finer generic-table schemas, audio cue/note identities, sprite identities and full natural reachability. These are semantic limitations, not skipped readability. No additional structural question arose; no redirect invoked.

Fresh final `commentary/verification.json`: ok=true, byte_identical=true. `reading-after.asm` refreshed after final source edits. ROM SHA256 remains 034848e14c432a0ef4ee32fb0074d2783365d8054ce7cff507c2ff316464fc6c. game.asm SHA256 8674406ffb0fdcfcdf36affd73e879859e06a3effc6bf451a6b03c36582208a7; symbols.inc SHA256 8c2f6934b1bdf4c138aca7f7ce46135b543cc42f156da585ee721de676371519.

No final audit, toolkit/ROM edits, archive acceptance, publication, deletion or cleanup performed. All prior work and local assets retained. No toolkit defect found; persistent report unchanged. Overall workflow awaits final editorial acceptance.

## Final editorial acceptance

Supported audit passed all69 regions/258 units, fresh byte-identical rebuild and reading refresh. R002-L006 summary and dependent unit corrected after primary flag check; stale symbols comment corrected. See editorial-audit.md and ../analysis/final-editorial-handoff.md for hashes and retained limits. No deferred readability ranges; editorial_audit reviewed. No archive execution/publication/cleanup/deletion/toolkit edits.
