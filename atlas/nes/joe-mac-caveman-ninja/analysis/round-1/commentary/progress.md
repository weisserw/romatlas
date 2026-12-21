# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001 source

Prepared once from the verified map and internal state. Reviewed all 749 physical spans including two unexplained bytes. The [inventory](review.json) records 287 code groups and 59 named structures across 894 unit fragments. Code fragments sum to 37330 bytes. No pending classified ranges. The final editorial audit remains pending.

[Assembly](source/game.asm) covers banked calls, mapper shadows, NMI and IRQ timing, frame logic, ranking and name screens, audio, stage dispatch, motion, contact checks, sprite drawing and data formats. For example CheckSkipName distinguishes the hidden commands, LoadBandRecords unpacks twelve-byte rows, and DecodeMotion crosses the fixed-bank boundary. Control-flow labels were derived from branch conditions and destination effects, with aliases for shared RAM. Interpretive names are provisional. See [remaining questions](uncertainties.md) and [input evidence](../analysis/scenarios.json). The local indexing and composition scripts describe this specific baseline only. Do not replay them over later edits.

[Verification](pass-001-verify.json) rebuilt byte-identically after editing and [reading copy](reading-after.asm) refreshed. No new map edits or lead IDs. No toolkit issues found.

## Final editorial acceptance · round 1

[Targeted review](editorial-audit.md) completed against the unchanged pass-001 map after the redirect rejection review. The first audit flagged four arithmetic labels that resembled addresses. Replaced these with names for the next figure, group movement, motion delay and power pose. [Final audit](audit.json) passed all 749 spans and 895 unit records, rebuilt byte-identically, and refreshed [reading-after.asm](reading-after.asm). No editorial ranges deferred. Two boundary bytes remain structurally unknown. No toolkit issues found.
