# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff

Reviewed all 1,182 pass-001 regions. The [source](source/game.asm) covers 35,545 code bytes across 832 distinct code units and 213,931 classified non-code bytes. Named structures and code units total 888 unique records. Split evidence regions share units. All 180 unknown spans (12,684 bytes) retain local uncertainty notes and their original classification. No pending classified ranges. This is current-source readability only. Final editorial review remains pending.

Replaced generated code labels and numeric branch destinations with bank-aware names. Shared fields and contextual aliases cover the actor arrays, motion, pad input, queue, audio channels, hardware and RAM overlays. Examples include [signed motion](source/game.asm#L16613), [match transitions](source/game.asm#L22210) and [mapped calls](source/game.asm#L25646). [Remaining questions](uncertainties.md) include selector bounds and inferred action meanings. The analysis helper edit1.py is specific to this frozen baseline and writes the entire source and inventory. Do not replay it on carried work.

Fresh commentary.py verify passed byte-identically. ROM SHA-256 d6fb9df984d89f4c9c41064f8fa0ce3f0dbb53a9961ceaba274129eb121e53a6 and game.asm SHA-256 1d48dbc8765f9343535cb90cfb9100567d6caa63d8121cb287498c2a28daf9de. commentary.py read refreshed [reading-after.asm](reading-after.asm). Region statuses, source line bounds, code unit coverage and code byte sum checked. No toolkit issues found.
