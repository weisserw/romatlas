# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized empty store, no prior checkpoint or lead IDs. Baseline pending.

## Pass 001 — structural classification

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Physical section | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 6559 | 1633 | 8192 | 0 |
| PRG 12 | 518 | 7674 | 8192 | 0 |
| PRG 13 | 6505 | 1687 | 8192 | 0 |
| PRG 14 | 1143 | 7049 | 8192 | 0 |
| PRG 15 | 5277 | 2915 | 8192 | 0 |
| CHR 0–15, each physical 8 KiB | 0 | 8192 | 8192 | 0 |
| Total | 20002 | 242158 | 262160 | 0 |

All 182 annotated regions have evidence. Sum and adjacency checked on the internal store against [current export](../maps/current.json). No residual unknown ranges. Accepted fetch aggregates cover 3891 unique physical instructions and 8041 bytes, including 7175 natural bytes and 866 additional bytes after edits. Mixed code runs use Static provenance, with exact fetch views retained separately. Trace detail capacity zero intentionally drops detail. No aggregate drops in saved samples. An initial 180-frame fully traced step timed out and was replaced by short trace windows. No lead IDs were pending.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) passed validation and byte-identical rebuild. SHA-256 618cc3e839e0747eabc863c41326b309324cfd5d23654f7bfb204264b686f59c. [Checkpoint map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [routes](scenarios.json), [investigation](investigation.md) and [NES-01](toolkit-issues.md) document the phase. Structural classification complete subject to independent review. Editorial readability and full-game fidelity remain unverified.

Practice Brazil, driving, two-player selection, GP name and password, Japan after RAM shortcut, natural Australia, artificial final standings, victory and credits are recorded in [scenarios](scenarios.json). [Investigation](investigation.md) includes dispatch evidence, table checks, static-only entries and review points. No outstanding disassembly leads. Hand off pass-001 to commentary.

## Round 1 — commentary in progress

Input pass-001, verified byte-identical. Classification percentage reported to user. No prior commentary.

## Round 1 — commentary handoff

Input and structure remain pass-001. [Current-source review](../commentary/progress.md) covers all 182 regions, 437 units and 9,565 instructions. [Verification](../commentary/verification.json) passed byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No deferred ranges or lead IDs consumed or produced. [Questions](../commentary/uncertainties.md) include service-marker behavior, password round trip, text window mapping and raster timing. No structural contradictions found. Final editorial audit reserved for acceptance.

## Round 1 — redirect in progress

Input pass-001 and verified round 1 commentary. No queued lead IDs. Check structural assumptions and actionable open questions before final acceptance.

## Round 1 — redirect complete

Input pass-001, no prior leads. [Independent graph audit and experiments](redirect/r01-review/handoff.md) confirm the exact internal partition. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). 20,002 code, 242,158 non-code. No proposals, accepted changes or ready IDs. Course coordinate boundaries, pit trigger, password round trip, IRQ selectors and duplicated gap evidence are ready for editorial review. [Scenarios](scenarios.json) include two artificial tests. Existing [NES-01](toolkit-issues.md) workaround retained, no new issues. Proceed to final editorial audit and verification.

## Round 1 — final editorial acceptance in progress

Input unchanged pass-001, redirect-001 with no structural leads. Reconcile new evidence in commentary and perform final audit.

## Round 1 — editorial acceptance complete

Input pass-001, redirect-001. No map changes or lead IDs. [Editorial review](../commentary/editorial-audit.md) resolved two cross-window call labels and incorporated the redirect findings. [Final audit](../commentary/audit.json) passed 182 regions and 442 units, fresh byte-identical verification and [reading copy](../commentary/reading-after.asm) refresh. All 9,565 instruction sites and 1,773 direct transfer operands checked. No deferred ranges. [Limitations](../commentary/uncertainties.md) concern semantics and reachability.

## Round 1 — terminal handoff, whole-ROM classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The final checkpoint remains [pass-001](pass-001-verification.json). The configured binary validated the internal store and [current map](../maps/current.json). Both match the checkpoint and frozen commentary inputs. The [audit](../commentary/audit.json) covers the current assembly hash and confirms byte identity. The expanded [reading copy](../commentary/reading-after.asm) matches that source. Final checks confirmed all 442 unit anchors and all 1,773 direct transfers. The [redirect conclusions](redirect/r01-review/handoff.md) and [lead record](leads.json) leave no pending structural proposals. No residual ranges require rejection review.

[Archive options](../archive-options.json) preserve the redirect plan and handoff alongside the default documents. No additional scratch Markdown was present. The game description uses the [US release evidence](gameplay.md). No archive or publication was performed. The [input issue](toolkit-issues.md) is a confirmed protocol mismatch with a working alternative. [Execution and interpretation limits](../commentary/uncertainties.md) remain, including artificial late-game tests and unresolved display timing. No claim of full gameplay coverage.
