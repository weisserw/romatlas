# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 questions for redirect

The [exact 59 gaps](../analysis/r1-unknown.json) remain structurally unknown. Each has an individual boundary note in [game.asm](source/game.asm). The following checks look especially useful.

* At fixed $FB29, [DispatchRowWidth](source/game.asm#L16341) uses the parallel return tables at file $1FB42 and $1FB62 with one-based width. Add one to each little-endian return value. Widths 21 through 29 should extend the unrolled suffix back into file [$1FB82,$1FBB8), with the largest entries converging on CPU $FB72. Check each six-byte cell against the same source pointer, Y and PPU write contract. [UploadRectangle](source/game.asm#L16274) clips descriptor width by remaining columns. Pair four at $87D8 holds the descriptor table. Static suffix contracts and actual width selection are separate questions.
* Pair three [token dispatch](source/game.asm#L4054) uses $8D96 and a per-actor cursor. For file [$E204,$E930) and [$E937,$EA76), distinguish action triples, behavior routines and stream operands. Token $17 calls a CPU word and preserves Y. Token $15 stores a single return, $0B saves a target and counter, $18 yields after one operand, $26 retries at its own byte if busy. Use the named forty-entry table and inspect boundaries at each continuation. Treat $21 and $23 carefully. [The read](source/game.asm#L4615) writes both operands into the low byte and the following write handler attempts stores through the stream pointer. Their purpose and normal selection remain open.
* File [$1ECC5,$1ECC9) supplies two pairs of horizontal thresholds to fixed $EC66 via facing plus one. Check both reads and the transition to the apparent delay. Compare the remaining copied material with pair three and keep absolute lower calls distinct.
* Pair five $84B3 enters $8139 [inside steering](source/game.asm#L7412), whereas the corresponding address in pair one starts three effects. Confirm live pair, incoming carry, accumulator and scratch if tracing the zero-health surface $87 path. The source labels the actual target in pair five. No claim about design intent.
* The mode directory includes lower-window addresses for modes seven and eight in pair six. Existing evidence favors screen data there. Seek a valid selector and effective pair before changing those boundaries. The $C105 return-like byte also appears as mode zero's target.

Precise track, resource, animation and terrain subranges remain uncertain inside documented data groups. Asset naming reflects mechanical use, with no claim about the original names. Structural proposals belong to redirect. No map or state was edited in commentary.
