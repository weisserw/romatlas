# Commentary progress

## Round 1 · pass-001

Prepared against the verified map and internal state. Preserved the frozen baseline and edited only the local assembly. All 670 scaffold regions have review text and source references in [review.json](review.json). The 590 code regions cover 25,050 bytes in 11,619 instructions, including the exact-byte unofficial load. The 75 classified non-code regions cover 106,031 bytes including the header. Five further regions explain seven unclassified bytes. No pending current-source ranges. Whole-ROM classification remains at 131,081 of 131,088. Final editorial audit is pending.

The review records 205 distinct code units and 75 non-code units. A unit can appear under multiple scaffold fragments. Its full physical offset and length travel with each record. Mapper page k places 8 KiB indices 2k and 2k+1 below the fixed pair 14 and 15. Fixed code leaves the lower pair unspecified. Data context records indicate window location without asserting execution. RAM names vary by scene, especially the sprite, reel, audio and vehicle work areas. The source uses absolute constants for banked table bases and splits local binary inclusions at the named operands. A table name establishes an access base and does not imply uniform use through the next split.

### Reading checks

Line references point to [source/game.asm](source/game.asm). The [reading copy](reading-after.asm) has two additional introductory lines.

- Lines 2114 and 3085 connect screen loading to cursor hit rectangles, course marks and the return to race initialization. Lines 6961 and 7114 trace code entry through the two sixteen-cell matches.
- Lines 1607, 3431–3510 and 13330–13380 connect prizes and the 075000 promotion credit to six-place decimal carry, pending debit and refund handling. The credit routine forces the last addend digit to zero.
- Lines 17845–18189 follow the class-specific page four stream search through clipping and row-major extraction. The column loop accounts for Y in its stride. Lines 4208, 4522, 4720, 11431 and 13800 continue through nametable splits, quadrant selection, payload staging and the interrupt's temporary stack.
- Lines 7459 and 7950 describe speed components, opposing impulses and camera rollback. Lines 15247–15410 cover the stripe edge and the overlapping alternate entry. Lines 15992, 16222 and 16267 trace route flags through heading selection into fractional movement.
- Lines 6124 and 9450 show the duration difference between the menu and racing drivers. Line 9539 details the unrolled signed period calculation. Lines 4180, 4798, 10336 and 18190 locate pattern pages, track grids, actor lists and fixed pointer arrays.

The edited batches and handoff rebuilt byte-identically. The final [verification](verification.json) records assembly SHA-256 146655e7ac289d2e7b0f7d1b252cbf03b76b2737c741bba49ad9bd6d113df491 and ROM SHA-256 1d5432402865cdd2e50718da8f9a338764d66d6c7b461df587297a9f4f132fa1. Refreshed reading-after.asm and checked the credit path, stripe overlap, note duration and object stride there. No final audit run.

See [uncertainties](uncertainties.md) for the remaining questions. Local authoring records and inspection scripts reside under [analysis/notes1](../analysis/notes1/). They assume this exact frozen baseline. Replaying the assembly writer would replace subsequent edits.
