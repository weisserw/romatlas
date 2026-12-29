# Editorial audit

Verdict: accepted, with the limits below. Baseline maps/pass-007.json. The commented source assembles to the original ROM
(commentary/verification.json).

## Scope
- 8,074 regions and 4,367 routine units; 6,752 global and 3,000 local labels.
- Names, comments, tables, generated summaries, commentary/uncertainties.md and commentary/progress.md.
- The classification of bytes was not part of this audit and was not changed.

## Method
1. Rounds 1 and 2 wrote the commentary. An independent reader then sampled 78 items and found 17 wrong (22%).
2. Round 3 read all 5,709 hand-written names and notes again beside the code and corrected about 308. It also corrected faults
   in the generator. An independent reader then sampled 129 items and found 5 wrong (3.9%). Both sampled sprite meanings were wrong,
   and one step count was wrong.
3. Round 4 corrected those five and their siblings, and then checked the two weak classes in full:
   - Sprites: all 31 sprite sets, about 560 frames, were drawn and compared with their names and descriptions. About 18 groups were
     wrong and are corrected. Unclear pictures are now described by shape only.
   - Counts: 164 comments with counts were read against the code. One more was wrong; six were made more exact.
4. The 486 regions whose text or boundary changed since round 3 were read again. The other 7,588 have unchanged text and keep
   their earlier review.
5. Checks by program: no label without a descriptive name, no name in a comment that no longer exists, no code run of eight or more
   instructions without a note, no old checkpoint names and no remarks about missing tests left in the source.

## Error rate now
There is no independent sample after round 4. A self-check of 50 items (seed 40417) found none wrong, but the same worker made the
changes. The last independent figure is 3.9%, measured before the corrections of round 4. Single errors must still be expected.

## Limits
- Most comments come from reading the code. Only part of the game was run: 53.6% of the code bytes were executed, and many of those only
  after changing RAM. Comments on the other code are static.
- Code without a caller is described by what it does. No caller was found, but indirect use cannot be excluded.
- Tables without a reader are described by their shape. 447 data bytes have no known reader (L014).
- Eight single RTS bytes are code by inference only.
- Many short units and most data blocks have a summary made by a script from the instructions, the reader or the values. These
  summaries were checked by class and by sample, not one by one.
- Sprite meanings are a reading of small pictures. 95 tile grids and many background pictures have only size and palette.
- Continue screen: no route was found, by reading and one played route. It is not proven unreachable.
- Open questions are listed in commentary/uncertainties.md.

This audit does not claim that the game was played through or that it works on all hardware.
