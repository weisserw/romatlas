# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

See [D1 checks](../analysis/d1-report.md). No structural changes suggested outside the six existing unresolved $60 bytes. Source lines in [game.asm](source/game.asm) are 8050, 11060, 11382, 19802, 23094 and 24867, respectively in ascending physical order. The respective offsets in hex are 344ED, 355FF, 357C7, 3C19B, 3D75F and 3E80E. For redirect, check return-address construction and split tables for those targets, including target minus one. Compare the mask-pulse trap at HaltDescriptorError with the other arena setup traps, and the jump after EmitImpact with neighboring actor-loop exits. A redundant epilogue remains plausible. No fetch or direct entry was established.

Combat actors have separate behavior and motion banks. Motion words at $DB59 and $DB72 in PRG 26 are low and high columns of saved return addresses. Motion and behavior setup helpers take different byte orders. Where several actor mappings might apply, immediate words are left literal. The movement and attack names describe phase, timing or direction. Exact character identities, artistic intent, individual status bits, and links from every motion to a player input are uncertain. Reused scratch names are contextual. In particular the coordinate, rule argument and graphics fields overlap, and an apparent color lookup aliases scheduler code. The report visibly renders incompletely under the assisted shortcut. The score and second meter labels describe display use without assuming the exact scoring rules.

The data comments reuse the pass-001 bank inspection and refine it with direct lookup operands, split tables, selector strides and write destinations. Packed backgrounds, combat descriptors, actor images, room script pools, interface and presentation fragments still lack some internal record boundaries. CHR grouping is physical. No specific scene or animation is inferred solely from tile order.

## Editorial review after redirect 1

The [redirect investigation](../analysis/redirect/r1-returns/review.md) addressed the six questions above. Split words, stack continuations, neighboring exits and replay still cannot discriminate spare returns from boundary bytes. Each remains unknown. Source line numbers stayed fixed. The old helper label FacingTestTail now reads ContactReturnTail.

The earlier report failure describes the D1 shortcut. In [R1 assisted scenarios](../analysis/gameplay.md), advancing the epilogue normally from the assisted snapshot and entering the short ending in initialized presentation state both produced readable reports. The separate direct trial at $97A0 stalled on a sprite handshake. The two reports lead to room 106 and credits selectors $7F and $7E. Those paths establish credit screens, without demonstrating a full roll or natural completion. A transition to room 101 confirmed the conveyor press and dialogue. The final chamber script supplies that base room for a loss with a zero transition counter. This leaves the natural loss, escape and later progression unverified.

## Round 2 • pass-002

The six bytes above now have user-authorized Manual Data records at confidence zero. The [entry and consumer checks](../analysis/redirect/r1-returns/review.md) still leave their roles unresolved. Neither execution nor intentional separation is established. No new evidence changes the other limitations above.
