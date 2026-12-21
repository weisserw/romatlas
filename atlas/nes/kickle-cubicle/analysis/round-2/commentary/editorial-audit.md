# Final editorial review · pass 001

The [maintained assembly](source/game.asm) and [symbols](source/symbols.inc) cover the current map. Verified that baseline.json matches maps/current.json and phase1-state.json matches analysis/state.json. Reused the prior full-source review and the subsequent revision of 915 entries. Checked the whole inventory for gaps, agreement with physical intervals, positive unit lengths, status, source line references, stale branch templates and direct numeric address operands. [Check script](../analysis/round-1/editorial-check.py) runs from commentary. Source locations below use game.asm line numbers.

All 1,974 regions and 2,610 unit intervals partition 262,160 bytes. The classified source includes 30,629 instructions occupying 63,014 bytes, 67,800 ordinary data bytes, 270 text bytes and 131,072 pattern bytes. The other four bytes remain unknown. No pending classified-source review.

## Findings and repairs

- The byte at RAM $010E was mislabeled as a life count. Lines 37357–37386 show the interrupt worker choosing this limit or one, then decrementing before it converts each pending video pair. The tail advances two bytes before the counter is tested again. Five therefore permits four conversions. Renamed it VideoLimitPlusOne and corrected the scene, board and award-related descriptions. The earlier reference to fresh lives in the disassembly notes is not established by this RAM byte.
- Changed branch labels that treated equality with a variable as a test of the variable against zero. The input paths now distinguish button priority, and the queue and frame waits identify their actual release conditions. Checked the Select and forced-retirement paths at lines 87–105, the directional priority at 798–845 and the empty voice and sound queue comparisons.
- Used explicit field names for state writes after slot allocation. Rechecked relative slot selection, grid rounding, replacement code tests and facing reversal. Named the four-sprite OAM rotation and documented its use of the stack.
- Replaced raw synthetic return operands in DispatchObject, CallPageRoutine and CallBank with label-minus-one expressions. Read the matching dispatch and restoration paths and checked the MMC3 register aliases for both windows. Clarified how type 62 reads a vector from one bank and executes in another.
- Replaced the four repeated uncertainty notes with local boundary evidence at lines 1219, 6947, 18840 and 30444. JumpToStageReady is the trampoline formerly called SkipStageReturn. Preserved all four bytes and the historical redirect records. [Redirect review](../analysis/redirect/r01-tails/review.md) explains why a separate RTS and a separator remain plausible interpretations.

The [inventory](review.json) preserves the original scaffold. Source line numbers remain stable through these changes. The source uses common field roles where slots have multiple purposes. Unidentified effects and internal formats of mixed resource groups remain tentative. The [limitations](uncertainties.md) remain relevant. Editorial acceptance covers the current classified listing and explained gaps only.

## Acceptance

The configured commentary [audit](audit.json) passed with editorial_audit and byte_identical true, 1,974 reviewed regions and 2,610 reviewed units. It refreshed the [reading copy](reading-after.asm). The linked image matches SHA-256 3c01f1eb1d9adedabb1082b16bef9d987f629741a4146d5a7617d9aea8f391a0.
