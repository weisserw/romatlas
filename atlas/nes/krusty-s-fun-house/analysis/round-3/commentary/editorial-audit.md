# Final commentary acceptance · pass-003

The [round 3 redirect](../analysis/redirect/r3/handoff.md) closed with four unknown bytes. The map, state and frozen copies match pass-003. Retained prior reviews across all 1,377 regions. No readability work remains pending.

Checked symbol definitions including numeric suffixes. Numbers identify mapper registers, scenes, rooms, positions in unrolled column transfers and tile groups. No address-derived names found. Direct numeric memory operands are BIT encodings with alternate instruction entries explained beside them. Checked all 949 unit names against their source lines and examined brief or missing explanations around longer units. Simple exits and shared branches retain short names.

In [game.asm](source/game.asm), corrected the camera comparison at 5140. Comparing against zero leaves carry set, so no fractional borrow occurs. Clarified the marker probes at 2327, patrol reversal at 6390, high-bit marker indexing at 9850, fall distance at 10435, audio bank restoration at 18067 and the nine-slot attribute copy and table crossing at 21937–21955. Existing line numbers remain stable.

The first audit attempts identified paths relative to the wrong directory and code fragments lacking local unit records. Made locations relative to source/ and matched each of 569 fragments to its unique enclosing reviewed range. Each continuation records the parent offset, its own physical span and both source locations. The [audit](audit.json) therefore counts 1,518 records covering 949 distinct units. The [verified rebuild](verification.json) matches all 393,232 bytes. Audit refreshed [reading-after.asm](reading-after.asm).

Classification remains at 393,228 bytes. Checked notes for all four unresolved $60 boundaries and the isolated $64 with no known reader. [Uncertainties](uncertainties.md) also cover room fields, rule identities and sound effects. No new structural evidence or classification changes.
