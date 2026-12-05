# Round003 disassembly phase complete — ROM incomplete

ROM classification: 99.50% (260843 / 262160 bytes classified; 1317 bytes unknown).

Accepted **76136 new bytes** (Code12190/Data63946),248 disjoint claims,all Static. Existing classifications unchanged. Exact counts/kinds/provenance/per8KiB metrics: [metrics](../round-003/metrics.json); exact1317-byte unknown complement: [ledger](../round-003/unknown-ledger.json). Header16 included separately from PRG table. Final state/current SHA `48cc703014669234c66fea3aec4ae4607f3bbafb6e1cea4cf332516934f8e208`. Input unchanged.

Checkpoint **pass-003-disassembly-verified** validates and rebuilds byte-identically: [verification](../pass-003-disassembly-verified-verification.json). The earlier checkpoint pass-003-disassembly-final captured the unchanged input after an application-schema error (required region.id missing); it is preserved historical evidence and is **not** the final output. No partial annotation reached disk on that error; corrected driver used id0 and applied all248 claims. This is operator script correction, not a toolkit finding.

Independent review: [claim review](../round-003/claim-review.json), [checks](../round-003/independent-checks.json), review.py, fresh-code.json and application-log.json. Fresh configured decoder checked exact boundaries for all105 Code claims.143 Data claims have no overlap with current/historical primary decoded instructions. Generic bitmap/text/record residuals reviewed using saved primary bytes, typed references/consumers, independently bounded neighboring regions and visual tile/glyph patterns. No unproved full semantic grouping, fill role or natural selection asserted.

Bank contracts independently reviewed against immutable bytes: FFBE bank1 writes00, enters bank0FFC3->A8F5->972B, then writes01 and returns at bank1FFCB. Literal10/00 writes select effective bank0. Selector17 indexed stores exclude17: bank1X3..0 writes19..1C; bank0 six-by-six matrix X0..35 writes4D..70. Three copied RAM templates preserve normal balanced stack and contain no mapper writes; installer/operand-only patches remain the entry contract. Shared20-byte veneers have identical bytes and a parameterized A/X/Y structural contract; no claim arbitrary destination returns. Remaining unparameterized JSR8000 inside old FFD0 copies does not justify unknown continuations. Graphics INC-high/BNE fallthrough pruning is conditional on established finite source/count bounds excluding high-byte wrap, not a general CPU assumption.

Re-read table bytes independently:111 bank6 row pointers/34 terminated row records end84CD NMI;8 bank7 world-object lists endA059 nextcode;43 animation words end8723 initializer;13 nametable sources terminateFF and fixedCC82+12*19 endsCD66 routine. Reviewed dynamic058F constructor count24/source86CD/PPU fields and alternate fixedEDC6/count31. Reviewed26 compatible audio handlers and command/lookup/pointer domains, generic sequencer container, award-screen constructor and bounded message/tile/attribute blocks. Specific layouts are asserted only under their consumer/count/end contracts. Generic surrounding non-code remains generic.

Lead outcomes: R001-L08 verified for this connected76136-byte batch's14547-byte contribution (bank-return graph, copied veneers, award/row/world-object structures);R001-L09 verified86-byte dynamic source-word extent;R002-L15 verified18404-byte audio/nametable batch;R002-L16 verified43099-byte non-code residual batch. R001-L12 mode6 suffixes are covered by existing+accepted Data without proving natural mode6 selection. Exact lead histories appended in leads.json; prior reviews retained. The1317-byte residuals are mixed boundaries/reserved entries/prefixes/suffixes outside the established contracts, not automatically Data. Later redirect may investigate these localized uncertainties; no terminal exhaustion assessment made.

Gameplay reused successful saved representative menus/trivia/half-time/endround,physical minigame,course RUN/timeout,credits/prize and obstacle0approach/transfer/climb (state1->2->3,Y192->187,pose27->28). These artificial progression recipes and actual fetch contexts remain in scenarios.json and prior redirect artifacts. No obstacle clear,naturally earned prize or full hardware/game compatibility asserted. No repeated startup or new runtime scenario was needed for this static batch.

Next coordinator phase: full current-source commentary, then redirect against this exact residual ledger. Prior commentary source/history preserved; newly generated source readability is a separate pending gate. No editorial/final audit,archive,cleanup,publication or toolkit edits. No live handle. Disk28GiB free,scratch64KiB. [Toolkit issues](../toolkit-issues.md): one existing confirmed NES-001 documentation/API input-schema bug,zero new suspected bugs/missing features,no blockers;buttons-array workaround.

| PRG 8KiB bank | Code | Non-code | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 7732 | 308 | 8040 | 152 |
| 1 | 6617 | 1403 | 8020 | 172 |
| 2 | 5541 | 2430 | 7971 | 221 |
| 3 | 138 | 8011 | 8149 | 43 |
| 4 | 1369 | 6798 | 8167 | 25 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 70 | 8088 | 8158 | 34 |
| 8 | 238 | 7954 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 56 | 8098 | 8154 | 38 |
| 12 | 209 | 7983 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 56 | 8119 | 8175 | 17 |
| 16 | 378 | 7814 | 8192 | 0 |
| 17 | 0 | 8192 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 56 | 8120 | 8176 | 16 |
| 20 | 1507 | 6685 | 8192 | 0 |
| 21 | 158 | 8034 | 8192 | 0 |
| 22 | 439 | 7753 | 8192 | 0 |
| 23 | 42 | 8101 | 8143 | 49 |
| 24 | 1615 | 6570 | 8185 | 7 |
| 25 | 7973 | 0 | 7973 | 219 |
| 26 | 722 | 7456 | 8178 | 14 |
| 27 | 31 | 8103 | 8134 | 58 |
| 28 | 3428 | 4687 | 8115 | 77 |
| 29 | 3992 | 4074 | 8066 | 126 |
| 30 | 0 | 8192 | 8192 | 0 |
| 31 | 41 | 8102 | 8143 | 49 |
