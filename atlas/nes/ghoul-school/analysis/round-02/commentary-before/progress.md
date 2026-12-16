# Round01 commentary

Frozen input: maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json. First commentary baseline; no prior review credit was discarded. Structural state/map remain unchanged.

Read all 6169 accepted instructions (13450 code bytes), 57 accepted data regions (36039 bytes), the 131072-byte CHR region and all 150 unknown gaps. Established 311 named routine/block units with source explanations, hardware/RAM/field aliases, consumer-role table aliases and bank-resolved symbolic transfers. Consolidated contiguous generated instruction scaffolding into readable assembly islands, preserving explicit operand widths and every byte. Generic uniform data retains honest role limits; all unknown gaps retain local ambiguity notes.

Current-source readability complete; no remaining classified-source backlog. Fresh verification passed ok=true, byte_identical=true with original ROM identity; verification.json matches final source SHA256 8d670e949391d29780abad65923e532ee3f3309906d93ab96bb80c9e5b9285e4. reading-after.asm refreshed after final edits. Next frontier is redirect, as recorded in ../analysis/handoffs/round01-commentary.md. No structural edits, final editorial audit, archive or publication.

Mechanical interpretation covers sprite/OAM grids and clipping, actor fixed-point movement and terrain contact, parent-relative equipment and command streams, room transitions/layout streaming, NMI/PPU queues/raster split, HUD text/meters, music/SFX, scene scripts, inventory and artificial celebration. Game-specific actor identities and complete table extents remain uncertain, with nearby source explanations. See uncertainties.md and analysis/handoffs/round01-commentary.md for final assessment.
