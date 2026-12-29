# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Redirect question • file $19595, page six, CPU $9585

ChooseRampReward tail-calls PlayCue at $9582 after choosing X=0..3. The next byte could encode RTS. All ten other classified RTS immediately following an absolute JMP have another static branch or vector entry in pass-001 (including $8F1A, $935C and $9B4F on this page). Compare shared carry/stack contracts, biased operands and the neighboring return/table boundaries before drawing any conclusion about this isolated byte. In particular the two loads in this routine use $9586 and $958A directly and cannot select the preceding byte. No change to structural classification.

## Semantic limits

The decoded presses, cue stream behavior, active roster logic and video packet formats follow their consumers. Names for poses and features describe the selected action or display context. Exact depicted tricks, individual background objects, the meaning of each condition bit and original author names remain uncertain. In particular the steering and ramp tables can be explained mechanically without assigning a named stunt to every transition.

The large SoundSequenceData, CourseAndSpriteData, CourseLayouts and TransferLists blocks have known directories, pointer consumers and byte formats. Their internal ownership boundaries and unreferenced tails remain approximate. See [pass-001 inspection](../analysis/pass1/inspection.txt) and the corresponding listing notes. SampleTail lies beyond the programmed sample span. The zeroes and fields around CartridgeTitle have no confirmed decoder. Routine names on isolated static paths describe their code without implying a natural caller.

## Redirect result • r1-9585

[The review](../analysis/redirect/r1-9585/review.md) found no additional caller, overlapping indexed access or independent evidence deciding the role of the isolated byte. Both score callers resume directly through PlayCue. The late Freestyle trace used an artificial setup. See the [editorial check](editorial-audit.md) for the resulting source updates.
