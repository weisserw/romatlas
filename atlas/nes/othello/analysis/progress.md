# Disassembly progress

Initial state before round 1 was an initialized workspace without a baseline or classified regions.

## Round 1 · Disassembly in progress

Input is initialized workspace 5b580ee1… with no baseline, checkpoint or prior leads. Sequential phase worker assigned.

### Round 1 disassembly · pass-001 verified

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Internal state 405 disjoint Static regions, 14699 Code, 18057 Data, 28 Text, 8192 Image. No gaps. Classified/unknown header 16/0, PRG0 8192/0, PRG1 8192/0, PRG2 8192/0, PRG3 8192/0, CHR 8192/0. PRG code counts 6977,6023,1699,0 respectively. Fixed mapper 0 slots [0,1,2,3]. Baseline verified once. map.validate, save and export succeeded. [pass-001](pass-001-verification.json) generated and verified byte-identical, map SHA256 43c5c1eaff1d71d9a151f496527626157b20272929bf0d02beae33d4a89fb895.

No prior leads. [D1-CFG, D1-ISLAND, D1-DATA, D1-PLAY](investigation.md) verified at the stated structural or scenario scope. [Replay](scenarios.json) includes natural opening and AI reply, artificial slot, Masters' challenge and champion ending. Stack-dependent disconnected code and precise AI table formats retain semantic uncertainty. Next phase should review whole source including those inferred entries. Editorial work and independent review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 commentary in progress

Input pass-001, D1-CFG / D1-ISLAND / D1-DATA / D1-PLAY. Full initial review required.

### Round 1 commentary · C1 verified

[Commentary handoff](../commentary/progress.md) covers all 405 regions, 784 local review units and 40,976 bytes. Classification remains 100% unchanged, including 14,699 code bytes. [Fresh rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No deferred source. [Questions](../commentary/uncertainties.md) for redirect include the ordered fallback, isolated history replay and attribute entry. Independent review and final editorial acceptance pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 redirect in progress

Input pass-001 and C1 verified. Review C1 questions and D1 structural claims.

### Round 1 redirect • R1-001 complete

[Handoff](redirect/R1-001/handoff.md) on pass-001 / C1. 40976 classified, 14699 Code, 18057 Data, 28 Text, 8192 Image, 0 unknown. No classifications proposed or changed. Existing byte-identical verification unchanged. Independent control and consumer checks support D1. Artificial center-only board confirmed one failed fallback traversal. Editorial follow-up includes the shared $E3E7 sound terminator and isolated stack/queue caveats. No natural caller established. [Leads](leads.json) empty. Next independent review and editorial verification. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 · Final editorial acceptance

[Handoff](../commentary/progress.md) incorporates [R1-001](redirect/R1-001/handoff.md), including the shared $E3E7 terminator. [Audit](../commentary/audit.json) passed 405 regions and 785 units, byte-identical rebuild and refreshed [reading copy](../commentary/reading-after.asm). No deferred source, map changes or new toolkit issues. Classification unchanged at 40976/40976, zero unknown. [Residual interpretations](../commentary/uncertainties.md).

### Terminal handoff · whole-ROM structural and editorial acceptance

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Round 1 closes at [pass-001](pass-001-verification.json). D1-CFG, D1-ISLAND, D1-DATA and D1-PLAY were assessed in [R1-001](redirect/R1-001/handoff.md). No ready [leads](leads.json) remain. The R1-001 behavioral findings were incorporated at final acceptance. Static classifications do not assert execution. See [scenarios](scenarios.json) for test scope and [uncertainties](../commentary/uncertainties.md) for caller and interpretation limits.

Coordinator rechecked contiguous evidence-bearing physical ranges, validated both store and portable map with the configured binary, and matched their digests to the checkpoint and frozen baseline. [Final audit](../commentary/audit.json) and [verification](../commentary/verification.json) match current game.asm and original ROM. The refreshed [reading copy](../commentary/reading-after.asm) matches expanded source. Review units cover all 40976 bytes. Archive options retain both redirect documents in addition to the standard set. No unrecognized Markdown remains. No archive or publication performed. [No toolkit issues found](toolkit-issues.md).
