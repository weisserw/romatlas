# Round 1 commentary

Pass-001 reviewed across all 1,146 scaffold entries. See [progress](../../commentary/progress.md), [uncertainties](../../commentary/uncertainties.md) and [fresh verification](../../commentary/verification.json). Reading copy refreshed. Editorial acceptance pending. No toolkit issues found.

Redirect priority is the busy NMI at file 0x1E16E. It selects PRG 12 and 13 then calls $A003 at $E17B. Verify this as an entry into file 0x1A013–0x1A015 and follow the candidate jump to the audio tick. The remaining nine isolated bytes need the stack and alternate-entry checks in the prior handoff. Structural map unchanged.

Follow-up complete before redirect. All 369 classified direct-call targets have reviewed unit anchors. The remaining direct-call alias is BusyAudioEntry. Shared joins now use destination effects and control-flow names. Fresh verification still matches the ROM and the reading copy was refreshed.
