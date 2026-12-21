# Disassembly progress

At initialization, baseline and classification had not run. Subsequent handoffs follow in order.

## Round 1 — disassembly active

Input is initialized workspace, no baseline or incoming leads. Verification pending.

### Round 1 disassembly handoff — pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Structural pass complete pending independent review. No unresolved intervals or incoming leads. All 190 Static regions have evidence, 47 labeled. Total 17939 code and 47613 non-code. Code/data/unknown by unit: header 0/16/0, PRG0 3494/4698/0, PRG1 7090/1102/0, PRG2 3689/4503/0, PRG3 3666/4526/0, CHR0 through CHR3 each 0/8192/0. Five sampled windows covered 5506 unique instruction bytes including artificial play. See [ledger and exact ranges](investigation.md), [routes](scenarios.json), [gameplay](gameplay.md). Reached natural practice and San Diego, artificial Chicago, Australia, trophies and congratulations. Toolkit summary — no toolkit issues found — [report](toolkit-issues.md).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, map.validate OK, [state](state.json) and [current map](../maps/current.json) saved. ROM SHA-256 49ee253ff8092cd1e0924806a6e06c98f44457d462b7ff3ed1c3d9baa9751d07 unchanged. Map SHA-256 601915f185886bc789fd7e218239fb0219b50f102d24dc4acd086aa40a154df4. Next review isolated static entries, BIT overlaps and dispatch boundaries. Full commentary and editorial review remain.

### Round 1 commentary active

Input pass-001, no lead IDs. Current-source verification pending.

### Round 1 commentary handoff — pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Input pass-001, no incoming leads. Output [commentary](../commentary/progress.md) reviewed all 190 regions and 590 units, no readability ranges deferred. Named full control flow, player and audio fields, twenty dispatch tables and shared data, including the BIT alternate entries. [Fresh verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed, [inventory](../commentary/review.json) locations and physical coverage checked. Final editorial audit pending.

Redirect questions [R1-C1 and R1-C2](../commentary/uncertainties.md) concern likely inline pairs decoded as instructions at CPU AF3E and B856. Check indexed reads and branch conditions. Static isolated entries still lack confirmed callers. No change to phase-one map, ROM or toolkit.

### Round 1 redirect active

Input pass-001 with reviewed commentary. Investigate R1-C1, R1-C2, similar seams, isolated entries and dispatch boundaries.

### Round 1 redirect handoff — pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Review](redirect/r1/review.md) and [ready leads](leads.json) R1-C1 and R1-C2 propose PRG1 file 2F4E–2F50 and 3866–3868 half-open, Code to Static Data (four proposed, zero accepted). Indexed consumers and branch flags exclude the decoded fallthroughs. Other indexed bases, 20 dispatch tables, BIT overlaps and isolated entries reviewed without further proposed changes. [Ledger](investigation.md) counts, 190 annotations, 5506 sampled instruction bytes, [scenarios](scenarios.json), [map](../maps/current.json), [state](state.json), [verification](pass-001-verification.json) unchanged. No toolkit issues found — [report](toolkit-issues.md). Next disassembly verify both corrections together, then commentary and redirect. Editorial audit pending.

## Round 2 — disassembly active

Input pass-001. Check R1-C1 and R1-C2 independently. Preserve commentary for carryover.

### Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Both leads](leads.json) verified by branch flags, bounded consumers and independent adjacent entries. See [ledger](investigation.md). R1-C1 file [2F4E,2F50) and R1-C2 [3866,3868) now Static Data. Reused [progression](scenarios.json) through terminal screens, including artificial wins. Sampled execution unchanged at 5506 bytes. Next carry commentary to pass-002, revise both pairs and check shared recovery bytes, then redirect and final editorial review.

Internal coverage checked bytewise across 194 Static regions, no overlap or gaps. Code/data/unknown totals 17935/47617/0. Header 0/16/0, PRG0 3494/4698/0, PRG1 7086/1106/0, PRG2 3689/4503/0, PRG3 3666/4526/0, CHR0–3 each 0/8192/0. map.validate passed. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) share SHA-256 a3b50d725a527cff2779aae6ce1e7967a2ddb066410a88bb8ab10caf454a9890. [Byte-identical verification](pass-002-verification.json) matches original ROM SHA-256 49ee253ff8092cd1e0924806a6e06c98f44457d462b7ff3ed1c3d9baa9751d07. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 commentary active

Input pass-002, R1-C1 and R1-C2 verified, carry over pass-001 review and refresh dependencies.

### Round 2 commentary handoff — pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Current commentary](../commentary/progress.md) covers 194 regions and 592 reviewed units. Preserved [pass-001](round-1/commentary/progress.md), incorporated R1-C1 and R1-C2 and clarified shared recovery bytes. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [Isolated callers and semantic limits](../commentary/uncertainties.md) remain uncertain. No deferred source ranges or new structural questions. Next redirect, then editorial audit.

### Round 2 redirect active

Input pass-002 and refreshed commentary. Reconcile prior verified leads with changed boundaries and dependencies.

### Round 2 redirect handoff — pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

[Review](redirect/r2/review.md) and [checks](redirect/r2/results.txt) confirm 194 Static regions, 17935 code and 47617 data bytes, all 592 units reviewed. [R1-C1 and R1-C2](leads.json) remain verified, four bytes accepted in disassembly. Zero new proposals or changes in redirect. Stack and indirect dispatch review found no supported callers for four isolated entries. [Scenarios](scenarios.json) through artificial ending reused. [State](state.json), [map](../maps/pass-002.json), [verification](../commentary/verification.json) unchanged. [Report](toolkit-issues.md) — no toolkit issues found. Next final editorial audit and verification.

### Round 2 terminal handoff — pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Whole-ROM structural classification complete. Both leads verified, no pending proposals. Store and portable map validated with the configured release binary. [Final editorial review](../commentary/editorial-audit.md) resolved review path prefixes. The [audit](../commentary/audit.json) verified all 194 regions and 592 units and rebuilt the original bytes. [Reading copy](../commentary/reading-after.asm) refreshed from [assembly](../commentary/source/game.asm). No deferred source ranges. [Uncertainties](../commentary/uncertainties.md) include four unconfirmed callers, event prefix and artwork details. Execution sampling covered 5506 distinct instruction bytes including assisted scenarios. See [progression](scenarios.json), [lead history](leads.json) and [final redirect](redirect/r2/review.md). No toolkit issues found — [report](toolkit-issues.md).

[Document selection](../archive-options.json) retains both redirect conclusions and the prior commentary handoff and questions. Only duplicate earlier phase instructions are marked for omission. [Release sources](gameplay.md) disagree across the year boundary. No archive, publication or cleanup performed.
