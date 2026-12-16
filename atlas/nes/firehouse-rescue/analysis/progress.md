# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly, checkpoint A (in progress)
Baseline initialized and verified byte-identical: [report](baseline-verification.json).
ROM mapper 3 CNROM, fixed PRG slots [0,1,2,3]. Physically validated vectors
$C006 (NMI), $C000 (reset), $C03E (IRQ). Static discovery from those roots
visited 780 instructions without budget exhaustion; 4 indirect jumps remain
unresolved. Decoded candidate instructions independently before annotation; no
unofficial/BRK/KIL candidates. [Discovery](r1-response-static-discovery.json),
[instruction inspection](r1-static-instructions.json). Code is Static, not Observed.
iNES header, vector words and 32KiB CHR pattern backing classified separately.
Saved analysis/state.json. Startup runtime exploration now running.

ROM classification: 52.61% (34485 / 65552 bytes classified; 31067 bytes unknown).
This is incomplete; gameplay and connected indirect handlers remain outstanding.

### Round 1 checkpoint B — vector + naturally fetched intro paths
Harvested [contexts](round1-disassembly/gameplayA-contexts.json), connected
[discovery](round1-disassembly/gameplayA-discovery-0.json), and inspected decodes.
974 newly supported instruction starts / 2039 bytes added, 108 physical groups.
Actual accepted fetches use Observed provenance; connected static paths remain Static.
Map validates and state saved. Total 36524 classified / 29028 unknown (55.72%).

Important runtime correction: prior `button`/`pressed` requests silently did nothing
on NES. Those routes demonstrate attract progression only; they do not establish
button-driven gameplay. NES takes `buttons` arrays. TK-001 records the documented
schema mismatch. Corrected inputs and explicit empty-array releases now being used.
[Runtime request/result record](round1-disassembly/runtime-route.jsonl) is authoritative.

### Round 1 checkpoint C — corrected gameplay and static handlers
NES buttons-array Start4/release2/wait60 reached [level selector](round1-disassembly/select-real.png).
After persisted selector import, A4/release2/wait90+180 and sampled trace reached
[level1 maze](round1-disassembly/maze1-ready.png). D-pad navigation tested.
Static state-dispatch contracts documented in investigation.md; expanded connected
handler graph +740 instruction starts /1563 bytes. [Harvest B](round1-disassembly/harvest-B.log)
and discovery/decode artifacts preserve inspection. Map validated and saved.
ROM classification: 58.10% (38087 / 65552 bytes classified; 27465 bytes unknown).

### Round 1 checkpoint D — data and broad progression
[Data inspection](round1-disassembly/data-inspection.json) classified the exact
2585-byte printable UI/instruction/reward block 0x2CBE..0x36D7 and uniform noncode
runs after boundary/conflict checks, including 7233-byte $FF tail0x63C9..0x800A.
Generic data records do not claim a recovered original fill/table purpose.
Map validates; saved 49202 classified before subsequent runtime harvests.
Long-lived wrapper processes twice ended exit143; snapshots/maps preserved.
Cause not established (not evidence of ROM/emulator behavior). Direct short RPC
subprocesses with map.load/start/snapshot.import now finish cleanly.
Supported selector patch RAM$049C=3 (bounded0..3 by$8802) plus A4/release2/wait300
initialized level4 maze (difficulty$55=3, maze index$04B5=12), with movement/A tested.
[Frame](round1-disassembly/level4.png), [snapshot](round1-disassembly/level4.snapshot.json).
After restoring natural level1 maze, position patch$0428=152,$0430=104 followed
by down40/release2/wait90 successfully entered cat/tree rescue; [frame](round1-disassembly/rescue-shortcut.png).
All patched-state execution is artificial; accepted fetched instructions establish
Observed structure in that scenario, not natural reachability. ROM unchanged.

## Round 1 — disassembly phase completed, ROM incomplete
ROM classification: 98.82% (64776 / 65552 bytes classified; 776 bytes unknown).

| Physical bank | Code | Data/image/text | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG0 |5109|3053|30|
| PRG1 |528|7656|8|
| PRG2 |2603|5168|421|
| PRG3 |271|7604|317|
| CHR0 |0|8192|0|
| CHR1 |0|8192|0|
| CHR2 |0|8192|0|
| CHR3 |0|8192|0|

Code8511 bytes; structural annotations388/388 contain evidence. Unknown20 intervals
remain; [exact complement](round1-disassembly/unknown-complement.json).
Execution is separate:2594 unique preserved observed opcode contexts across
bounded scenarios, not a whole-ROM execution percentage. Observed-provenance
classified bytes2511; static regions can also have been fetched, so that is not
total execution coverage. Natural and artificial visits distinguished in scenarios.json.
Full current-source readability/commentary and final editorial audit have not run.

Final connected closure used the correct NES `max_instructions` parameter:
[log](round1-disassembly/corrected-bounded-closure.log), discovery pages and
inspected decodes.3288 candidates, budget_exhausted=false. Final data inspections:
[data-role review](round1-disassembly/data-role-review.json),
[last bounded batch](round1-disassembly/final-data-inspection.json).
Generic storage claims intentionally stop at code/data classification; layout
semantics remain uncertain. Rank and timeout screens visited; broad progression
checklist and exact releases, patches, snapshots and budgets are in scenarios.json.
Further repeated driving ceased producing substantial gains; concrete sound/helper
contract research handed to redirect through R1-L001..003, not rejected or exhausted.

State saved and map.validate passed. Current export maps/current.json equals the
fresh immutable [handoff map](../maps/round1-disassembly-handoff.json).
[Verification](round1-disassembly-handoff-verification.json) reports ok=true,
byte_identical=true for [source](../generated/round1-disassembly-handoff/game.asm).
Map SHA256 d078fdd8ecdd9a34b43dbfdf043944ab5291af5b9d6b36abd82e3550811a67cc.
ROM SHA256 remains bca0162d9d6fc1d97ee8fc92ddb329c59b32af316707aab7bdd9cc96f39ab6cd.
Historical checkpoints retained. No archive/publication/toolkit edits performed.

[Toolkit issues](toolkit-issues.md): one confirmed documentation/API-validation
issue TK-001 (NES input and discovery parameter mismatch); zero confirmed core
bugs, zero suspected bugs, zero missing-feature findings. No blockers. Long-lived
exec exits143 were preserved as environment/process observations without claiming
a toolkit bug; bounded subprocess/map/snapshot restoration worked.
Disk at handoff27GiB free; cited snapshots/evidence retained locally.

## Round 1 commentary — source review in progress

Prepared frozen commentary baseline from round1-disassembly-handoff (408 regions),
preparation byte-identical. Reviewed the complete source inventory and authored 125
functional routine/structure explanations, descriptive control paths, RAM/hardware and
consumer-table symbols in commentary/source/. Unknown776 bytes retained and explained;
structural map/state unchanged. First source-edit verification passed byte-identical.
Currently checking semantic claims/symbol aliases and completing per-region review records;
this is not yet a completed readability handoff. See commentary/progress.md and
analysis/round1-commentary/edit-inventory.json. Final editorial audit remains pending.

### Round 1 commentary complete — current-source readability

Completed full current-source readability across all408 scaffold entries:
64776 classified bytes including8511 code bytes/3951 decoded instructions;776 unknown
bytes in20 intervals individually explained.125 functional code units,569 code/path
labels,370 shared address symbols,28 contextual scratch aliases and18 constants.
Named scene initialization/dispatch, movement and collision, selection/rescue/message
handlers, text token decoding, VRAM records, metatile expansion, NMI/reset, sprite
ordering/clipping/collision bounds and sound tracks/envelopes/effect ownership.
Final consistency check corrected metatile quadrant aliases by comparing the vertical
nametable renderer with the horizontal strip consumer. No remaining readability scope.

Buildable commentary/source/game.asm and symbols.inc are maintained independently;
frozen before/, baseline.json and phase1-state.json preserved. All review entries and
units reviewed; editorial_audit intentionally pending for final acceptance.
Fresh final commentary verification reports ok=true, byte_identical=true, and
commentary/reading-after.asm refreshed. [Scope](round1-commentary/review-scope.json),
[verification](round1-commentary/verification.json),
[identity/source hashes](round1-commentary/handoff-hashes.json),
[phase record](../commentary/progress.md),
[compact handoff](handoff-round1-commentary.md).

Current structural map SHA256 remains
d078fdd8ecdd9a34b43dbfdf043944ab5291af5b9d6b36abd82e3550811a67cc;
internal state equals frozen phase1-state and ROM identity unchanged. Classification
still98.82% (64776/65552), not complete. No archive/publication/toolkit modification.
[Unresolved meanings](../commentary/uncertainties.md) are explicitly bounded;
R1-L001..003 remain promising redirect work. No exhaustion assessment made here.
Toolkit summary unchanged: one confirmed documentation/API-validation issue TK-001,
zero core/suspected bugs or missing-feature findings, no blockers; no new findings
in this phase. [Toolkit report](toolkit-issues.md).

## Round 1 redirect — r1-static-contracts-20261210 (in progress)
Input checkpoint round1-disassembly-handoff d078fdd8ecdd9a34b43dbfdf043944ab5291af5b9d6b36abd82e3550811a67cc; 64776 classified /776 unknown. Full commentary scope complete. Read policy, local rules, source/uncertainties, three pending leads and gameplay ledger. Unique evidence directory analysis/redirect/r1-static-contracts-20261210. Initial api.describe and bounded decodes of all20 exact residual spans saved without map/state changes. Active frontier: modulation seven-word view DC18 followed by coherent handlers and bounded waveform tables; effects E0F7 three pointers lead to E121 timer updater, then E130 descriptors/sequence data. Other helper/residual avenues remain to inspect before combined batch. No exhaustion claim.

### Round 1 redirect complete — combined static batch ready

Completed connected sound graph plus independent helper/residual investigations.
R1-L001 ready:503 bytes; R1-L002 ready:111 bytes; R1-L003 ready:157 bytes.
47 precise proposals total771 bytes (347 code,424 data), all Static and unaccepted
pending independent disassembly. Current classification stays64776/65552 (98.82%),
unknown776/20 intervals. If every proposal survives review, residual5 bytes at
physical3331..3334,17014..17015,17135..17136; these are not prematurely classified.
No current promising actionable continuation was deferred merely for being independent.
Generic data fallbacks record practical consumer/reference/neighbor inspection;
unreferenced helpers have complete mechanical contracts. Exact overlap constraints
DC28/DC29 and E256, OAM0425 store quirk, and raster table prefix extent caveat recorded.

Durable completed attempt: analysis/redirect/r1-static-contracts-20261210/
(findings.md,proposals.json,ledger.json,audio-graph.json,primary decodes/references,
reproducible scripts,identity-check.json). Leads/history updated without deleting
original outcomes. Identity confirms unchanged ROM/current map/state and source;
no new verification needed for unchanged structural artifacts. Previous byte-identical
commentary verification remains current. No new toolkit issues; TK-001 remains one
confirmed documentation/API-validation issue, no blockers. Disk27GiB available.
Next phase: separate round2 disassembly independently review combined proposals,
classify accepted subintervals, validate/rebuild, then full commentary and redirect.
Compact handoff: analysis/handoff-round1-redirect.md.

## Round 2 disassembly: independent combined-contract review

Accepted47 proposals,771 bytes (347 Code,424 Data), all Static [0,1,2,3].
R1-L001 verified503; R1-L002 verified111; R1-L003 verified157. No rejected
proposal; constrained claims/overlaps preserved. See [independent review](round2-disassembly/review.md),
[annotation results](round2-disassembly/annotation-results.json),
[bank counts](round2-disassembly/bank-counts.json). Prior broad gameplay reused;
no unchanged repetitive routes. Remaining5 bytes in3 intervals:3331..3334,
17014..17015,17135..17136. Structural task incomplete; redirect reassessment needed.

Physical banks classified/unknown: Header16/0; PRG0 8189/3; PRG1 8192/0;
PRG2 8190/2; PRG3 8192/0; CHR0..3 each8192/0.
ROM classification: 99.99% (65547 / 65552 bytes classified; 5 bytes unknown).

map.validate ok; state saved and current map exported. Fresh authoritative checkpoint
round2-disassembly-reviewed-handoff rebuild byte-identical; mapSHA256
287466df5b24effe171a9ab37b1c5caed7d37fc1e3310d9c61c14f7db9b65ffa.
Checkpoint source represents DC28 byte2C plus DC29 LDY2 and was independently
reverified byte-identically after that edit. E256 counted/stored once. Frozen
commentary/source preserved; next commentary must review newly classified source
and carry overlapping-entry/tempo and exact0425 caveats. Earlier unchanged
round2-disassembly-handoff checkpoint is superseded and retained.
No new toolkit issues; [TK-001](toolkit-issues.md) remains one documentation/API
validation issue, no blockers. Disk27GiB free; no cleanup, ROM/toolkit edits or publication.

## Round 2 commentary completion (checkpoint reconciliation)

Current-source readability complete: all438 scaffold entries reviewed, including47
new structures/771 bytes and explicit mechanical notes for5 unknown bytes. Source
commentary/source/game.asm and symbols.inc; scope analysis/round2-commentary/review-scope.json;
verification analysis/round2-commentary/verification.json ok=true, byte_identical=true.
Map checkpoint remains round2-disassembly-reviewed-handoff SHA256
287466df5b24effe171a9ab37b1c5caed7d37fc1e3310d9c61c14f7db9b65ffa.
Final editorial audit remains pending. Handoff: analysis/handoff-round2-commentary.md.

## Round 2 redirect: five-byte structural reasoning review

Unique attempt analysis/redirect/r2-five-byte-review-20261210. Input checkpoint and
commentary as above. Reassessed exact3331..3334/17014..17015/17135..17136 using
newly accepted clear-RAM/render-flag/callback/sound contracts and primary neighbor
control flow. Newly accepted165 instruction starts combined with previous3951;
no exact target or04A0 references. Word and target-minus-one check localizedC2DE
occurrence to an actual JMP operand, not a callback. Primary bounded decodes,
identity, unknown complement and reproducible probe.py retained in attempt.
No caller/observed-fetch prerequisite imposed; unsupported no-op entry contracts
and generic-data fallback each rejected only within precise evidence scope.
All three residuals remain materially ambiguous code versus data. Full compact
rejection review: attempt/rejection-review.md, for coordinator inspection.
Progression checklist reviewed (levels1..4/rescue/rank/timeout), unchanged supported
shortcuts reused as evidence; no speculative replay. No promising actionable avenue
or discriminating artificial-state test identified.0 proposed/0 accepted bytes;
65547 classified,5 unknown (99.992372%). Readability complete; editorial pending.
No ROM/map/state/source/toolkit mutations, publication, archive or cleanup. Disk27GiB
free; reusable scratch7.5MiB. No new toolkit issues; TK-001 remains one confirmed
documentation/API-validation issue, no blockers. Frontier: coordinator rejection
review; any supported corrected inference resumes this redirect directly.

Coordinator inspected rejection-review and primary neighbor decodes, exact complement
and target audit; accepted scoped terminal incomplete rationale with no concrete
corrected inference/test exposed. Handoff: analysis/handoff-round2-redirect.md.
Next: final editorial audit and verification separately; no archive execution.

## Final editorial acceptance — 2026-12-10

Complete current-source editorial acceptance; structural classification remains incomplete65547/65552,5unknown. Reused438 reviewed regions/473 unit records and prior credit. Targeted changed-range/dependency checks corrected $2E descriptor-return prose/current summaries, named understood OAM/APU operands and C4C0 attribute-mask target. Normalized911 current source locations to the supported source-relative format after initial audit rejection; no review credit discarded. Fresh final audit passed ok=true,byte_identical=true,editorial_audit=true and refreshed reading-after.asm. Read-only archive.editorial_status complete=true with no reasons; archive not executed. Exact hashes/gate in analysis/final-editorial; findings/scope in commentary/editorial-audit.md and analysis/handoff-final-editorial.md. No remaining editorial range; semantic/structural limits remain explicit. ROM/map/state/toolkit unchanged; no publication/cleanup. Coordinator continues archive-options/document accounting and final orchestration.

## Coordinator terminal handoff — workflow complete, ROM incomplete

ROM classification: 99.99% (65547 / 65552 bytes classified; 5 bytes unknown).
Final editorial audit complete:438 regions/473 units; independent current-source rebuild byte-identical. State/map validation, ROM/source identities, exact complement and reading-copy equality checked in current-audit.json. Scoped rejection review accepted; no pending ready lead or useful revised test. See terminal-handoff.md and coordinator-rejection-review.md. Archive document contract inspected; archive-options.json selects final/history documents and omits only three duplicate historical instruction files; document-selection-audit.json has no unaccounted Markdown. No archive execution/publication/cleanup/deletion. Orchestration terminal incomplete; whole-ROM classification remains incomplete.

## User-directed residual fallback disassembly — 2026-12-10

Exactly one narrowly scoped pass. Explicit batch authorization permits generic Data of unknown meaning with Manual provenance only for the verified <=10-byte residual complement. Pre-mutation complement was exactly physical3331..3334 (4E A0 04; possible LSR $04A0),17014..17015 and17135..17136 (60 each; possible standalone RTS). The prior review found each materially ambiguous code versus data: skipped menu prefix lacks an independent $04A0 contract; isolated returns admit callback and residual-storage interpretations. Prior ambiguity is preserved, not overturned by new evidence. See [prior review](redirect/r2-five-byte-review-20261210/rejection-review.md) and [before complement](manual-fallback-20261210/complement-before.json).

Three supported map.annotate calls added exactly5 generic Data bytes with Manual provenance and explicit authorization evidence. No research reopened; no semantic label, structural proof or natural reachability invented. Evidence-backed classification remains65547/65552 (99.992372%); the user-directed fallback accounts separately for5/65552 (0.007628%). The required map-accounting line includes those authorized bytes, without asserting independently proven roles for all bytes:

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Per-bank classified/unknown: Header16/0; PRG0..3 each8192/0; CHR0..3 each8192/0. Proven plus fallback: PRG0 8189+3; PRG2 8190+2; all others unchanged and evidence-backed. [Exact audit](manual-fallback-20261210/audit-after.json), [annotation RPC](manual-fallback-20261210/rpc.json), [validation](manual-fallback-20261210/validation.json). State saved and map exported. Fresh checkpoint maps/manual-residual-fallback-20261210.json SHA2560ee49519e45ff7436b92797633e9702bee2679a9b219c17993d31174fafdcd3c; [verification](manual-residual-fallback-20261210-verification.json) ok=true,byte_identical=true. ROM and prior final-editorial source identities unchanged. Current map has438 mapped regions (prior435 mapped regions plus3 Unknown scaffold rows,438 review rows total) and requires separate commentary/editorial reconciliation.

No gameplay, redirect, commentary, archive execution, publication, deletion or toolkit edits. Existing [TK-001](toolkit-issues.md) remains one documentation/API-validation issue, no blockers; no new issues. Disk27GiB free, scratch7.5MiB; no cleanup. Historical incomplete records remain accurate for the prior evidence-only gate. [New handoff](handoff-manual-fallback-20261210.md).

## Coordinator final acceptance under explicit residual exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown). Separately:65547 evidence-backed bytes and5 user-directed Manual Data fallback bytes at3331 length3,17014 length1,17135 length1; original role/meaning unproven. Separate sequential workers completed fallback disassembly, all-source commentary, final review and strict audit. Independent coordinator checks passed current store/map validation, exact zero complement, unchanged prior regions, authorized additions only, current/frozen map equality,438 reviewed regions/473 units, complete editorial status and fresh byte-identical source rebuild. Fresh checkpoint manual-residual-fallback-20261210 retained. Historical incomplete audit preserved in final-manual-fallback/prior-current-audit.json. Final handoff: terminal-handoff-manual-fallback-20261210.md; current-audit.json records evidence. Archive-options includes final fallback record and all final/history Markdown; duplicate instruction scaffolding alone omitted. No blockers, archive execution, ROM/toolkit change, deletion or publication.
