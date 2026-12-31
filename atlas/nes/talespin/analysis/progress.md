# Disassembly progress

Initial workspace record — Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no input checkpoint or leads. Baseline pending.

## Pass 001 disassembly — incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Internal [state](state.json) and [current map](../maps/current.json) validated. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) rebuilt byte-identically against SHA-256 4d5071d720cc02d5219671ed13e12ee503388b43d65c91fc51a3cc44e2e5b307. [Frozen map](../maps/pass-001.json) SHA-256 3e6d44cffc76b9621399adfb43588c57f7f0c77f0ae3dd9378ddfefd9b309d75. [Assembly](../generated/pass-001/game.asm). All 916 regions have evidence, 124 have labels. Full-source commentary pending. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

8 KiB storage banks. Data includes image pages. Observed counts complete instruction bytes for 2976 unique physical opcode starts from sampled natural and edited routes combined. Static confidence .98, observed 1.0. Counts deduplicated by physical offset.

| Storage | Code | Data | Classified | Unknown | Observed |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 01 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 02 | 7239 | 953 | 8192 | 0 | 285 |
| PRG 03 | 63 | 8129 | 8192 | 0 | 0 |
| PRG 04 | 1250 | 6942 | 8192 | 0 | 70 |
| PRG 05 | 2064 | 6128 | 8192 | 0 | 193 |
| PRG 06 | 2239 | 5953 | 8192 | 0 | 1192 |
| PRG 07 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 08 | 859 | 7333 | 8192 | 0 | 136 |
| PRG 09 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 10 | 493 | 7699 | 8192 | 0 | 389 |
| PRG 11 | 8 | 8184 | 8192 | 0 | 0 |
| PRG 12 | 7144 | 1048 | 8192 | 0 | 367 |
| PRG 13 | 7065 | 1127 | 8192 | 0 | 30 |
| PRG 14 | 7285 | 907 | 8192 | 0 | 1726 |
| PRG 15 | 5141 | 3050 | 8191 | 1 | 1676 |
| CHR 00 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |
| Whole image | 40874 | 221285 | 262159 | 1 | 6064 |

No incoming leads. [Scenarios](scenarios.json) and [gameplay](gameplay.md) record progression and route-specific gains. [Vector probe](pass1/vectors.json), [control flow](pass1/walk.py) and [boundaries](pass1/build.py) support [annotations](pass1/candidates.json). See [investigation](investigation.md) for contracts. Sole residual [0x1F2CB,0x1F2CC), fixed PRG 15 CPU $F2BB. Redirect should test indirect or split-address users of this isolated byte and review mask indexing. Rounded percentage does not imply completion.

## Round 1 — commentary active

Disassembly ended incomplete at pass-001, byte-identical. No lead IDs exchanged. Commentary input pass-001, sole unresolved byte at physical 0x1F2CB.

## Round 1 — redirect active

[Commentary handoff](../commentary/progress.md) on pass-001 passed byte-identical verification, 917 entries including the explained unknown. Coordinator checked the corrected collision nibble and quadrant palette loop, decimal shop borrow and multipart encounter branches in the reading copy. Numeric case names checked against actual comparison constants. No incoming lead IDs. [Questions](../commentary/uncertainties.md) include a possible stage-nine alias and split return checks. Frozen map unchanged.

## Round 1 redirect handoff — incomplete

Pass-001 unchanged. [Plan](redirect/r1/plan.md) and [rejection review](redirect/r1/review.md) cover the exact internal complement [0x1F2CB,0x1F2CC) in fixed bank 15 at $F2BB. The shop grid has no E material. No supporting split, biased return or fifth mask. [Lead pass r1](leads.json) added and updated no IDs. Zero bytes proposed or accepted. 262159 / 262160 classified. [Boss visit](scenarios.json) added 244 artificial physical opcode starts to the research sample, all in existing code. Existing map provenance and verification unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Coordinator review pending.

## Round 1 — terminal decision and final editorial acceptance in progress

I accept the [r1 rejection review](redirect/r1/review.md). Checked [static evidence](redirect/r1/static.txt), [split dispatch comparisons](redirect/r1/compare.txt), scripts, source and ROM. The four groups end with F0 F0 0F 0F. Extending to 60 would discard parts of both nibbles. A stale horizontal probe could misindex adjacent groups but provides no coherent fifth operation. Independently enumerated all 256 quadrant selections of screen 16 hex from file 0x550 through the selector-zero block and property planes. Only 0 and 1 occur, so the E0 test fails before a scene-nine replacement could read this byte regardless of the saved bits. This rules out that route alone. Standalone returns at 1:8180 and 6:8376 have repeated table targets, whereas the masks here supply no such anchor. The actual calls enter one byte later. Neither legal decoding nor extrapolating data across a single unrelated value discriminates the roles. No further supported test or ready lead. Preserve the residual even though this workflow can terminate. Final editorial audit requested on unchanged pass-001.

## Round 1 — terminal incomplete handoff

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

The percentage rounds up. Physical 0x1F2CB, fixed bank 15 at $F2BB, remains unknown. The [rejection review](redirect/r1/review.md) stands. No ready [leads](leads.json) or pending phase work. Reopen for a new supported address construction, a wider repeated structure encompassing the byte or a distinguishing trace. Pass-001 is the final unchanged [checkpoint](pass-001-verification.json). Store and portable map validation both passed. Physical partition checked with no overlap, 40,874 code bytes, 90,213 other data bytes and 131,072 CHR bytes. The [scenarios](scenarios.json) distinguish edited gameplay from natural input. Observed sample grew from 2,976 to 3,220 opcode starts, without changing map provenance.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 917 regions and 1,350 units. [Verification](../commentary/verification.json) rebuilt byte-identically. Source hash matches the audit and the [reading copy](../commentary/reading-after.asm) matches the assembly inside its wrapper. The frozen state and map match pass-001. [Uncertainties](../commentary/uncertainties.md) remain. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the redirect plan and review in addition to the standard documents. No disposable Markdown remained to designate. Game metadata passed the NES text check. No archive, cleanup or publication performed. Disk at handoff had 20 GiB free and 4 KiB in scratch.

## Round 2 disassembly — pass-001 to pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the explicit user batch authorization only. Evidence-backed classification remains 262159 bytes. The sole Manual exception covers 1 byte. Independent physical partition checks on state and export confirmed the entire prior unknown complement was exactly `[[127691,1]]` (decimal offset and length), within the 10-byte limit. Region 917 covers [127691,127692), hex [0x1F2CB,0x1F2CC), fixed PRG 15 at $F2BB with banks [null,null,14,15]. Applied generic Data via map.annotate with zero structural confidence. Meaning and reachability unknown. The [accepted r1 review](redirect/r1/review.md) leaves a trailing constant and standalone RTS plausible. No new research, gameplay, or [leads](leads.json) consumed or produced.

All 916 earlier regions preserved. Pass 001 bank counts above stand except PRG 15 now has 5141 code, 3051 data including 1 Manual, and 0 unknown. Totals are 40874 code (6064 Observed), 90214 data including header and exception, 131072 CHR. No execution gain. Internal validation passed. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) match. [Verification](pass-002-verification.json) validated the map and rebuilt [assembly](../generated/pass-002/game.asm) byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary review pending on pass-002.

## Round 2 — commentary active

Input pass-002, no lead IDs. Only region 917 changed the physical inventory. Preserve the pass-001 review under analysis/round-1/commentary and recheck the surrounding boundaries on the new baseline. The round 1 rejection remains applicable to the structural question.

## Round 2 — redirect closure on pass-002

[Commentary](../commentary/progress.md) and [strict audit](../commentary/audit.json) passed. The 917 regions cover all 262160 bytes without overlap or gaps. Residuals `[]`. The sole user-authorized Manual Data exception `[[127691,1]]` leaves meaning and reachability unknown. The [r1 rejection](redirect/r1/review.md) stands. No research reopened. [Round 2](leads.json) added or updated no leads, proposed and accepted zero new bytes, and leaves no ready leads.

## Round 2 — terminal coordinator handoff on pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence covers 262159 bytes. Only the user-authorized Manual Data exception at decimal `[[127691,1]]` completes the map. The $60 at $F2BB could still be an isolated RTS or separate constant. See the [retained conclusions](investigation.md) and [prior rejection](redirect/r1/review.md). No new execution or lead IDs. Commentary and redirect both entered and left on [pass-002](pass-002-verification.json).

Verified that all 916 earlier regions remain unchanged. State, portable map, checkpoint map and frozen commentary inputs share SHA-256 2e4ac3571479816c53bf025be601c4139dfc6d52d64a71809594a33e9510ae81. Store and map validation passed. The [strict audit](../commentary/audit.json) after redirect accepted 917 regions and 1350 units and [rebuilt](../commentary/verification.json) the original SHA-256 4d5071d720cc02d5219671ed13e12ee503388b43d65c91fc51a3cc44e2e5b307. Checked the [reading copy](../commentary/reading-after.asm) against the audited source. PayPrice explains borrowing across spaced digits. ExpandNextQuadrant now explains bottom-first collision packing and palette shifts. ReplaceTile traces the queue through cache edits. DefeatBoss separates stage palette paths from shared cleanup. [Editorial review](../commentary/editorial-audit.md) closed the current backlog. [Uncertainties](../commentary/uncertainties.md) remain.

[Archive options](../archive-options.json) preserve the exception and verified game profile. The five additional documents retain the prior commentary conclusions and redirect plan and review. Only the three superseded instruction copies are designated for omission. No archive, cleanup or publication performed. At handoff 20 GiB free and 4 KiB scratch. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
