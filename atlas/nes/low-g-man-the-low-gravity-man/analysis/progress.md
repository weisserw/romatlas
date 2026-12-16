# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no checkpoint or prior leads. Establish baseline once and follow prompts/disassembly.txt.

## Round 1 disassembly · pass-001 · incomplete

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).

48,745 code and 213,409 non-code bytes. 1343 evidence-bearing annotations. 6,544 distinct instruction starts cover 13,820 encoded bytes, including 11,049 natural and 2,771 artificial-only. No claim of execution for static additions. Editorial review pending.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 704 | 7488 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 6829 | 1362 | 8191 | 1 |
| PRG 07 | 5172 | 3020 | 8192 | 0 |
| PRG 08 | 4578 | 3614 | 8192 | 0 |
| PRG 09 | 1338 | 6854 | 8192 | 0 |
| PRG 10 | 6524 | 1667 | 8191 | 1 |
| PRG 11 | 7171 | 1020 | 8191 | 1 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 5919 | 2272 | 8191 | 1 |
| PRG 14 | 6199 | 1991 | 8190 | 2 |
| PRG 15 | 4311 | 3881 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Baseline verified once. Restored empty internal state, annotated and validated batches, reloaded and validated joined IDs, saved state.json and exported maps/current.json. [Checkpoint](pass-001-verification.json) validates byte-identical ca65 rebuild in generated/pass-001, map SHA-256 331419f20d1b92968f9cee7bbfb9edeba7bddb0224170b999fed75bf0208399c. No incoming leads. [Scenarios](scenarios.json) cover natural gameplay and artificial password branches. [Evidence and open questions](r1/handoff.md). [Toolkit issue NES-01](toolkit-issues.md).

Exact unknown file offsets $0C1D6, $15D2B, $17F3E, $1A581, $1D800, $1DEE3. Five isolated RTS candidates after unconditional transfers and one byte after scene strings. Redirect should compare tail-call conventions and the zero-length scene-name references.

## Round 1 — commentary active

Input pass-001, verified. No incoming or issued lead IDs. Six unresolved bytes described in [disassembly handoff](r1/handoff.md).

## Round 1 — commentary complete

Verified input pass-001. [Commentary handoff](r1/commentary-handoff.md) covers every current source region with [byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm). Structural counts unchanged. No lead IDs consumed or issued. Six [open boundary questions](../commentary/uncertainties.md) for redirect. Editorial acceptance pending. No new toolkit findings.

## Round 1 — redirect active

Input pass-001 and complete round 1 commentary. Review the six physical gaps and any connected issues.

## Round 1 redirect · pass-001 · five ready leads

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown). No map changes. [Comparative review and exact ledger](redirect/r1-terminals/handoff.md) and [lead recipes](leads.json). R1-AIR, R1-EDGE, R1-POSE and R1-HUD propose five static retained returns after comparing all one-byte islands, relocated routines, entered epilogues and calling contracts. R1-NAME proposes one data byte from the complete title directory. Six proposed, zero accepted here. [Artificial probes](scenarios.json) reached late ending panel 15 and scene 18 transport. No new toolkit findings. NES-01 workaround retained. Independent disassembly review next.

## Round 2 — disassembly active

Input pass-001 with R1-AIR, R1-EDGE, R1-POSE, R1-HUD and R1-NAME from [redirect](redirect/r1-terminals/handoff.md). Independently review all six bytes.

## Round 2 disassembly · pass-002 · structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

48,750 code and 213,410 non-code bytes in 1349 evidence-bearing annotations. Unchanged pass-001 sample of 6,544 fetched instruction starts covering 13,820 bytes (11,049 natural, 2,771 artificial-only). Supplemental redirect observations remain separate. Reused [gameplay evidence](scenarios.json) through transport and the late ending panel. No additional PC or RAM edits. Commentary and editorial acceptance pending.

[Review and physical boundaries](r2/handoff.md). R1-AIR, R1-EDGE, R1-POSE and R1-HUD verified five Static returns by comparison of tail calls, relocated variants, stack contracts and entry alignment. No entry to those returns established. R1-NAME verified one Static data byte using packed lengths, empty pointers and the next digit routine. No open leads. Internal validation, save and export succeeded. [Checkpoint](pass-002-verification.json) validated [map](../maps/pass-002.json) fb4da72bb9fddfde7838a888d988ad93d3612be83975e61f0b051da2e9b06d79 and rebuilt generated/pass-002 byte-identically. [NES-01](toolkit-issues.md) remains one suspected issue, full-array input workaround, no blockers.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 704 | 7488 | 8192 | 0 |
| PRG 01 | 0 | 8192 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 0 | 8192 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 0 | 8192 | 8192 | 0 |
| PRG 06 | 6830 | 1362 | 8192 | 0 |
| PRG 07 | 5172 | 3020 | 8192 | 0 |
| PRG 08 | 4578 | 3614 | 8192 | 0 |
| PRG 09 | 1338 | 6854 | 8192 | 0 |
| PRG 10 | 6525 | 1667 | 8192 | 0 |
| PRG 11 | 7172 | 1020 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 5920 | 2272 | 8192 | 0 |
| PRG 14 | 6200 | 1992 | 8192 | 0 |
| PRG 15 | 4311 | 3881 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 2 — commentary active

Input verified pass-002. All five R1 leads verified. Carry prior review by physical range and update changed sites and dependencies.

## Round 2 commentary · pass-002 complete

[Handoff](r2/commentary-handoff.md). Preserved prior commentary and reviewed six changes with dependencies. All current source covered. Verified exact rebuild and refreshed reading copy. Classification and execution coverage unchanged. Editorial audit pending. [NES-01](toolkit-issues.md) remains suspected with a workaround, no new blockers.

## Round 2 — redirect active

Input pass-002 and [updated commentary](r2/commentary-handoff.md). Check the zero-byte complement, lead dispositions and any contradictory evidence before acceptance.

## Round 2 redirect · pass-002 complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Reconciled internal spans, CPU views and reviewed source](redirect/r2-closure/handoff.md). Five leads remain verified. No new proposals or changes. Checked damage table copies and source transfers, no structural conflict. No new toolkit findings. [NES-01](toolkit-issues.md) has a workaround. Editorial audit and final verification next.

## Round 2 — final editorial acceptance active

Input pass-002. [Redirect closure](redirect/r2-closure/handoff.md) retains all five verified leads. Resolve final editorial findings and perform full audit.

## Round 2 · final editorial acceptance complete

Pass-002 unchanged. [Handoff](r2/editorial/handoff.md) and [audit](../commentary/audit.json) confirm 1,349 regions and 2,103 reviewed unit fragments, byte identity and an exact reading copy. Rechecked all five verified leads from redirect. No new leads or outstanding source ranges. Classification remains 262,160 of 262,160 bytes (100.00%).

## Terminal handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and current-source editorial acceptance complete. 48,750 code bytes include 13,820 observed and 34,930 static. The other 213,410 bytes comprise data, text and image storage. Configured store and NES map validation both returned ok. The internal state, current map, checkpoint map and frozen commentary inputs match byte for byte. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the current source hash and original ROM. The [reading copy](../commentary/reading-after.asm) contains the audited source unchanged. All [five leads](leads.json) verified, no open proposals. See [final findings](../commentary/editorial-audit.md), [limits](../commentary/uncertainties.md), [routes](scenarios.json) and [suspected NES-01](toolkit-issues.md). The later artificial routes do not establish a natural win or complete credit roll.

[Archive options](../archive-options.json) account for all 13 extra Markdown paths under the toolkit selection rules. Ten preserve handoffs, research and prior review. Three are duplicate round 1 instructions. The NES profile passed the plain-text check using [US cartridge and manual evidence](gameplay.md). No archive, publication, toolkit change or cleanup performed.
