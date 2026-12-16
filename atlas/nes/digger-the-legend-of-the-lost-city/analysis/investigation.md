# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.


# Round 1 disassembly evidence and decisions


## Round 1 disassembly completed; ROM incomplete

ROM classification: 15.45% (20254 / 131088 bytes classified; 110834 bytes unknown).

Exact formula: 100 * 20254 / 131088 = 15.450689613084%. Unique nonoverlapping internal structural bytes only; no baseline/raw export gaps counted. Code 17821; Data 2433 (including16 header bytes); Unknown 110834. 420 regions, all classified regions have evidence text; Static provenance is conservative and does not assert natural reachability. Generic data uses exact maximal uniform-run boundaries after neighbor/conflicting-code inspection; see [review](evidence/round-01/uniform-data-review.json). Bank prefixes and hardware vectors classified separately. No CHR ROM.

| Physical 8KiB PRG bank | Code | Data | Unknown |
|---:|---:|---:|---:|
| 0 | 3511 | 24 | 4657 |
| 1 | 2613 | 0 | 5579 |
| 2 | 1755 | 0 | 6437 |
| 3 | 878 | 293 | 7021 |
| 4 | 299 | 24 | 7869 |
| 5 | 132 | 104 | 7956 |
| 6 | 787 | 0 | 7405 |
| 7 | 0 | 214 | 7978 |
| 8 | 1780 | 24 | 6388 |
| 9 | 1258 | 217 | 6717 |
| 10 | 131 | 425 | 7636 |
| 11 | 782 | 580 | 6830 |
| 12 | 583 | 24 | 7585 |
| 13 | 469 | 0 | 7723 |
| 14 | 1091 | 0 | 7101 |
| 15 | 1752 | 488 | 5952 |

All remaining physical intervals are the exact complement of [internal state](state.json) and exported [current map](../maps/current.json); unknown gap emission remains lossless fallback.

Verification: map.validate passed; [pass-001-final report](pass-001-final-verification.json) confirms byte-identical ca65/ld65 rebuild. [Saved checkpoint map](../maps/pass-001-final.json), [source](../generated/pass-001-final/game.asm). Earlier [initial checkpoint](pass-001-initial-verification.json) preserved. Input SHA256 remains14603a1ec59f3ce277194056b7626a755c1c284d9358eb29903a98509331a4ba.

Execution is a separate metric: [summary](evidence/round-01/final-trace-summary.json) has8820 unique instruction storage identities,8836 contextual roots (includes RAM), aggregate_dropped0. Detail dropped7906002 with retained0 after capacity set0; aggregate coverage retained. Trace combines natural and artificial branches and restored frame clocks; it is not a single forward timeline. Actual ROM fetch roots were used with exact contexts, not RAM-origin attribution. Final875 previously unclassified fetched starts seeded bounded discovery; reviewed official instruction batch and added88 nonoverlapping groups. Discovery code lengths total differs from union gain because existing classifications were preserved.

Progression and outcomes: [scenarios](scenarios.json), [gameplay](gameplay.md), [leads](leads.json). Natural startup/title and selector1 normal play; initialized artificial selectors4 and7 with movement/jump; selector$81 bonus with goblets/movement. Selector8 black loader attempted and rejected as successful visit. Cave ordinal numbering/domain still uncertain. Ending/credits and special encounters deferred: missing actual completion/exit transition contract, not difficult manual play alone. Successful recipes and durable entry/bonus snapshots support follow-up. Ordinary gameplay repetition no longer needed for current startup batch; connected table/dispatch contracts need redirect investigation.

Lead outcomes: R01-PROGRESSION verified supported partial recipe; R01-RAM-TRAMPOLINE verified RAM switching mechanism, ROM-copy/source exact classification remains follow-up; R01-ENDING blocked on actual end transition; R01-DATA-CONSUMERS blocked on exact broader formats/extents. No preexisting ready leads were present. Stage8 unchanged retry not useful; investigate exit dispatch first.

Toolkit report: [toolkit-issues](toolkit-issues.md): no toolkit issues found. Initial request timeouts were bounded execution stops, not classified as defects; later requests used30s budget and completed. No toolkit changes. Disk29GiB free; scratch20KiB, evidence36MiB before final snapshot. No cited artifacts removed. Handoff [round-01-disassembly-handoff](round-01-disassembly-handoff.md). Next phase commentary, then redirect. This is an easy-gain phase handoff, not terminal exhaustion or full-ROM completion.

Final handoff checks: internal state equals portable export, evidence present in all420 regions, ROM unchanged; server closed cleanly. Final evidence55MiB, scratch40KiB, free29GiB. No further experiments pending in this phase.

Round1 redirect returned a combined ready structuralbatch without changing classification: see `analysis/round-01-redirect-handoff.md`, finalproposals/ledger, reviewed helper/dispatch contracts and six-fragment rejection review. Earlier failed/overbroad premises and gameplay attempts remain preserved with localized corrections.


## Round 2 disassembly — verified checkpoint, incomplete

phase=round2disassembly. ROM classification: 99.99% (131076 / 131088 bytes classified; 12 bytes unknown).

Unique Code41,742; Data89,334; Unknown12. Added23,921 Static Code +86,901 Static Data in575 regions; every existing classification/provenance preserved. Independent primary/contract review and corrected sound-mapping scope: `analysis/disassembly/round-02/review.md`; fresh decoder/control checks: `mechanical-review.json`; independently recomputed data extents: `data-review.json` in that directory. No observed/natural reachability inferred from static structure. Seven ready leads verified in one coherent batch; progression prior evidence reused, no unchanged gameplay replay.

Checkpoint `maps/pass-002-final.json`, generated `generated/pass-002-final`, report `analysis/pass-002-final-verification.json`: validation passed and byte_identical=true; ROM SHA256 14603a1ec59f3ce277194056b7626a755c1c284d9358eb29903a98509331a4ba; map SHA256 6fda4fa410d81497a9145f6ebf4357067070e25aa60640316393fa41e736354a. Internal state, current map and checkpoint are equal. ROM unchanged. Full exact counts and residuals: `analysis/disassembly/round-02/final-report.json`.

Header:16 Data bytes. Physical8KiB PRG banks (Code / Data / Unknown):

| Bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 7270 | 921 | 8191 | 1 |
| 1 | 6416 | 1770 | 8186 | 6 |
| 2 | 3919 | 4270 | 8189 | 3 |
| 3 | 1843 | 6349 | 8192 | 0 |
| 4 | 2333 | 5859 | 8192 | 0 |
| 5 | 206 | 7986 | 8192 | 0 |
| 6 | 1308 | 6884 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 6198 | 1994 | 8192 | 0 |
| 9 | 3095 | 5096 | 8191 | 1 |
| 10 | 131 | 8061 | 8192 | 0 |
| 11 | 2074 | 6118 | 8192 | 0 |
| 12 | 627 | 7565 | 8192 | 0 |
| 13 | 717 | 7474 | 8191 | 1 |
| 14 | 1833 | 6359 | 8192 | 0 |
| 15 | 3772 | 4420 | 8192 | 0 |

Residual physical half-open ranges: [5729,5730), [12737,12740), [13158,13161), [17069,17072), [74366,74367), [114130,114131). Code/data role remains ambiguous; no dead/unused inference. Current-source commentary must be regenerated/reviewed after preserving entire existing commentary; then redirect reviews the compact residual frontier. This is not terminal exhaustion. Existing documented uploaded-code view limitation remains in `analysis/toolkit-issues.md`; no new toolkit issues found, toolkit unchanged. A rejected Data execution-view request was corrected to no views (request/schema error, no mutation or toolkit defect). No archive/delete/publish/cleanup. See `analysis/round-02-disassembly-handoff.md`.


## Round 3 disassembly — verified checkpoint, incomplete

phase=round3disassembly. ROM classification: 99.99% (131079 / 131088 bytes classified; 9 bytes unknown).

Added exactly3 Static Code bytes, R02-RETURN-TWO-FAMILY verified. Unique Code41,745; Data89,334. All old regions/provenance and the entire commentary directory are unchanged. Independent review and ROM/decoder checks: analysis/disassembly/round-03/review.md, primary-checks.json, request-journal.jsonl. Ordinary stack contract and independently combined helper-family/handler/result-domain/parallel-classifier evidence support role; no actual or natural execution claim. No unchanged gameplay replay.

Fresh checkpoint maps/pass-003-final.json SHA256 c6dcce3ff5d7167d60c5d1d52ac626e7e1ab93cdef456326efd940e4b45bc9df; state/current/checkpoint equal. Validation and byte-identical rebuild passed, analysis/pass-003-final-verification.json. Input ROM unchanged. Header16 Data bytes. Per physical8KiB PRG bank:

| Bank | Code | Data | Classified | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 7270 | 921 | 8191 | 1 |
| 1 | 6416 | 1770 | 8186 | 6 |
| 2 | 3922 | 4270 | 8192 | 0 |
| 3 | 1843 | 6349 | 8192 | 0 |
| 4 | 2333 | 5859 | 8192 | 0 |
| 5 | 206 | 7986 | 8192 | 0 |
| 6 | 1308 | 6884 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 6198 | 1994 | 8192 | 0 |
| 9 | 3095 | 5096 | 8191 | 1 |
| 10 | 131 | 8061 | 8192 | 0 |
| 11 | 2074 | 6118 | 8192 | 0 |
| 12 | 627 | 7565 | 8192 | 0 |
| 13 | 717 | 7474 | 8191 | 1 |
| 14 | 1833 | 6359 | 8192 | 0 |
| 15 | 3772 | 4420 | 8192 | 0 |

Residuals [[5729, 5730], [12737, 12740], [13158, 13161], [74366, 74367], [114130, 114131]]. Code/data remains ambiguous; prior sound scoped rejections reused. No new promising connected continuation identified. Current-source commentary for the3byte addition and affected unknown prose is next; existing pass002 readability preserved, editorial audit pending. Existing uploaded-view limitation: analysis/toolkit-issues.md; no new toolkit issues found, toolkit unchanged. No archive/delete/cleanup/publish. Compact handoff analysis/round-03-disassembly-handoff.md.


## User-directed fallback exception, pass004

Only the exact remaining9bytes were manually designated generic Data, meaning unknown; no new structural proof or reachability claim. Prior ambiguity/rejections remain retained. Proven131079 plus Manual9, Unknown0; checkpoint pass-004-manual-fallback verifies byte-identical. Full authorization, ranges, counts and evidence: analysis/manual-fallback-disassembly-handoff.md. No repeated residual research.
