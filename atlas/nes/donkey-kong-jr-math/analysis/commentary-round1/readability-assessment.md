# Round 1 current-source readability assessment

Complete for currently classified source; whole-ROM classification remains incomplete. The original listing was read sequentially in full. Seven code intervals contain 6,587 emitted instructions totaling 13,413 bytes. This independently calculated source count is separate from the prior discovery-graph start-count claim.

Maintained source commentary/source/game.asm contains 360 routine/significant-block purpose and algorithm explanations, 1,034 symbolic control targets and 519 RAM/hardware/table/constant symbols. Every direct JSR target has an explanation. Branch names describe the enclosing operation and mechanical predicate, loop, return or resumed operation. No raw non-immediate numeric instruction operand remains. Immediate literals remain where their encoding or local role is clear; shared motion/button/queue/win constants name important encodings.

All 18 scaffold entries are reviewed with source locations and 360 code-unit records. Unknown intervals retain honest boundary/entry notes. Header, tables, display records, audio constants/sequences, vectors and CHR have consumer/format notes. No unread range, pending naming batch or commentary backlog remains. Final editorial audit remains pending for later acceptance.

Readable examples: reset/NMI rendering and deferred work; player state entry, fixed-point motion and fall thresholds; inclusive collision rectangles and packed sprite grids; software BCD carry/borrow and multiplication/division preconditions; Exercise operand/answer arrays, phase transitions and award conversion; independent audio cursors and effect-envelope stages.

Assessment corrected sprite dimensions to packed rows/columns (player composite four columns by two rows), QueueTilePattern to vertical literal columns, and dispatch base $BFFE's IRQ mirror/nonzero-selector behavior. B-action visible give-up interpretation stays tentative.

Fresh final verification passes byte-identical; commentary/verification.json source SHA-256 c2c596734ca3dc82b8d2b709efebf6503f0e2448780c61ec18d54e7efdccd725. reading-after.asm refreshed. Input/map/state hashes match frozen identities. All source/assets remain local. Semantic limits and redirect questions are in commentary/uncertainties.md. Existing NES-001 only; no new toolkit issue or blocker. About 29 GiB free; prior evidence retained, no cleanup.
