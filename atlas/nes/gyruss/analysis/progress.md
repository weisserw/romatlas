# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized input c6aeb244…fe9d8, no checkpoint or prior leads. Inspection and baseline pending. Worker owns phase records through handoff.

## Round 1 — disassembly handoff • pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Gyruss, Ultra Games NES, likely USA. Structural pass complete. Full commentary and final editorial review pending. 296 evidence-bearing Static regions, 17769 code bytes and 47783 non-code bytes. No Unknown or raw gaps. Fixed CNROM slots [0,1,2,3], PRG physical offset = CPU − $7FF0.

| Physical bank | Code | Non-code | Unknown |
| --- | ---: | ---: | ---: |
| Header | 0 | 16 | 0 |
| PRG 0 | 6578 | 1614 | 0 |
| PRG 1 | 6393 | 1799 | 0 |
| PRG 2 | 2104 | 6088 | 0 |
| PRG 3 | 2694 | 5498 | 0 |
| CHR 0, 1, 2, 3 each | 0 | 8192 | 0 |

[Investigation](investigation.md) records vector and dispatch contracts, barrier corrections, role checks and uncertainties. No incoming leads. [Discovery](discovery1.json) and the independent control walk agree on 8217 instructions. [Gameplay](gameplay.md) and [scenarios](scenarios.json) document normal title, A/B menu, planetary approach, formation combat and score, plus RAM-assisted chance wave, middle and final boss states, Game Over and peace ending. Stage shortcuts retain some earlier HUD or text. [Sample coverage](coverage1.json) gives 2180 natural starts (4584 bytes), 3204 artificial (6798 bytes), 3388 union (7185 bytes). No aggregate losses. An initial 200-frame probe exceeded a 15-second timeout, then fresh runs used 180-second budgets. Interrupted exploratory sequences resumed from nat2. No shortcut proves natural progression.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Saved [internal state](state.json), [current map](../maps/current.json), [frozen map](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). Map SHA-256 2e9982dbe76983e6a5a68e1394ad35b21436dc560d6d7dc49d6f9798c94407f0. Next is whole-source commentary. Static-only callers at $A5E0 and $E0ED remain unresolved, and precise stream subformats need editorial attention. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Input pass-001, verified map matches current, no leads consumed or produced by disassembly. Review all 296 regions.

## Round 1 — commentary handoff • pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Input and output checkpoint pass-001. No map changes or incoming leads. [Current-source review](../commentary/progress.md) covers 296 regions, 744 units and all 65,552 bytes, with no readability backlog. [Rebuild](../commentary/verification.json) passed byte-identically and [reading copy](../commentary/reading-after.asm) was refreshed. Final editorial audit pending. Redirect candidate [R1-TWIN](../commentary/uncertainties.md) concerns physical $4873–$4874, a likely two-byte velocity offset table in apparent fallthrough. Check kind $3C producers, independent entries and barrier reachability before altering classification.

## Round 1 — redirect active

Input pass-001 with verified current commentary. Investigate R1-TWIN and independent structural questions.

## Round 1 — redirect handoff • pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Handoff](redirect/r1-twin/handoff.md) and [four ready leads](leads.json) for independent disassembly review. No accepted bytes or map changes. Proposed R1-TWIN moves two bytes to Data. R1-PAUSE separates pause audio from screen streams. R1-WAVES and R1-SPRITES supply checked internal data boundaries. Added two [scenarios](scenarios.json). Prior checkpoint verification, per-bank totals and sample coverage unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — disassembly active

Input pass-001. Review R1-TWIN, R1-PAUSE, R1-WAVES and R1-SPRITES together.

## Round 2 — disassembly handoff • pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Structural classification complete. [All four leads](leads.json) verified in [investigation](investigation.md#pass-002). R1-TWIN reclassifies physical $4873–74 as side offsets, retaining $C865. R1-PAUSE separates pause audio, sound descriptors and video streams including the clear stream at $8A8F. R1-WAVES bounds five pools. R1-SPRITES distinguishes both directories, layout data, grid limits and queue masks. No unknown gains or losses. Fixed slots [0,1,2,3]. 317 Static regions with evidence, 17767 code and 47785 non-code bytes.

| Bank | Code | Non-code | Unknown |
| --- | ---: | ---: | ---: |
| Header | 0 | 16 | 0 |
| PRG 0 | 6578 | 1614 | 0 |
| PRG 1 | 6393 | 1799 | 0 |
| PRG 2 | 2102 | 6090 | 0 |
| PRG 3 | 2694 | 5498 | 0 |
| CHR 0–3 each | 0 | 8192 | 0 |

[Discovery](discovery2.json) agrees with the independent 8216-start walk. Reused [scenarios](scenarios.json) including natural pause and artificial turret without replay. [Prior sample](coverage1.json) still fits, 2180 natural and 3204 artificial starts, union 3388 starts / 7185 bytes excluding redirect probes. No additional progression discriminator identified. [State](state.json) and [export](../maps/current.json) match. [Frozen map](../maps/pass-002.json) SHA-256 e5b3fb2cf0040cb861b026153e31a81907007098af990a90c06ff74c4d0eafd0. [Verification](pass-002-verification.json) confirms byte-identical [assembly](../generated/pass-002/game.asm). Next review the updated source, especially the removed rotate, queue bias and split data labels. Commentary and editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active

Input pass-002, verified. Preserve round 1 commentary and reconcile all four verified changes and dependencies.

## Round 2 — commentary handoff • pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Commentary handoff](../commentary/progress.md) covers all 317 regions and 776 reviewed units. Preserved [round 1](round-1/commentary/) before preparation. All four verified leads reconciled. [Rebuild](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No deferred source or new structural questions. [Semantic limits](../commentary/uncertainties.md) remain. Final audit pending. [Toolkit report](toolkit-issues.md) unchanged.

## Round 2 — redirect active

Input pass-002. Four earlier leads verified, no new proposals from commentary.

## Round 2 — redirect handoff • pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Investigation](redirect/r2-audio/handoff.md) and [five ready leads](leads.json). A mode-aware static audio walk separated raw effects, envelope words and programs, and note streams despite shared phrases. Checked ending and path data, kind $0F's incidental opcode read, screen scripts, turret layouts and palette bounds. No accepted bytes or changes to classification, counts, map, scenarios or verification. All proposals refine existing Static data. Next review the combined batch independently. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — disassembly active

Input pass-002. Independent review of all five R2 proposals from r2-audio.

## Round 3 — disassembly handoff • pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Structural classification complete. [All five leads](leads.json) verified by [consumer and boundary checks](investigation.md#pass-003). R2-AUDIO separates raw effects, envelope words and programs, and shared music. R2-PATHS distinguishes ending axes and movement records, preserving code at the $9CE5 delay alias. R2-TEXT separates script pointers from queue runs. R2-TURRETS splits planet controls, layouts and lookups. R2-PALETTE bounds all selector domains and color triples. All 334 Static regions carry evidence. Fixed PRG [0,1,2,3]. No byte changed kind. Totals remain 17767 code and 47785 non-code.

| Bank | Code | Non-code | Unknown |
| --- | ---: | ---: | ---: |
| Header | 0 | 16 | 0 |
| PRG 0 | 6578 | 1614 | 0 |
| PRG 1 | 6393 | 1799 | 0 |
| PRG 2 | 2102 | 6090 | 0 |
| PRG 3 | 2694 | 5498 | 0 |
| CHR 0–3 each | 0 | 8192 | 0 |

[Scenarios](scenarios.json) through late bosses, loss and peace ending reused without unchanged replay. [Prior sample](coverage1.json) — 2180 natural and 3204 artificial starts, union 3388 starts / 7185 bytes before redirect probes. Static analysis adds no reachability claims. [Internal state](state.json), [export](../maps/current.json) and [frozen map](../maps/pass-003.json) agree. Map SHA-256 cc8b0fdd7c998448a1e20abbedd526d0eb16bbf298fb1b8f933babf67a5f7e51. [Verification](pass-003-verification.json) confirms byte-identical [assembly](../generated/pass-003/game.asm). Next reconcile commentary with the split regions, shared audio entries and incidental opcode read. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — commentary active

Input pass-003 with five verified R2 refinements. Preserve round 2, review changed structures and dependencies.

## Round 3 — commentary handoff • pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Review](../commentary/progress.md) covers 334 regions and 837 units after all five R2 changes. Preserved [round 2](round-2/commentary/). Current-source readability complete, no map changes or new structural lead. [Verification](../commentary/verification.json) byte-identical. [Reading copy](../commentary/reading-after.asm) refreshed. [Remaining meanings](../commentary/uncertainties.md) include shared song ownership, envelope 4 selection and isolated callers. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — redirect active

Input pass-003, all nine prior leads verified, no outstanding commentary ranges.

## Round 3 — redirect handoff • pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Extended selector and timer checks](redirect/r3-reset/handoff.md) confirm pulse reset and bounded envelope repetitions. No evidence for selector 4 or trailer additive checksum, no changed boundary or actionable lead. [Ledger](leads.json) preserves nine verified leads, empty redirect-003 proposal and exact empty complement. [Scenarios](scenarios.json) reviewed through peace. No new runtime observations or [toolkit issues](toolkit-issues.md). Current-source readability complete. Final editorial audit and verification pending.

## Round 3 — final editorial acceptance active

Input pass-003, no ready leads. Reconcile the confirmed pulse reset and perform targeted editorial checks and audit.

## Round 3 — terminal handoff • pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and current-source editorial acceptance complete. Input and output checkpoint [pass-003](../maps/pass-003.json). All nine [leads](leads.json) verified across rounds 2 and 3. [Final redirect](redirect/r3-reset/handoff.md) produced no further actionable proposal. The score aliases and confirmed envelope reset were reconciled during [editorial review](../commentary/editorial-audit.md).

Coordinator checks found the unchanged input hash, exact checkpoint and frozen map identities, successful configured store and map validation and byte-identical reports for baseline and all three passes. All 334 Static regions have evidence. Fixed PRG views and the contiguous review units cover 17,767 code bytes and 47,785 non-code bytes with the bank counts above. The [final audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the current source hash. All 837 unit locations resolve to the named labels and the [reading copy](../commentary/reading-after.asm) is current. The earlier two source generations still match their verification hashes.

[Scenarios](scenarios.json) distinguish ordinary play from RAM-assisted progression through the ending. Execution sampling does not establish every path. [Semantic limits](../commentary/uncertainties.md) include three unconfirmed callers, shared phrases and layouts, and trailer fields. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain all three redirect plans and handoffs and both prior commentary progress and uncertainty records. Only the six superseded copies of phase instructions are omitted from the additional selection. All 16 extra Markdown paths accounted for. [Release sources](gameplay.md#us-release-and-description) support the public profile. No archive execution, cleanup or publication performed.
