# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 — structural and progression findings
Vector discovery and observed-intro harvest accepted; see progress checkpoints A/B.
CNROM PRG never banks: effective physical 8KiB banks [0,1,2,3] for all CPU slots.
$C1D2 builds a synthetic RTS call and two indirect handlers from first descriptor
at CPU $8006-$800D: initializer $800E, frame $83F3, idle $90F9 (twice).
Decoded stack contract supplies supported initializer/handler entry contracts;
those targets were also observed during natural attract progression.
$83F3 loads state $04B1 and split pointers at $AC26/$AC2E before JMP ($3C).
Eight entries resolve to $8C7B (twice), $8D2A, $8CD8, $8802, $843B, $89F5, $8DC7.
Each is coherent handler code under the dispatcher contract; connected static
flow can be classified without proving all states naturally selected. Initial
source-backed subset and fetched states support this graph; table extents must
remain separate from the code entry contract. No arbitrary selector tracing
required for Static code roles. Main menu state3, selector state4, maze state5.
Menu routine $8CD8 branches on Start bit$10 of controller byte $0420; supported
transition helper $9223 stores next state to $04B2 and requests outer reinitialization.
Level selector $8802 bounds $049C to 0..3, stores selected difficulty to $55 and
4*difficulty into maze index $04B5. This provides a supported progression shortcut
for later maps without arbitrary RAM search. Use clean selector snapshot, buttons
array, then A and enough frames for door transition.

### Round 1 closure and deferred work
Initializer dispatch is a separate split-vector pair $AC16/$AC1E, targets
$833A,$8361,$8368,$833A,$8280,$8121,$82E5,$838A. Consumer at$811E builds
$3C/$3D then JMP indirect, providing coherent state-initializer contracts.
Corrected NES max_instructions20000 discovery closed the supported connected
initializer/frame graph:3288 candidates, no budget exhaustion; diagnostics only
$812E/$8438 indirect dispatches with our separately decoded vector roots.
Earlier batches used default1000 due TK-001 schema mismatch; do not inherit their
partial frontier as exhaustion. Final accepted code8511 bytes. Data-role reviews
classify repeated layouts generically without inventing exact original schemas.

Progression: natural level1 maze driven. Source-bounded selector patches visited
levels2/3/4. Position shortcut reached cat/tree rescue; left144/A200 moved ladder
but missed target alignment; do not claim successful rescue. Level4 timed out
naturally within the artificial selected-level scenario, showing retry screen.
State7 artificial transition succeeded: restore maze1-ready; patch RAM04B2=7,
31=0,27=1 (exact helper$9223 effects) then60frames/sample3; rank screen shows
Fire Fighter, Welcome to the Force, Press Start to Continue. This is a reward
screen visit, not proof of natural full-game completion. Exact route/results and
artificial tags are in runtime-route.jsonl and terminal-attempt2 artifacts.

No leads existed at start. New pending leads are in leads.json. Current residual
776 bytes across20 physical intervals are in round1-disassembly/unknown-complement.json.
Strong avenues: sound modulation indirect dispatch and its related data;
coherent but unreferenced OAM/input helpers; short headers near accepted graphics
and audio data. These require focused contract/boundary review rather than more
repeated maze driving. This is an ordinary easy-gain handoff, not terminal exhaustion;
no terminal rejection review is claimed. Do not treat absence of natural callers
as rejection of independently supported Static routine contracts.

Final physical-bank accounting (code / data-image-text / unknown bytes):
Header0/16/0; PRG0 5109/3053/30; PRG1 528/7656/8;
PRG2 2603/5168/421; PRG3 271/7604/317;
CHR0,CHR1,CHR2,CHR3 each0/8192/0.
ROM classification: 98.82% (64776 / 65552 bytes classified; 776 bytes unknown).
Final checkpoint round1-disassembly-handoff validates and rebuilds byte-identically;
see round1-disassembly-handoff-verification.json. Toolkit TK-001 workaround verified,
no blockers. This phase completed; next phase is current-source commentary,
then redirect on pending R1-L001..003.

## Round 1 redirect: static-contracts-20261210

Investigated R1-L001 sound dispatcher through all supported handlers, envelopes,
track/sequence/pattern formats and tempo overlap; independent R1-L002 OAM/input
contracts; R1-L003 data boundaries, entry stubs, RAM-clear/render flag/page-mask
and indexed arithmetic helpers. All three now ready. Combined47 precise proposals
cover771 unknown bytes (347 code,424 data); no classification changes in redirect.
Full reasoning/primary evidence: [findings](redirect/r1-static-contracts-20261210/findings.md),
[proposals](redirect/r1-static-contracts-20261210/proposals.json),
[exact interval dispositions](redirect/r1-static-contracts-20261210/ledger.json),
[complete finite sound graph](redirect/r1-static-contracts-20261210/audio-graph.json).
Independent disassembly must check these Static claims; preserve DC28/DC29 overlapping
instruction entry, E256 shared terminator/tempo and mechanical0425 OAM store.

Five-byte frontier: physical3331..3334 LSR04A0 has no independently known state role
or alternate entry;17014..17015 and17135..17136 are unreferenced singleton RTS bytes.
Direct references, callback descriptor and source consumers checked. Isolated legal
instructions alone do not suffice. No new discriminating runtime experiment follows
from the current evidence. This is a combined ready-batch checkpoint, not terminal
exhaustion. Reassess on next accepted/rejected evidence, not unchanged replay.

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

## User-directed residual fallback disassembly — 2026-12-10

Exactly one narrowly scoped pass. Explicit batch authorization permits generic Data of unknown meaning with Manual provenance only for the verified <=10-byte residual complement. Pre-mutation complement was exactly physical3331..3334 (4E A0 04; possible LSR $04A0),17014..17015 and17135..17136 (60 each; possible standalone RTS). The prior review found each materially ambiguous code versus data: skipped menu prefix lacks an independent $04A0 contract; isolated returns admit callback and residual-storage interpretations. Prior ambiguity is preserved, not overturned by new evidence. See [prior review](redirect/r2-five-byte-review-20261210/rejection-review.md) and [before complement](manual-fallback-20261210/complement-before.json).

Three supported map.annotate calls added exactly5 generic Data bytes with Manual provenance and explicit authorization evidence. No research reopened; no semantic label, structural proof or natural reachability invented. Evidence-backed classification remains65547/65552 (99.992372%); the user-directed fallback accounts separately for5/65552 (0.007628%). The required map-accounting line includes those authorized bytes, without asserting independently proven roles for all bytes:

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Per-bank classified/unknown: Header16/0; PRG0..3 each8192/0; CHR0..3 each8192/0. Proven plus fallback: PRG0 8189+3; PRG2 8190+2; all others unchanged and evidence-backed. [Exact audit](manual-fallback-20261210/audit-after.json), [annotation RPC](manual-fallback-20261210/rpc.json), [validation](manual-fallback-20261210/validation.json). State saved and map exported. Fresh checkpoint maps/manual-residual-fallback-20261210.json SHA2560ee49519e45ff7436b92797633e9702bee2679a9b219c17993d31174fafdcd3c; [verification](manual-residual-fallback-20261210-verification.json) ok=true,byte_identical=true. ROM and prior final-editorial source identities unchanged. Current map has438 mapped regions (prior435 mapped regions plus3 Unknown scaffold rows,438 review rows total) and requires separate commentary/editorial reconciliation.

No gameplay, redirect, commentary, archive execution, publication, deletion or toolkit edits. Existing [TK-001](toolkit-issues.md) remains one documentation/API-validation issue, no blockers; no new issues. Disk27GiB free, scratch7.5MiB; no cleanup. Historical incomplete records remain accurate for the prior evidence-only gate. [New handoff](handoff-manual-fallback-20261210.md).
