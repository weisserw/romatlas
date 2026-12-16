# Disassembly progress

Round 001 in progress. Input SHA-256 unchanged. Baseline established and byte-identical: analysis/baseline-verification.json. NROM mapper 0, effective PRG slots [0,1,2,3], 40,976 physical bytes.

Validated vectors NMI $A749 and reset/IRQ $A52D. Static vector graph contains 8,146 candidate instructions and three unresolved indirect dispatches; candidate pagination/review underway. Initial all-event 180-frame startup timed out after a bounded 30-second budget; subsequent captures use instruction-only tracing and 20-frame chunks. This is an operational bound, not evidence of a toolkit defect.

Observed title identifies Dig Dug II, Namco/Bandai 1989. Scrolling title means an early Start press is ineffective; gameplay routes are being adjusted. Durable phase artifacts: analysis/disassembly-round-001/. Classification counts will be saved with the verified pass checkpoint.

First reviewed structural batch saved in analysis/state.json and maps/current.json: 25714 classified bytes, 15262 unknown. Static code 17,500; CHR image 8,192; header/vectors 22. Vector graph review found only official instructions and zero overlaps. Three indirect fronts include reset vector reboot, input nibble dispatcher and audio command dispatcher. Broad progression work continues from saved level-select snapshot.

Structural batch expanded: 17,984 Code + 14,800 Data + 8,192 Image = 40,976 physical bytes, zero structural gaps. All 79 regions have evidence; data review inspected direct consumers and conflicts, preserving generic fallback where exact format is unresolved. Two 72-entry pointer domains and 106-byte terrain records are independently bounded. Static input handlers, debug configuration/display pair and audio handlers have structural contracts; natural reachability remains unresolved where unobserved.

Verified checkpoint `pass-001`: `analysis/pass-001-verification.json`, `maps/pass-001.json`, `generated/pass-001/`; map validation and byte-identical rebuilding passed. Whole task remains incomplete pending full source commentary/editorial audit and final runtime cross-check. Representative runtime routes continue; READY-screen visits are not yet counted as active gameplay. Disk checked: 29 GiB free, phase artifacts 30 MiB, scratch 4 KiB.

## Round 001 final

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

| Physical bank | Code | Data | Image | Unknown |
| --- | ---: | ---: | ---: | ---: |
| iNES header | 0 | 16 | 0 | 0 |
| PRG 0 ($0010–$2010) | 0 | 8192 | 0 | 0 |
| PRG 1 ($2010–$4010) | 3795 | 4397 | 0 | 0 |
| PRG 2 ($4010–$6010) | 7827 | 365 | 0 | 0 |
| PRG 3 ($6010–$8010) | 6362 | 1830 | 0 | 0 |
| CHR 0 ($8010–$A010) | 0 | 0 | 8192 | 0 |
| Total | 17984 | 14800 | 8192 | 0 |

79/79 structural annotations have evidence. Provenance is Static for structural inference; this does not claim every code branch was observed. Runtime final aggregate union: 2,460 unique ROM instruction starts (separate from byte classification), zero fetch starts outside classified code, zero aggregate drops. Detail buffer capacity was zero intentionally. Active rounds 1/15/40/72 are visually confirmed; all 128 expanded terrain cells match selected physical records. Round 72 clear returns to Round 1 READY with difficulty flag $05F5=$10; no credits observed on this route. See analysis/scenarios.json and analysis/disassembly-round-001/runtime-verification.json.

Lead outcomes D001–D006 verified; no actionable structural residual. Unresolved semantics: precise individual data formats, natural caller of debug configuration/display, every input/audio selector's natural use. Do not reinterpret these as structural unknowns or claim unreachable/dead code. Death/game-over/two-player permutations deferred because classification has no unknowns. Full-current-source commentary and editorial audit remain outstanding; overall workflow incomplete until those gates pass.

Checkpoint [pass-001](pass-001-verification.json) is map-valid and byte-identical, including exact input SHA-256. [Current map](../maps/current.json), [state](state.json), [investigation](investigation.md), [handoff](disassembly-round-001-handoff.md). No toolkit issues found; see [toolkit report](toolkit-issues.md). Final disk inspection retains all cited artifacts; no cleanup performed.

## Commentary round 001 — active checkpoint

Full source inspection and first comprehensive edit completed in commentary/source/. 111 meaningful entries currently explained, consistent RAM/hardware/data/control operands added. First fresh edited-source rebuild is byte-identical (commentary/verification.json). Review inventory remains pending while compact entry boundaries and semantic consistency are checked. Exact original scope remains all 79 ranges / 40,976 bytes; no structural/map changes. Continue the same commentary phase; not ready for redirect or final acceptance.

## Commentary round 001 — completed phase checkpoint

All current-source readability covered: 79/79 ranges, 40,976/40,976 bytes; 114 routine/algorithm units exactly partition 17,984 code bytes, and 41 data/image units cover the other 22,992 bytes. Routine contracts and 105 local algorithm-fork notes explain purpose/state/control/data mechanics. Consistent RAM/hardware/sound/control/data symbols preserve original operand widths and biased CPU address bases. No ranges deferred; unresolved meanings are explicit in commentary/uncertainties.md.

Fresh final byte-identical verification: commentary/verification.json; source game.asm SHA-256 9662550c7fd0a4d183b5d076e1839e2113648518b47e0b29bce7f3221d191368 and symbols.inc 5f6c144aa5baa973e550ec7559862078aa8c6523ee96c39395d90295121d272d. Reading copy refreshed after verification. Input SHA-256, current map and internal state are unchanged; frozen before/source/evidence preserved. Checkpoint coverage: analysis/commentary-round-001/coverage.json. Compact handoff: analysis/commentary-round-001-handoff.md.

Remaining work is redirect consideration of documented semantic questions followed by separate final editorial/archive acceptance; review.json editorial_audit remains pending. Structural classification remains 100%, execution coverage remains the separately recorded 2,460 ROM instruction starts. No new runtime coverage claims. No toolkit issues found; see analysis/toolkit-issues.md. Disk inspection retained cited evidence; no deletion, publishing, archive work or toolkit/ROM changes.

## Redirect round 001 — research complete

Pass-001 exact residual recalculated from internal state: 40,976 classified, zero unknown and zero overlaps. Unique evidence directory analysis/redirect/round-001-static-audit/. Direct source audit exposed ready editorial-only R001 (pattern restart counts set bits minus final bit, not shifts) and R002 (viewer axes reversed; display entry RTS omitted). Controller packing and consumers confirm A/drill and B/pump. Leads history preserved and pass appended. Other concrete semantic avenues triaged with decisive evidence and remaining limits in findings.md; no ready structural proposal. Research does not certify final editorial completion. Final editorial worker should consume both corrections directly and run acceptance checks; handoff analysis/redirect-round-001-handoff.md. ROM/map/source/toolkit unchanged, no deletion/archive/publication. No toolkit issues found. Approximately 29 GiB free, scratch 4 KiB.

## Final editorial acceptance

Independent final review consumed R001/R002 and their dependencies: corrected pattern set-bit predicate, viewer axes and disabled RTS versus separate rendering body; updated symbols, source locations, inventories and uncertainties. Reused valid existing source reviews; 79 scaffold entries and 156 units reviewed (115 code units partition 17,984 bytes; 41 data/image units cover the remainder). Supported commentary audit passed with a fresh byte-identical rebuild and refreshed reading copy: commentary/audit.json and commentary/verification.json. Exact state/map complement and evidence: analysis/final-acceptance/complement-and-editorial-check.json; map/state validators both pass. Whole ROM classification 40,976 / 40,976 bytes, no unknowns/overlaps, unchanged map/state/input identity. No new runtime coverage. Semantic limits remain explicit and separate from acceptance. Authoritative handoff analysis/final-acceptance-handoff.md. No readability backlog or ready structural/editorial lead remains. Archive selection/execution is separate and has not been performed here; no publication, deletion, ROM/toolkit changes or cleanup.

## Coordinator terminal acceptance

Sequential phases and final editorial acceptance complete on pass-001. ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Coordinator independently reran final-acceptance/check.py and inspected current audit, validation, source identities, progression and redirect findings. Terminal handoff: analysis/coordinator-handoff.md. archive.py document-selection contract inspected read-only; archive-options.json selects every additional durable Markdown handoff/finding, omits none because no scratch Markdown exists. analysis/archive-document-accounting.json records complete accounting. No archive execution, cleanup, publication, ROM/toolkit modification or workspace deletion performed.
