# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • completed current-source commentary on pass-001

Prepared once from the verified state. Reviewed the complete 131,088-byte scaffold, including 41,979 code bytes (18,946 instructions), the header and 89,093 other bytes. All 1,234 regions have source references and summaries. The 1,885 unit records include fragments where the structural inventory splits one routine across boundaries. No ranges deferred. Editorial acceptance remains pending.

The buildable [listing](source/game.asm) has 3,129 labels including branch targets, operating-window interfaces, dispatch handlers and data entries. [Definitions](source/definitions.inc) distinguish hardware, scratch, seven-track sound, 24-slot actor fields, menu overlays and indexed tables. Reviewed compact instruction listings and branch destinations against the physical predecessor graph, then checked the resulting source for aliases, special modes and unconverted references. Window names denote 16 KiB selections, with effective 8 KiB pages in the inventory. Inline calls and RTS dispatches now expose their actual targets. The original local image supplies large binary ranges.

Examples include QueueLayoutPage, InstallCue, ValidatePassword, LabyrinthRecords, UpdateActors, ReadPacketMode and UpdateScene. Walking all 576 room records confirmed the separate mask array. Checked all high-bit inline PPU commands. The two $C7 records write four tiles at $273C with their attribute at $27F7 preserved. The two $83 records are three-byte vertical writes. Remaining interpretation limits are in [uncertainties](uncertainties.md). No incoming or newly proposed structural leads.

The configured toolkit's [final verification](../analysis/c1/handoff-verification.json) rebuilt byte-identically with SHA-256 5dd3fc3140066c3574b69557d3ebfe08fb0d110eaf8e309634ab1398eb0857b7. The [reading copy](reading-after.asm) was [refreshed](../analysis/c1/handoff-reading.json). Intermediate analysis files under analysis/c1 are local historical work, including one-use transformations. They are not commands to regenerate a maintained source tree. Final editorial audit was reserved for acceptance.

## Final editorial acceptance • pass-001

[Editorial review](editorial-audit.md) completed across all 1,234 scaffold regions and 1,990 reviewed unit records. No deferred range. The 3,234 labels include stream IDs tied to the bank directories. Corrected offscreen flag behavior and documented the mixed glyph directory, raw composite planes, decoded extents and exceptional sprite pointers. Remaining uncertainties concern graphic identity, selector use and ordinary reachability. No change to the map or frozen baseline.

The [final audit](audit.json) passed, rebuilt byte-identically with SHA-256 5dd3fc3140066c3574b69557d3ebfe08fb0d110eaf8e309634ab1398eb0857b7 and refreshed the [reading copy](reading-after.asm).
