# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round one review in progress. Read switchable selections 0–14 and fixed 15 using analysis/cview.py, preserving all CPU aliases. Routine annotations in analysis/cnotes and field vocabulary in analysis/cram. Pending application and testing across file [0,262160), including data and branches. Prepared baseline byte-identical.

## Round 1, pass-001 current-source review complete

All 384 scaffold regions reviewed across the header and physical PRG banks 0–31, with 1,027 units including the four secondary icon entries into BIT operands. Coverage is 48,875 code bytes, 204,453 data bytes, 8,827 text bytes and five explained unknown bytes. No deferred classified ranges. The structural map is unchanged and final editorial audit remains pending.

The reviewed source in source/game.asm names the RAM fields, screen and controller constants, banked call and jump targets, table bases and shared operations. The lower window review covers scene actors, stock comparisons, combat, markers, sound patterns, strategy, messages and controls. Fixed window review covers the main loop, NMI, transfers, presentation and mapper paths. Examples include the shot line's early stack exit, the staged save commit, the two-level IconActions lookup, separate MapPatternsFirst and ShopPatternsFirst CPU views, and DrawFirstArcUpperLeft shared between quadrant selection and sprite iteration.

The local index in analysis/cnotes, analysis/cdata, analysis/cram, analysis/cgraphics, analysis/ctables and analysis/cbranches belongs to this exact baseline. The editing helper analysis/cbuild.py was for initial annotation only and will overwrite edits if rerun. Continue from the reviewed source. The manifest hashes match the current state and map. A fresh commentary verify passed byte-identically for ROM SHA-256 47abb8701c71c833439280b220b2a98711cdee5400ec28eb58c7bb020ea87fe1. See round-1-verification.json. The read command refreshed reading-after.asm. Region and unit locations checked against the resulting source.

Redirect should recheck the five isolated bytes listed in uncertainties.md. No formal leads were issued. The table and RAM interpretations remain static where there is no sampled execution. No new toolkit findings.
