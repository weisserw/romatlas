# Round 3 commentary • pass-003

Preserved [round 2](../analysis/round-2/commentary/progress.md) before preparing the new baseline. Map and state both changed from 088fe259 to c8131d37. Checked all 145 prior region records including execution views, local image, layout and generated source difference. Only physical $7708 changed classification. Reused the reviewed edits on matching ranges. Fixed PRG [0,1,2,3].

[Inventory](review.json) covers 65,552 bytes in 146 entries and 302 reviewed units. Checked physical containment and source labels for all units and coverage of direct call targets. All 7,319 instructions and all data covered. No deferred source ranges. Final editorial acceptance pending.

Compared [reading copies](reading-after.asm), checked long intervals between explanations and clarified intermediate decisions in [game.asm](source/game.asm). At 2895 and 2964 a three-byte step reaches a newer mat sample and the two tests return opposite carry conventions. At 5634 recovery restarts on a marker and saves the pose across frame and speed reset. At 5882 the follower skips the opening frames on retry and requests exit on loop six. At 8157 event selection bounds the name destination index. At 10118 the driver either sets contacts and returns or branches to DriveActive. The [manual exception](uncertainties.md) between them has a neutral local name. The sprite record fields at 11276 explain the apparent pointer. No new structural or execution evidence.

[Verification](verification.json) matched the original after the carry and again after the inline edits. Assembly SHA-256 fa61fa905f71fee2ec65666c7449ae63da5835276e302ddc2b479c0e2699af2f. ROM SHA-256 2e307c57beab3af575e9f94ff9cf047f63a796bbdf1f1bb7474717e79f8b10ba. Reading copy refreshed.

## Final acceptance • pass-003

[Editorial review](editorial-audit.md) complete. [Strict audit](audit.json) and [fresh verification](verification.json) passed for the assembly hash above. All 146 entries and 302 units reviewed. Confirmed the refreshed reading copy matches current source. No pending work.
