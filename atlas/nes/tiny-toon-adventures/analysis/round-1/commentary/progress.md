# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round one, pass-001. Working set in analysis/commentary-1. First traversal covers player and UI, late stage scripts, sprite building and fixed engine through interrupts. Source integration pending across the full image. Remaining detailed code inspection $0F614–$18D62. No editorial audit.

Traversal and integration now cover the entire source. Initial coherent build matched byte-for-byte, reading copy examined. Integrated additional local notes for remaining dispatch handlers, motion, terrain, arithmetic and control paths. Completing naming and comment corrections for shared continuations, aliased fields and indexed data. Draft review under analysis/commentary-1 pending final verify and read.

## Round 1 completed for pass-001

Reviewed all 741 physical regions and 2,447 units in [review.json](review.json), including the undecided boundary. Names and comments cover the classified code and data through CHR. The [source](source/game.asm) rebuilt byte-identically in [verification](verification.json), and the [reading copy](reading-after.asm) was refreshed and sampled after the last changes. The input and pass-001 map digests are unchanged.

Representative game.asm locations for inspection

- 5028 and 6045 trace swim pose selection and results timing. At 6985 row bit one passes through carry to choose which cached palette nibble survives before queuing eight attribute bytes.
- 7437 and 7486 distinguish score and destination offsets and convert two packed digits per byte through the font pointer.
- 20596 combines signed motion contributions. At 23926 the orbit routine handles cardinal directions separately before folding intermediate angles.
- 33606 and 34098 cover voice processing and note timing. At 35975 inline dispatch consumes its own return address, including the high-byte fetch when Y wraps.
- 39297 and 39937 connect layout decoding to tile updates. At 42108 the interrupt guard protects the frame update and video transfer.

No classified range remains deferred. See [uncertainties](uncertainties.md) for the single unknown byte, shared storage and the best-score wrapper. Runtime reachability, full classification and final editorial acceptance remain separate. No audit performed.

## Final editorial acceptance after redirect 1

The [targeted checks](editorial-audit.md) corrected reader attributions, table formats, biased references and the position-cycle bounds without changing line numbers. The [audit](audit.json) passed for all 741 regions and 2,447 units, rebuilt the ROM byte-identically and refreshed [reading-after.asm](reading-after.asm). No readability work deferred. The unresolved physical $0B847 remains unchanged.
