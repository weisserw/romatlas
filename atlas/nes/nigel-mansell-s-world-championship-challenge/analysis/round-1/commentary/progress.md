# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001

The preparation note above is historical. Reviewed the full 703-entry inventory including 587 code slices, 52 data/image entries and 64 unresolved ranges. [Review inventory](review.json) records 341 distinct named units, split at physical provenance boundaries. The buildable [listing](source/game.asm) uses [roles](source/roles.inc) for hardware, RAM, scene values, controls and indexed reads. [Reading copy](reading-after.asm) refreshed. The manual routine notes, input tables and formatting helper under ../analysis are pass-001 records only. Future rounds should carry source by physical identity and dependencies, preserving subsequent edits.

Reviewed the 13,218 instructions across 30,076 code bytes, including conditional reset copies, dispatch and shared overlay writers. The 209,788 data bytes retain local binary inclusions with structure notes. The 22,296 unknown bytes keep boundary notes and original status. Some variable names describe a single observed use of shared scratch, and format and intent beyond known accesses remain uncertain. See [questions](uncertainties.md). No current classified ranges deferred. Final editorial acceptance remains pending.

Fresh commentary.py verify returned ok and byte_identical with ROM SHA-256 d56ba1bab603231f55694825934e1ec88feeed3718d9c396a8779107f3529ae5, game.asm SHA-256 a4d47f48070318b080c781b5e046bc841a45e2af9020e189751e56290cce716f and roles.inc SHA-256 147baa3440cbcbfe213068857663e00caed2e497fe87119cf4189695acb80651. commentary.py read succeeded. Frozen map and state compare equal to workspace copies. No toolkit issues found.
