# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001

Current-source review complete. I read compact instruction listings in PRG pairs 0, 5, 7, 11, 13, 14 and fixed banks 30 and 31. The source has 15,035 instructions and retains local binary spans for graphics, tables, samples, text and unknown bytes. Review covers all 1,032 physical regions including ten explained unknowns. The 1,703 unit records include continuations split by the existing map. Editorial acceptance remains pending.

[Source](source/game.asm) and [symbols](source/operands.inc) share names for caller and callee, including mode-specific aliases. For example, the object script columns store speed for primary flight and pointers for main actors. In the [reading copy](reading-after.asm) I checked the following paths against the instruction listing. Line references below use game.asm.

* 2054–2136 follows the exact menu chord window through edge masks, mismatch tally and the two exits. 3686–4032 follows voice records through event dispatch and pitch updates. The negative path computes magnitude and propagates borrow.
* 4466–4981 follows the split spawn directory, five-byte scan, visibility and quota tests, placement and property initialization. 5352–5437 and 7622 onward connect frame interval, commands and backward loop markers to signed actor displacement. See also 12142 for point tests and 13035–13501 for flight speed, steering and transition phases.
* 16699–16876 covers input pair selection, the ten-byte sample header, two widths of low-first packed steps and slice exhaustion. 17010–17267 contrasts PPU writes, staged eight-byte bursts and source-relative RAM expansion. The referrer subtracts distance from the address of the encoded distance.
* 18348–18696 connects kind properties to counted sprite pieces, mirroring, wrap clipping and DMA pages. 21116 and 22705–22821 explain strip construction and quadrant masks. 23271 and 23664 show where NMI drains those buffers.

Final local commentary.py verify succeeded with byte_identical true for 524,304 bytes and input SHA-256 38c21b125c7119ffa841e76151d834a50f5ff78e0246c199c9eb92b85e42e36b. See [verification](verification.json). The read command refreshed reading-after.asm. No editorial audit was run. No classified ranges remain deferred. [Uncertainties](uncertainties.md) and the [handoff](../analysis/handoffs/round1-commentary.md) cover the limits and redirect questions.
