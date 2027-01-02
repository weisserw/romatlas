# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no baseline or prior leads. Output checkpoint pending.

## Pass 001 — incomplete

ROM classification: 100.00% (393228 / 393232 bytes classified; 4 bytes unknown).

62206 code and 331022 non-code bytes. 1841 regions with evidence, 312 labels. Sampled execution covers 15726 instruction bytes from 7365 physical starts, 3592 on natural routes and 3773 additional after edits. No aggregate drops. Classification and rebuild do not establish editorial completion.

| Physical bank | Code | Data incl. image/text | Unknown |
|---|---:|---:|---:|
| PRG 0 | 4224 | 3968 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 1515 | 6677 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 3631 | 4561 | 0 |
| PRG 6 | 6976 | 1212 | 4 |
| PRG 7 | 7646 | 546 | 0 |
| PRG 8 | 2531 | 5661 | 0 |
| PRG 9 | 4775 | 3417 | 0 |
| PRG 10 | 5165 | 3027 | 0 |
| PRG 11 | 5526 | 2666 | 0 |
| PRG 12 | 7312 | 880 | 0 |
| PRG 13 | 4322 | 3870 | 0 |
| PRG 14 | 2860 | 5332 | 0 |
| PRG 15 | 5723 | 2469 | 0 |
| Header | 0 | 16 | 0 |
| CHR pages 0–255, each | 0 | 1024 | 0 |

No incoming lead IDs. See [handoff](pass1/handoff.md), [instruction paths](pass1/paths.tsv), [data checks](pass1/data-check.tsv), [routes](scenarios.json) and [gameplay](gameplay.md). Only physical [0xC744,0xC747) and [0xD5BC,0xD5BD) remain unresolved. These bank 6 gaps resemble return stubs but lack independent role evidence. Investigate comparable routines and indirect entry conventions before accepting.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal validation succeeded before [save](state.json) and [export](../maps/current.json). [Checkpoint map](../maps/pass-001.json) SHA256 c7df740cf5f3a66e4574902d985ee7f20021682475ac4bc3b11cfcaf5f4993c0 rebuilt from [assembly](../generated/pass-001/game.asm) to eeac6bfc343376fc791a9d4957a6ba53e14696c732479c24236a71d3e7102303. [Toolkit issues](toolkit-issues.md) has one confirmed input protocol bug, no blockers.

## Round 1 — commentary active

Input pass-001. No incoming lead IDs. Full first review pending.

## Round 1 — commentary reviewed

Pass-001 to [local commentary](../commentary/handoff.md). All 1,843 regions have review notes, including both unknowns. [Reading examples and scope](../commentary/progress.md), [byte-identical verification](../commentary/verification.json), [redirect questions](../commentary/uncertainties.md). No leads consumed or produced. No classification changes. Final editorial audit pending.

## Round 1 — redirect active

Input pass-001 and reviewed commentary. Coordinator traced StepReachLine through signed deltas, error and termination, ResolveMetatile through nibble masks and quad addressing, and StepLargeShot through sprite emission. Commentary clarified direction fields and reverified. No lead IDs pending. Review both residuals.

## Round 1 — redirect reviewed

[Plan](redirect/r1-tails/plan.md), [checks](redirect/r1-tails/check.txt), [handoff and rejection review](redirect/r1-tails/handoff.md). Pass-001 unchanged, 393228 classified, four unknown. [R1-hit-zero](leads.json) proposes three static bytes after comparing collision callers and homologous result exits. The remaining single byte has no differentiating operation or homologous slot. No new execution, edits to maps or toolkit findings.

## Round 2 — disassembly active

Input pass-001 and R1-hit-zero. Review independently, preserve existing broad progression and rejection evidence.

## Pass 002 — incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

62209 code and 331022 non-code bytes. All 1842 regions have evidence, 313 labels. Unchanged sampled execution covers 15726 bytes at 7365 physical starts, 3592 natural and 3773 additional after edits.

| Physical bank | Code | Data incl. image/text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 4224 | 3968 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 1515 | 6677 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 3631 | 4561 | 0 |
| PRG 6 | 6979 | 1212 | 1 |
| PRG 7 | 7646 | 546 | 0 |
| PRG 8 | 2531 | 5661 | 0 |
| PRG 9 | 4775 | 3417 | 0 |
| PRG 10 | 5165 | 3027 | 0 |
| PRG 11 | 5526 | 2666 | 0 |
| PRG 12 | 7312 | 880 | 0 |
| PRG 13 | 4322 | 3870 | 0 |
| PRG 14 | 2860 | 5332 | 0 |
| PRG 15 | 5723 | 2469 | 0 |
| CHR pages 0–255, each | 0 | 1024 | 0 |

Verified [R1-hit-zero](leads.json) as Static code at [C744,C747), PRG 6 $8734, effective [6,7,14,15]. [Handoff](pass2/handoff.md) and [checks](pass2/applied.txt) confirm complementary Z result, return frame, independent bounds and 13 comparable branch targets. No demonstrated entry. Only [D5BC,D5BD) at $95AC remains ambiguous between a redundant return and residue. Reuse [rejection review](redirect/r1-tails/handoff.md) and [progression](scenarios.json). No new runtime trials or editorial claims.

Validated [state](state.json) and [export](../maps/current.json). [Checkpoint](../maps/pass-002.json) SHA256 b97fd44a5e0778b38792139b8895bbf3543ed90ec02fcbb96e8fb71c4920516a [rebuilt](../generated/pass-002/game.asm) [byte-identically](pass-002-verification.json) to eeac6bfc343376fc791a9d4957a6ba53e14696c732479c24236a71d3e7102303. [Toolkit report](toolkit-issues.md) has one confirmed input bug NES-01, no blockers or new findings.

## Round 2 — commentary active

Input pass-002 following acceptance of R1-hit-zero. Carry unaffected review forward from round 1.

## Round 2 — commentary reviewed and redirect active

[Commentary handoff](../commentary/handoff.md) on pass-002. Verified byte-identical, full inventory carried with changed hit fragment reviewed. Coordinator checked projected bounds, saturation, family dispatch, multipart damage and zero-result exit. No new leads. Redirect input pass-002, residual D5BC and previous rejection record.

## Round 2 — redirect incomplete

[Plan](redirect/r2-exits/plan.md) and [rejection review](redirect/r2-exits/handoff.md) on unchanged pass-002. 393231/393232 classified. Only physical [D5BC,D5BD), PRG 6 $95AC in [6,7,14,15] remains unresolved. The limiting branch at $962A selects $9634. No distinct placement or result contract comparable to verified R1-hit-zero. [Empty redirect result](leads.json), no runtime replay, no new toolkit findings. [NES-01](toolkit-issues.md) remains nonblocking.

## Round 2 — terminal incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

[Coordinator rejection review and final handoff](terminal.md) accepts the pass-002 stop after both redirects. R1-hit-zero verified, no pending leads. [Current commentary audit](../commentary/audit.json) passed with fresh byte-identical rebuild. Store and portable map revalidated. [Options](../archive-options.json) retain phase handoffs, research plans and final decisions. Only superseded instruction copies omitted. No archive run.

## Round 3 — pass-003 disassembly complete under the [batch exception](pass3/handoff.md)

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

**Authorization.** Before editing, I checked the ROM identity and confirmed that state and current export matched pass-002 byte for byte. The physical complement was exactly `[[54716,1]]`, one byte within the ten-byte limit. The user's batch exception applies only to [54716,54717) = [0xD5BC,0xD5BD), PRG 6 CPU $95AC in [6,7,14,15]. I used map.annotate to assign unlabeled generic Data, Manual provenance, confidence 0.0, meaning unknown. All 1,842 previous regions remain unchanged.

**Evidence.** The [pass-002 review](terminal.md) found that $9581 branches to $95AD and the retirement path returns at $95AB. The intervening $60 could be a second RTS or residue. Structural proof still covers 393,231 bytes. Only the exception accounts for the last byte. No reachability claim or new investigation. [R1-hit-zero](leads.json) remains verified with no pending leads. The prior execution sample remains 7,365 starts, 3,592 natural.

**Verification.** All 1,843 regions cover 62,209 code and 331,023 data bytes without gaps or overlaps. Internal validation passed before and after annotation. The [saved state](state.json), [validated export](../maps/current.json) and [pass-003 map](../maps/pass-003.json) match SHA256 e8c32ef367edc976f039e690ec3d830198c83f17bf85df7ee4bf5bc0721cfe9e. [Generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). [NES-01](toolkit-issues.md) remains nonblocking. No new toolkit findings.

| Physical bank | Code | Data including image/text | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 4224 | 3968 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 1515 | 6677 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 3631 | 4561 | 0 |
| PRG 6 | 6979 | 1213 | 0 |
| PRG 7 | 7646 | 546 | 0 |
| PRG 8 | 2531 | 5661 | 0 |
| PRG 9 | 4775 | 3417 | 0 |
| PRG 10 | 5165 | 3027 | 0 |
| PRG 11 | 5526 | 2666 | 0 |
| PRG 12 | 7312 | 880 | 0 |
| PRG 13 | 4322 | 3870 | 0 |
| PRG 14 | 2860 | 5332 | 0 |
| PRG 15 | 5723 | 2469 | 0 |
| CHR pages 0–255, each | 0 | 1024 | 0 |

## Round 3 — commentary accepted and redirect closure active

[Pass-003 commentary](../commentary/handoff.md) reviewed all 1,843 regions and 2,517 unit records. The [verification](../commentary/verification.json) matched the original after clarifying camera alignment and X-limit closing in ActiveActor. Coordinator checked the mode bit, timer paths, range test, packed shot records and metatile masks in the reading copy. [Round 2 retained](round-2/commentary/handoff.md). No lead consumed or produced. Redirect limited to closure on unchanged pass-003 under the user exception.

## Round 3 — redirect closed

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Closure](redirect/r3-closure/handoff.md) checked all 1,843 sorted intervals against pass-003. The prior rejection review stands. Only physical [54716,54717) uses Manual Data without structural proof. No new methods, experiments or proposals. [R1-hit-zero](leads.json) remains verified, zero leads ready. Final editorial audit pending.

## Round 3 — terminal acceptance under the one-byte exception

[Final conclusions](final.md) supersede the pending audit. [Strict audit](../commentary/audit.json) passed with a fresh byte-identical verification and refreshed reading copy. Store and portable map validated again. No change to pass-003, execution scope or leads. [Document selection](../archive-options.json) retains the exception, phase results and both earlier commentary histories. Only superseded instructions omitted. Free disk 19 GiB, scratch 1.1 MiB. No archive run.
