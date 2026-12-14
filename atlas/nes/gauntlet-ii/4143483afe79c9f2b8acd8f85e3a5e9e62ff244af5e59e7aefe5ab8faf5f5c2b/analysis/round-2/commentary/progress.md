# Round 1 commentary

Current-source readability complete. Read the entire original 5,554-line listing and reviewed all 465 scaffold entries: all 7,788 classified code bytes, 106,518 data bytes, 131,072 image bytes and 16,782 unknown bytes. Classified fragments are explained in connected mechanical groups; binary structures and every unknown boundary have source notes. All source/assets remain local.

Added descriptive entry/branch symbols, hardware register constants and established shared fields. Explanations cover music streams, CHR-backed stage decoding, map commands and adjacency, object lists/motion/collision, sprites, player input, camera/scrolling, PPU queue records, inline text/palettes, random arithmetic, cooperative tasks and interrupt/mapper timing. Separate tile and fixed-point uses of working coordinates are documented. Source naming preserves explicit zero-page/absolute instruction size and leaves unresolved targets numeric.

Two coherent source batches verified byte-identically. Latest fresh verification: input SHA256 4143483afe79c9f2b8acd8f85e3a5e9e62ff244af5e59e7aefe5ab8faf5f5c2b; source game.asm SHA256 b0c76b16a111f0852a024ebd080317fa41b6c8acf578827cd2c609cdff21aa1a. Refreshed reading-after.asm. Review inventory retains physical scaffold and bank execution views. Final editorial_audit remains pending as required for later acceptance.

No remaining classified-source readability ranges. Unresolved meanings and concrete redirect questions are in uncertainties.md. Whole-ROM classification is still incomplete (93.60%). No toolkit issues found; toolkit unchanged.
