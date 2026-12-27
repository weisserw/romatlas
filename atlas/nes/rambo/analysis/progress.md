# Disassembly progress

At initialization — Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no checkpoint or incoming leads.

## Pass 001 • Rambo NES • incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

One physical byte remains unresolved, despite rounding. [Internal map](state.json) has 522 evidence-bearing entries, 69 labels. Editorial review pending. Counts below use disjoint physical intervals including header, and group image/text with data.

| PRG 8 KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 through 9 each | 0 | 8192 | 0 |
| 10 | 4300 | 3892 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 76 | 8116 | 0 |
| 13 | 7926 | 266 | 0 |
| 14 | 7826 | 365 | 1 |
| 15 | 6582 | 1610 | 0 |
| Total | 26710 | 104377 | 1 |

The [baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both rebuilt byte-identically. map.validate succeeded before save and export. [Current](../maps/current.json) equals [pass-001](../maps/pass-001.json), SHA256 374415b0cef20891ae4cb3441e176604adb002df5eef0bcb8582ebfc0dafebaf. [Generated assembly](../generated/pass-001/game.asm) has no generation diagnostics. Input SHA256 remains b9c0530abaad9ab98a714f03aa5aa2e135fed82f2f2f990da62d9e9505e78cb3.

Execution is separate. [Routes](scenarios.json) and [gameplay notes](gameplay.md) document the title and both choices, mission-code entry, natural prison briefing, helicopter landing and movement at base, RAM-assisted water area, final helicopter fight, return and closing scene through THE END. Trace windows yielded 3763 natural starts spanning 7766 bytes and 4805 edited starts spanning 9858 bytes. Union 5617 starts spanning 11581 bytes. Aggregate drops zero. Detail intentionally discarded, see d1/*.summary, physical contexts in d1/*.ctx. All starts also fit the independent static graph. Observed annotations represent natural instructions only (7760 bytes after selecting the longer view at overlaps). Edited execution carries no natural reachability claim. No inherited leads. [Toolkit report](toolkit-issues.md) has one confirmed input-parameter issue, NES-01, worked around with complete button arrays. No blocker.

Redirect question is physical $1C4CA, CPU $C4BA in bank 14. The $C4B6 scene call returns to $C4B9 RTS. A second $60 follows before a separately called routine at $C4BB. No direct edge, trace hit or literal $C4BA word found. The other fixed-bank double RTS at $D71D/$D71E has explicit conditional branches to the second return. Test for a computed or stacked return convention, or evidence of a separate stub or boundary byte. The one-byte decode and adjacency do not distinguish these. No need to replay routes without a new discriminator.

## Round 1 — commentary active

Input pass-001 verified, no lead IDs consumed or produced. One ambiguous byte at $1C4CA.

## Round 1 commentary complete on pass-001

[Handoff](../commentary/progress.md) covers 26,710 bytes of code and 104,377 classified non-code bytes. All 523 inventory entries reviewed, including the [single opaque byte](../commentary/uncertainties.md) at physical $1C4CA. Classification remains 131087/131088. No lead IDs consumed or produced. No deferred classified source. [Fresh verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Map and state unchanged. Existing [NES-01](toolkit-issues.md) unaffected, no new toolkit issues. Independent editorial acceptance remains pending. Redirect should test a precise dispatch or return contract for $C4BA before inferring an extra stub. See the [scene call](../commentary/source/game.asm#L8080) and [explicit second return comparison](../commentary/source/game.asm#L10792).

## Round 1 redirect on pass-001 • incomplete

[Exact ledger and rejection review](redirect/r1-return/review.md), [audit results](redirect/r1-return/results.txt), [leads](leads.json). No incoming IDs. Added r1-return-entry and r1-boundary-data as blocked history, none ready. Proposed 0 bytes, accepted 0. The remaining physical $1C4CA in fixed bank 14 ($C4BA) could be an extra return or a boundary byte. Known stack flow balances, directory domains provide no target and the inventory lookup would require an unsupported index. No further productive discriminator identified. Prior per-bank totals and execution coverage unchanged. No new gameplay or source changes. [Pass-001 verification](pass-001-verification.json) retained. [NES-01](toolkit-issues.md) remains one confirmed bug with workaround, no new issues or blockers. Pending coordinator review.

## Final editorial acceptance on pass-001

[Editorial findings](../commentary/editorial-audit.md), [review](../commentary/review.json), [final audit](../commentary/audit.json) and [refreshed reading copy](../commentary/reading-after.asm). The audit passed for 523 regions and 779 unit records, with a fresh byte-identical verification. Corrected shared field aliases, actor initialization, projectile semantics and the unknown boundary note after redirect. Map and state hashes unchanged. Classification still incomplete by one byte at $1C4CA. No new toolkit issues.

## Round 1 terminal handoff — incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

The [coordinator decision](handoff.md) accepts the [rejection review](redirect/r1-return/review.md) after reproducing its primary checks. Both [lead IDs](leads.json) remain unresolved, with no ready proposal or improved test. Final checkpoint pass-001 unchanged. Configured store and portable map validation passed. Source hashes match the [editorial audit](../commentary/audit.json) and [verification](../commentary/verification.json). The [document selection](../archive-options.json) retains both redirect records, the pass results and coordinator decision in addition to automatic documents. No scratch Markdown required omission. Archive and publication were not performed.

## Pass 002 • Round 2 disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes the user's batch exception. Structural evidence still covers 131,087 bytes. Before editing, independent interval checks of the saved state and exported map both gave exactly `[[115914,1]]`. Only physical [0x1C4CA,0x1C4CB), fixed PRG bank 14 at CPU $C4BA, received generic Data via map.annotate (Manual, ID 663, confidence 0, unlabeled, unknown meaning). The [prior review](redirect/r1-return/review.md) found a balanced scene return at $C4B9 and a separate transition at $C4BB. Dispatch and inventory checks could not distinguish an extra RTS from a boundary byte. Both [leads](leads.json) r1-return-entry and r1-boundary-data remain blocked as structural hypotheses. No new research, gameplay or reachability claim. Execution coverage remains 11,581 distinct bytes.

| PRG bank | Code | Data including fallback | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0–9 and 11 each | 0 | 8192 | 0 |
| 10 | 4300 | 3892 | 0 |
| 12 | 76 | 8116 | 0 |
| 13 | 7926 | 266 | 0 |
| 14 | 7826 | 366 | 0 |
| 15 | 6582 | 1610 | 0 |
| Total | 26710 | 104378 | 0 |

All 522 prior regions match pass-001. The 523 regions are disjoint and cover the file. Internal validation passed before and after annotation. Saved state, [export](../maps/current.json) and [pass-002](../maps/pass-002.json) share SHA256 f90cd7596547cf4510b7a7354d56a7bc0896bee4d6d50444a7d50036a1e14c6b. Portable validation passed and the [fresh assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). [NES-01](toolkit-issues.md) remains a confirmed bug with a workaround. No new issues or blockers. Commentary should retain the explicit uncertainty when updating to pass-002.

## Round 2 commentary complete on pass-002

[Handoff](../commentary/progress.md) covers all 523 regions and 779 unit fragments. Preserved [round 1](round-1/commentary/progress.md), reconciled all physical ranges and updated the [manual Data exception](../commentary/source/game.asm#L8096). Classification covers 131,088 bytes including one unresolved meaning by exception. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No deferred ranges, new toolkit issues or lead changes. Both earlier structural hypotheses remain blocked. Final editorial acceptance pending after redirect.

## Round 2 redirect closure on pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Checked contiguous coverage and equality with the current map. All 522 prior regions match pass-001. Only region 663, physical [115914,115915) in fixed bank 14 at $C4BA, adds Manual Data by user exception. The [source change](../commentary/source/game.asm#L8096) is comment-only. Input and source hashes match the [byte-identical rebuild record](../commentary/verification.json).

Reused the [rejection review](redirect/r1-return/review.md) after checking its [results](redirect/r1-return/results.txt). Balanced returns at $C4B9 and no matching dispatch target leave an independent RTS unproven. The unsupported inventory index and isolated byte provide no positive boundary pattern. Meaning and reachability remain unresolved. The [remaining questions](../commentary/uncertainties.md) supply no new test. No gameplay replay or changes to coverage, map, source or toolkit. [r2-closure](leads.json) retains r1-return-entry and r1-boundary-data as blocked history. No added, updated or ready IDs, zero bytes proposed or accepted in redirect. No further disassembly indicated. Final editorial acceptance pending.

## Round 2 terminal handoff on pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Decision](handoff.md#round-2-terminal-decision-on-pass-002) under the explicit exception for `[[115914,1]]`. Structural evidence covers 131,087 bytes. The Manual Data fallback remains ambiguous between an extra RTS and a boundary byte. No further lead changes. The configured store and portable map validators passed. The [checkpoint](pass-002-verification.json) and [strict editorial audit](../commentary/audit.json) rebuilt byte-identically. All 523 regions and 779 unit fragments passed with no pending records. [Reading copy](../commentary/reading-after.asm) verified against source. [NES-01](toolkit-issues.md) remains the only confirmed bug, with a workaround and no blocker.

Checked the toolkit document-selection contract. [Archive options](../archive-options.json) retain the fallback record and verified game profile. All 20 Markdown files accounted for, including seven explicit selections and three omitted duplicate round 1 instructions. No archive, cleanup or publication performed.
