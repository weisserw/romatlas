# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect r1-tails, pass-001

[Complement and comparisons](redirect/r1-tails/check.txt) confirm both bank 6 gaps above. [Review](redirect/r1-tails/handoff.md) combines caller result tests with repeated return layouts. [R1-hit-zero](leads.json) proposes C744–C747 as static code. D5BC–D5BD remains ambiguous after type, timer, partner, paired return and data checks. No map changes or reachability claims.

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
