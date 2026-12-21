# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no checkpoint or prior leads. Baseline pending.

### R1 pass-001

ROM classification: 90.30% (236741 / 262160 bytes classified; 25419 bytes unknown).

Incomplete. 37598 code (12117 observed instruction bytes across 5946 distinct sampled file starts, 9103 trace keys separating artificial from natural, artificial and natural combined), 199143 non-code. Evidence on all 1064 regions. Static confidence .97, observed 1.0. Full source commentary pending. [Exact unknown file offsets, hex end exclusive](r1/unknown.txt).

|Storage|Code|Non-code|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1744|6401|47|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|2587|1|5604|
|PRG 8|3654|1|4537|
|PRG 9|3073|1|5118|
|PRG 10|6491|271|1430|
|PRG 11|6818|673|701|
|PRG 12|662|1|7529|
|PRG 13|669|7517|6|
|PRG 14|4983|2927|282|
|PRG 15|6917|1110|165|
|CHR block 0|0|8192|0|
|CHR block 1|0|8192|0|
|CHR block 2|0|8192|0|
|CHR block 3|0|8192|0|
|CHR block 4|0|8192|0|
|CHR block 5|0|8192|0|
|CHR block 6|0|8192|0|
|CHR block 7|0|8192|0|
|CHR block 8|0|8192|0|
|CHR block 9|0|8192|0|
|CHR block 10|0|8192|0|
|CHR block 11|0|8192|0|
|CHR block 12|0|8192|0|
|CHR block 13|0|8192|0|
|CHR block 14|0|8192|0|
|CHR block 15|0|8192|0|

No prior leads. [Scenarios and sample gains](scenarios.json) include natural forest play and menu branches plus artificial room visits and ending. [Evidence and next work](investigation.md). Baseline and [pass-001](pass-001-verification.json) verified byte-identical. Internal map.validate OK, map.save state.json and map.export ../maps/current.json. Checkpoint map SHA256 81fc81f1abca130149d663eb828c4febf04949b70623f81ed02556e54949d5e9. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Gameplay](gameplay.md) and [R1 investigation](investigation.md) document natural forest and demo branches, artificial later rooms and ending, and static bank-aware dispatch. Next review full current source, then investigate mixed banks 7–9 and 12 and nested object handlers.

## Round 1 — commentary active
Input pass-001, no lead IDs consumed or produced by disassembly. Percentage reported.

### Round 1 commentary handoff — pass-001

[Scope and review](../commentary/progress.md) cover all current classified source. [Verification](../commentary/verification.json) passed byte-identically and [reading copy](../commentary/reading-after.asm) refreshed. All 1,239 scaffold records reviewed with 1,763 physical unit slices. No classified readability scope deferred. Whole-ROM structure remains incomplete at 236,741 of 262,160 bytes (90.30%), 25,419 unknown. Final editorial audit pending. [Redirect questions](../commentary/uncertainties.md) supplement [R1 investigation](investigation.md). No new toolkit issues found. [Toolkit report](toolkit-issues.md).

## Round 1 — redirect active
Input pass-001 and verified R1 commentary, no prior lead IDs.

### Round 1 redirect handoff r1a

pass-001 and verified R1 commentary. No map changes. 236,741/262,160 classified (90.30%), 25,419 unknown. [Three ready leads](leads.json) R1a-screen, R1a-object and R1a-fixed propose 25,411 bytes through paired and biased vector analysis, local contracts and generic non-code inspection. [Report and residual review](redirect/r1a/report.md), [exact ledger](redirect/r1a/ledger.json), [starts](redirect/r1a/instructions.json). Eight single-byte ambiguities if accepted. Artificial quest 3 reached sign-off, END and high kick demo in [scenarios](scenarios.json). Next independent disassembly validation. No toolkit issues found, no blockers. [Report](toolkit-issues.md).

## Round 2 — disassembly active
Input pass-001, R1a-screen, R1a-object and R1a-fixed ready for validation.

### Round 2 disassembly — pass-003

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Incomplete. 45545 code and 216607 non-code. All 1300 regions carry evidence. 12134 Observed bytes (includes artificial), remaining classifications Static. New confidence 1 and .97 respectively. [Scenarios](scenarios.json) reused through artificial quest 3 sign-off, END and demo. The eight new sampled starts in [contexts](redirect/r1a/contexts.json) use [2,9,14,15] in PRG 9. No additional replay needed after forest saturation, menu branches, later areas, final chamber and this ending. No remaining question calls for a distinct progression state.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1791|6401|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|5127|3062|3|
|PRG 8|5455|2737|0|
|PRG 9|5087|3105|0|
|PRG 10|7298|893|1|
|PRG 11|6834|1355|3|
|PRG 12|1099|7093|0|
|PRG 13|675|7517|0|
|PRG 14|5249|2943|0|
|PRG 15|6930|1261|1|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

[Leads](leads.json) all verified against pass-001. R1a-screen +15,256, R1a-object +9,709 and R1a-fixed +446. [Validation script](round2.py) is historical, for the pass-001 internal input only. Rechecked 3,792 lengths via configured decoder opcode lengths, old and new boundaries, effective slots, all proposed direct successors and ledger data references against ROM. See [ledger](redirect/r1a/ledger.json) and [structural arguments](redirect/r1a/report.md). Gained 7,947 code and 17,464 data. No natural entry inferred from a static contract.

Local script reused a subprocess variable before annotation, so the first checkpoint pass-002 preserved the unchanged pass-001 map. Corrected script, reloaded state and validated, saved and exported. [pass-003 verification](pass-003-verification.json) byte-identical, map SHA256 9ae7a08aa661d3441e8a575b90d33a8c0045d17c72ab9d2d11b5553fc1443621. Use pass-003 for commentary migration from R1. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Unknown physical single bytes E191, E383, E38E, 14A6C, 1619F, 16D23, 1778A and 1E288. See [comparison evidence](redirect/r1a/check.log). No incoming relative branch in the combined decode. Reconsider whether repeated JMP/RTS boundaries support detached returns independently of a live edge. The even-indexed E260 family ends before 1E288, which lacks this parallel. Artificial PC entry cannot distinguish padding from a return.

## Round 2 — commentary active
Input verified pass-003, migrate pass-001 review. Rounded percentage and eight unknown bytes reported.

### Round 2 commentary handoff — pass-003

[Progress](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md). Preserved [R1 commentary](round-1/commentary/) before migration. Reviewed all 1,308 records, 2,226 units and 262,152 classified bytes. All eight isolated unknown bytes have notes. [Fresh verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed and checked. Final editorial audit pending. Map, state and gameplay unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — redirect active
Input pass-003 and verified R2 commentary. R1a leads consumed, no pending IDs. Reassess isolated returns jointly and individually.

### Round 2 redirect handoff — pass-003

[Review and exact complement](redirect/r2a/report.md), [comparisons](redirect/r2a/test.log), [leads](leads.json). R2a-scroll and R2a-tails ready for independent disassembly review. Proposed 1 + 7 bytes Static Code, moderate confidence, zero accepted here. 262152 classified and eight unknown unchanged. Reassessed the prior rejection through exact dispatch equivalence and full one-byte boundary comparison. No new execution or gameplay edits. R1a ending and scenarios retained. Verified R2 source remains current, final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — disassembly active
Input verified pass-003. R2a-scroll and R2a-tails await independent assessment.

### Round 3 disassembly — pass-004

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. 45553 code and 216607 non-code, evidence on 1308/1308 regions. Observed coverage remains 12134 bytes including artificial play. Static coverage 250026. [Scenarios](scenarios.json) retained through later rooms, final chamber, quest 3 END and return to demo. No new replay or edits to RAM. Forced entry cannot distinguish a return from fill. R2 commentary preserved for migration. Current-source review and editorial audit pending.

|Storage|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1791|6401|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|5130|3062|0|
|PRG 8|5455|2737|0|
|PRG 9|5087|3105|0|
|PRG 10|7299|893|0|
|PRG 11|6837|1355|0|
|PRG 12|1099|7093|0|
|PRG 13|675|7517|0|
|PRG 14|5249|2943|0|
|PRG 15|6931|1261|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|CHR 4|0|8192|0|
|CHR 5|0|8192|0|
|CHR 6|0|8192|0|
|CHR 7|0|8192|0|
|CHR 8|0|8192|0|
|CHR 9|0|8192|0|
|CHR 10|0|8192|0|
|CHR 11|0|8192|0|
|CHR 12|0|8192|0|
|CHR 13|0|8192|0|
|CHR 14|0|8192|0|
|CHR 15|0|8192|0|

[Leads](leads.json) R2a-scroll +1 and R2a-tails +7 verified as inferred detached RTS instructions. [Independent check](round3.py) on pass-003 and [output](round3.log) supplement the [address and context ledger](redirect/r2a/report.md). No known execution of these bytes. Internal validation passed, saved state and exported regions match exactly. [Checkpoint verification](pass-004-verification.json) byte-identical, [map](../maps/pass-004.json) SHA256 57839969508632a263ff5c8ec234babccc5578d18bf2d6beb9ca64be2f12a8fe. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — commentary active
Input pass-004, migrate R2 review for eight static returns. Exact percentage and zero unknown reported.

## Round 3 — redirect active
Input pass-004 with final commentary audit, R2a leads consumed. Check terminal scope and any conflicting evidence.

### Round 3 commentary and redirect handoff — pass-004

[Editorial review](../commentary/editorial-audit.md) complete across 1308 regions and 2234 units. [Audit](../commentary/audit.json) byte-identical. [Redirect r3a](redirect/r3a/report.md) confirms zero unknown, no new proposals and all five [leads](leads.json) verified. Coverage clarification for prior summaries — 12134 bytes tagged Observed, 12183 instruction bytes sampled across 5975 physical starts including artificial scenarios and 49 bytes previously classified Static. No new replay, map change or structural conflict. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff — pass-004 after r3a

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural and current editorial review complete. 45,553 code bytes and 216,607 non-code. Eight detached returns remain static inferences with no known entry. [Final redirect](redirect/r3a/report.md) reconciles sampled execution with map provenance. The terminal screen was reached artificially. Natural victory and a separate credits roll remain unverified.

Coordinator rechecked configured store and map validation, matching current, frozen and checkpoint digests, contiguous region and review-unit coverage, source SHA256 against [verification](../commentary/verification.json) and [audit](../commentary/audit.json), and exact [reading copy](../commentary/reading-after.asm). [Pass-004 verification](pass-004-verification.json) and commentary both byte-identical. See [uncertainties](../commentary/uncertainties.md), [lead history](leads.json) and [archive selection](../archive-options.json). Additional reports, plans and previous commentary handoffs selected. Only old copies of phase instructions omitted from additional Markdown. No archive, cleanup or publication performed.
