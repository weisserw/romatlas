# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### Round 1 structural questions for redirect

* Page 4 slots [8,9,14,15], file $121F7 (CPU $A1E7). The frozen map decodes RTI here. $A1DF loads Y with $80 then STY leaves Z clear, so BNE $A1A4 always skips it. The stage entry indexes $A1E7 with random & 3. Bytes 40 68 98 C0 form the four entry columns immediately before the headings at $A1EB. Check for independent entry edges and compare the six stages. Likely move this single byte to the following data region. Commentary preserves the frozen classification.
* Page 3 file $0E140 and page 5 file $1612F. Each isolated $60 follows a yield and loop back, before a task helper. Compare similar helpers, including first and fifth page countdown returns, for skip or return-address references. Neither loop falls through.
* Page 1 title selector reaches into a store operand on the apparent repeat branch. Check alternate decoding separately before treating it as working input.

C1 competing reading and exact limits. Original region-123 [$12010,$121F8) joins the code at $A1DF through the branch at $A1E5 and includes the apparent RTI. Region-124 starts at $121F8 and ends at $1225B. Splitting at $121F7 instead restores the four-column record, followed by the direction choices starting at $121FB. A separate interrupt epilogue would need a path arriving with stacked flags and PC. No branch or call target, retained instruction start, or independent local word reference was found. The only local little-endian match is the indexed load operand at CPU $A028. The fixed interrupt entry already restores registers and returns. Graph1 follows both branch edges by default, explaining the decode. Compare other stage entry tables and check computed jumps before revising the map.

Indexed bases inside code also appear at page 0 $A1CF, $A147, $A14C, page 3 $A28E, page 6 $B81F and fixed $E161, $E192 and $E2E9. These are biased by the nonzero pose, type, slot, spread ordinal or award index. In particular the split uses slots 4..7 and the spread starts at ordinal 1. Contrast C1, which explicitly admits index zero. No other overlap correction inferred.

The isolated bytes have local source notes at game.asm lines 3598 and 4481. C1 has its load at line 3872 and current decode at 4128. The selector fragment starts at 2199. Review addresses refer to source/game.asm, not offsets into the reading copy.

Names describe observed mechanics or static use. The mount, poster and shop interpretations fit contact types, equipment displays and the stage gate. Purchases, the later boss phases and the full credits sequence lack independent natural play confirmation. Names for actor paths describe movement and timing, not character identities. Scratch and actor fields can change meaning across types or jobs. In particular the shared attack work used for the final phase is a timer in other arenas. Mixed display, motion and sequence areas remain binary-backed. Their documented readers establish the main structures but not the purpose of every trailing field.
