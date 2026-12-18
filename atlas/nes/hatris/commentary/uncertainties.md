# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 — pass-001

The 27 isolated bytes remain structurally unknown, all equal to $60. Their offsets below include the 16-byte header. Each is preserved separately in [source](source/game.asm) and the review inventory. These questions are for redirect, with no proposed map change.

* After a return at 001EA, 0426A, 05B7C, 0816E, 085D2, 08A3D, 0A655, 0CB13, 0D145, 0DE80, 0EABE, 0F182 and 15E1C, compare repeated routines and explicit targets of neighboring exits. For instance, compare MenuMapByte, BoardSendScoreByte and SplashLicenseMap. Determine whether the extra byte belongs to a distinct caller or an alternate exit convention, including relocated copies that use the corresponding byte. Adjacent returns already targeted by branches are separate evidence.
* After a jump at 091DE, 0956E, 0C93B and 0DE6B, check whether any conditional path supplies a return context. The infinite credit animation and indirect event dispatch are different from a normal fallthrough. A jump bypass alone settles neither interpretation.
* At 0960A, 09667, 0A00E, 0AA1C, 0B0F1, 0DE2C, 0F134, 0F256, 0F29C and 0F2B8 compare consumer-sized data boundaries with surrounding variations. GamePeriods and NotePeriods provide a useful control. Check the secondary event terminator separately from the palette and OAM groups. Could a consistent structural convention distinguish an end byte, separate stub or general non-code separator without assuming execution?
* The menu null slot and overlapping play target remain unexplained. The resident chain uses these during the apparent credits setup. The earlier [presentation experiment](../analysis/investigation.md) bypassed setup, so it supplies no evidence for normal entry or the intended result. Inspect actual consumers of the secondary event list before ascribing a return to its terminator or the byte after the indirect jump.

The comments describe static behavior, including detached alternate paths. Page-local scratch symbols are aliases. Effects with no verified visual identity use their motion, record size or update pattern. Exact numeric meaning of some audio commands, boundaries within packed graphic and music resources, and the original purpose of small data fragments and return-only hooks remain uncertain. The normal menu route, assisted progression and playback limits are recorded in [gameplay](../analysis/gameplay.md) and [scenarios](../analysis/scenarios.json).

## Round 2 — pass-002

The [boundary review](../analysis/redirect/r1-boundaries/review.md) addresses all four earlier questions. None of the 27 bytes has an independent structural discriminator yet. At 09667 a natural drop copies the byte along with the following instruction into AwardBuffers. [Independent review](../analysis/investigation.md#round-2--pass-002-incomplete) retained the unknown. Preserve the copy even though the score comes from AwardValues. No visible use of the stray digits was established.

The assisted title diversion reached overlapping play instructions and, after shortening the loop, a menu jump to zero-filled RAM. The separate bypass ran both timeline mechanisms with incorrect graphics. The secondary scanner stops at $63 and tail-jumps to matched handlers. Neither the schedule nor the caller supplies a continuation into the disputed gaps. A natural entry or graphics setup remains unconfirmed. Reopen with independent evidence of a new path or storage convention.
