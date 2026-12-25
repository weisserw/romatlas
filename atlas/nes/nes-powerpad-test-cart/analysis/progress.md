# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly complete, commentary pending

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Restored empty store, verified [baseline](baseline-verification.json), then validated [state](state.json) and [pass-001](../maps/pass-001.json). All 57 regions carry Static evidence. [Generated source](../generated/pass-001/game.asm) rebuilt [byte-identically](pass-001-verification.json). No lead IDs consumed or produced.

| File range inclusive | Code | Data including image | Padding | Unknown |
|---|---:|---:|---:|---:|
| 0000–000F header | 0 | 16 | 0 | 0 |
| 0010–200F PRG 0 | 1257 | 754 | 6181 | 0 |
| 2010–400F PRG 1 | 1257 | 754 | 6181 | 0 |
| 4010–600F CHR | 0 | 8192 | 0 | 0 |

[Investigation](investigation.md) covers vector discovery, isolated helpers, stream parsing and duplicate banks. [Scenarios](scenarios.json) reached startup naturally (182 starts, 388 bytes) and both diagnostic results artificially (combined union 521 starts, 1128 bytes). [Toolkit issues](toolkit-issues.md) records one missing feature, Power Pad input, blocking natural peripheral testing only. No bugs identified.

Handoff to commentary for full source review including both physical PRG copies. Keep absolute calls in bank 1, distinguish the isolated stack helper's inferred contract from any caller claim, and keep simulated contacts separate from natural coverage. Structural mapping complete. Editorial and final acceptance still pending.

## Round 1 commentary complete

[Commentary handoff](../commentary/progress.md) covers 57 regions and 127 units, no readability backlog. [Reading copy](../commentary/reading-after.asm) refreshed after byte-identical verification. [Uncertainties](../commentary/uncertainties.md) concern reachability and hardware behavior. No new structural leads. Ready for redirect, final audit pending.

## Round 1 redirect complete

[Redirect 001](redirect/001/result.md) checked pass-001 against the internal store, stack and branch contracts, stream lengths, contact serial order and saved button history. No map or source change. [Verification](pass-001-verification.json) unchanged. 24,592 classified, 0 unknown, 0 proposed. [Leads](leads.json) empty. Reused both artificial diagnostic completions. [NES-01](toolkit-issues.md) remains the only toolkit finding. Hardware and caller limits recorded separately. Proceed to coordinator editorial audit.

## Round 1 terminal handoff

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

The input and output checkpoint for commentary and redirect was [pass-001](../maps/pass-001.json). No lead IDs consumed or produced. [Redirect 001](redirect/001/result.md) confirmed the complete partition. No further structural changes or open leads. The [final editorial review](../commentary/editorial-audit.md) applied button, signature, pulse and stack clarifications and corrected inventory paths. [Audit](../commentary/audit.json) passed 57 regions and 127 units, rebuilt byte-identically and refreshed the [reading copy](../commentary/reading-after.asm). Whole-ROM structural and editorial work complete. Natural execution remains limited to 388 bytes. Both diagnostic results used artificial inputs. [NES-01](toolkit-issues.md) limits peripheral testing only. No physical pad, audible feedback or isolated helper reachability claim. Local handoff ready for archive. No archive or publication performed.
