# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · redirect questions

- Physical 0x1C401, fixed $C3F1. See source/game.asm lines 10897–10915 and 13595. WaitFrame ends in a tail jump. RunSoundBank itself tails into SelectObjects, whose RTS already returns to the frame caller. Look for an independent entry to the isolated $60 in the fixed jump-slot and biased dispatch references, or a repeated tail-jump-plus-return layout with the same constraints. A plausible opcode by itself is inconclusive.
- Physical 0x1FE20, fixed $FE10. See source/game.asm lines 18148–18195 and 18424 onward. Compare the two readers using PoseBoxBase with page six mapped [12,13,14,15]. Enumerate valid pose directory entries against the four-byte tuple layout in ObjectLayoutData (line 10398). Check whether any supported header reaches $90, and compare the predicted BRK return with the next rectangle decode. A bound explains a skipped byte but cannot establish its original use alone.
- Stage and object names describe behavior. Several different scripts could represent the same visual actor. Scratch aliases are local to a computation, especially the object movement pairs and rectangle readers. Uniform gaps, sparse pattern tails and mixed layout, encounter and sound groups have incomplete internal partitions. The sound hold time's other uses and the meaning of several mode and trigger choices remain uncertain.
