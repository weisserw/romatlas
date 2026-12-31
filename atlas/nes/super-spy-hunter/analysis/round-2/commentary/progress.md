# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Batch one • PRG01, 02, 03, 14 and 15 stage explanations and shared symbols added, byte-identical rebuild verified. Working notes keyed by bank and CPU view in work/main. Pending PRG04, 05, 06, 08, 10–13, data notes, branch refinements, uploads, inventory and reading verification. See uncertainties.md for a static call into PPU space.

## Round 1 • pass-001 readability complete

All current mapped source is reviewed. The 1,389 unchanged inventory intervals include 1,068 Code, 225 Data and 96 Unknown. The 2,200 review units include records split at provenance boundaries and the static RAM explanations. Assembly covers 15,386 mapped instructions. Physical classification stays at 30,723 code bytes plus 201,773 data bytes with 29,664 bytes unresolved. Unknown boundaries have notes, not new map claims. Final editorial acceptance is pending.

The second batch added stage, menu, audio and packet stream behavior. The third covered the actor passes, renderer and boss logic. All rebuilt identically. A subsequent scratch-name refinement exposed two conflicting alias definitions for layout and attribute cursors. Separate names restored fidelity. The final [verification](verification.json) passed against SHA-256 d3b9fa7664da5124b017ef4eb9c1f74504cb3243f66b5d1d24171e4f2bb1dc67. [Reading copy](reading-after.asm) refreshed and spot-checked. No audit run.

Representative [source](source/game.asm) locations use game.asm line numbers. Add two for the reading copy.

* 4091 and 5547 follow a stage layout through paired expansion, tile planes and collision nibble packing. Long unrolled output loops identify the covered columns.
* 8555 and 8618 follow priority claims, duration and stream tokens through split command vectors. 10393 and 10532 track the packet budget and a compressed run that can cross submissions.
* 17014 and 17637 show the stage-indexed boss words and the final opening wave. 21295 explains how the counted dispatcher replaces its stacked return.
* 22803 and 22900 follow R2 through buffered PPU reads, four pages of CPU writes, descending checksum and mismatch retry. PRG14 $d542 at line 22893 needs structural review.
* RAM views begin at 26708, 27147, 27465, 27885, 28315, 28765 and 29103. 28459 shows the title IRQ abandoning the fade loop by restoring its saved stack. 29240 and 29692 explain scoring, paddle tests and the winning return override.

[Uncertainties](uncertainties.md) records redirect questions, consumer evidence and limits. The structural caveats do not leave classified source pending. No new runtime scenarios or toolkit changes. NES-01 remains the one missing feature. Buildable source and all local helper notes in work/ are tied to this baseline. Carry edits by physical identity and affected dependencies when advancing the map.
