# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001 complete for current-source readability

Prepared once from the verified checkpoint. All 502 scaffold entries reviewed, with 786 physical unit records including splits at trace boundaries. No classified ranges deferred. Reviewed the instructions by entry and control flow using the pass-001 effective units, inline dispatches, static contracts and saved gameplay record. Added 484 routine and shared entry explanations, 1,403 branch labels and 732 constant, hardware and RAM definitions. Trace provenance remains in the source and frozen map. Scratch and phase-specific aliases can refer to the same byte.

Examples in source/game.asm include RasterizeCell at 1106, VerticalBlank at 12143, DispatchInline at 13252, UploadStream at 13443 and LookupTerrain at 19533. Inline dispatch and voice directories use named words. The data inventory distinguishes known internal fields from packed material with uncertain boundaries. Associated editing notes and local working scripts in ../analysis/com1 are tied to this baseline only. Preserve the maintained assembly for future changes.

See uncertainties.md for limitations and links to the five open questions. Byte-identical verify passed after the edits, then read refreshed reading-after.asm. See verification.json for source and ROM hashes. Editorial acceptance remains pending.
