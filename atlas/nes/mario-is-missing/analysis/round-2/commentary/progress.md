# Round 2 commentary handoff

Completed current-source readability on verified pass-002. Preserved the [entire round 1 tree](../analysis/round-1/commentary/) before preparing the new baseline. The old map and state shared prefix 03d66486. The new frozen copies match the live map and state at SHA-256 4c633dd232dbd204c0f6a72129cf1c95d0e0b44afdaf8b6d12b2d5ea8fab473c.

Compared the generated listings and all scaffold identities, views and evidence. Only file $1D6AC changed role. Replaced its old uncertainty with [RoutePoseSpareReturn](source/game.asm#L12078) and reviewed the paired selectors and [frame setters](source/game.asm#L11967). Retained prior review elsewhere, updating dependent explanations and splitting supported substructures. Corrected unit CPU addresses to their actual starts within each region's effective bank view.

All 148 entries and 585 units in [review.json](review.json) are reviewed, with 499 code units and 86 other units. Checked contiguous physical coverage, source labels, summaries, effective code slots, all 13,075 instruction starts and mnemonic lengths against the ROM, and symbolic non-immediate address operands. The 29,723 code bytes and 232,432 other classified bytes leave [five documented unknown bytes](uncertainties.md). No readability ranges deferred. No new reachability claims or final editorial audit.

[Connected findings](../analysis/redirect/r01-tails/result.md) corrected the axis carry, palette loop, reward display and ending explanations. For all 42 [directory targets](source/game.asm#L4500), the first string starts ten bytes into the record. Each high-bit-terminated token sequence ends at the next string or record in physical order. The final string ends immediately before the tool columns at file $0F090. The city triples sum to the [password weights](source/game.asm#L17015).

Both edited builds passed. Final [verification](verification.json) returned byte_identical true, ROM SHA-256 0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f and source SHA-256 074efdcdd1e8244a687669046b6ed31750871b2d976883a0c06ff27f6b47aa19. Refreshed the [reading copy](reading-after.asm). Free space 24 GiB, scratch 11 MiB. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.

## Final editorial handoff

[Editorial acceptance](editorial-audit.md) covers all 148 regions and 585 units of pass-002. Corrected scene, tool, entry, facing and button names, the answer and logo branch labels and the mode-dependent exits. No readability ranges remain. [Five bytes](uncertainties.md) remain unclassified, with no new lead or map change.

Both verification and the [final audit](audit.json) rebuilt byte-for-byte against ROM SHA-256 0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f. Final source SHA-256 acfc2a713c665abfde0dd94b80fdb9d7883a029c444234bd1bcd9c89121310c5 supersedes the earlier handoff. Refreshed the [reading copy](reading-after.asm) and checked its body against the assembly. Free space 24 GiB, scratch 11 MiB. No new toolkit issues.
