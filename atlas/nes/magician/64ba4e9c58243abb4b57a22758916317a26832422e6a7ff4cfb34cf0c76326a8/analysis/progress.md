# Disassembly progress

See [final acceptance](#final-acceptance) for the current result. The entries below preserve the two rounds in order.

## Round 1 — disassembly in progress

Input is the initialized NES workspace with no classified checkpoint and no leads. Baseline pending.

## Round 1 — disassembly handoff, pass-001

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

**Incomplete.** Rounding hides three isolated $60 bytes at physical 00746,
04E58 and 0567B. No incoming leads. [Investigation](investigation.md) records
bank contracts, reviewed candidates, corrections, reachability and the precise
redirect questions. [Gameplay research](gameplay.md) and [scenarios](scenarios.json)
cover title through Town, inventory, later areas, boss and artificial epilogue.

Code 35,967 bytes. Non-code 226,190 bytes includes 85,993 Data, 9,125 Text and
131,072 Image. All 1,084 classified regions have structural evidence, with 927
code regions. Full-source commentary and editorial review remain pending.
Trace windows cover 4,480 unique ROM starts spanning 9,222 bytes, of which
3,950 starts spanning 8,127 bytes were seen on unaltered routes. These are
union counts, independent of the canonical listing at overlapping BIT sites.
Zero aggregate drops in retained windows, no event detail retained. A separate
160-frame trace timed out and was discarded.

| Physical PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 6178 | 2013 | 8191 | 1 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 6905 | 1285 | 8190 | 2 |
| 3 | 5595 | 2597 | 8192 | 0 |
| 4 | 4633 | 3559 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 2761 | 5431 | 8192 | 0 |
| 7 | 1033 | 7159 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 2437 | 5755 | 8192 | 0 |
| 15 | 6425 | 1767 | 8192 | 0 |
| iNES header | 0 | 16 | 16 | 0 |
| CHR 0–15, each 8 KiB | 0 | 8192 | 8192 | 0 |

The bank table clips regions to physical ranges, including the contiguous code
crossing PRG 14/15. The [baseline](baseline-verification.json) and
[pass-001](pass-001-verification.json) both rebuilt byte-identically. Internal
map.validate succeeded, map.save to [state](state.json) and map.export to
[current](../maps/current.json) succeeded. The [exact checkpoint map](../maps/pass-001.json)
passed stock validation, generation and verification for
[ca65 source](../generated/pass-001/game.asm). Map SHA-256
0380e89735ce4ce51bfa8832e88ecc4d4e90d574a4c29dec808797079c7e71d0.
ROM SHA-256 64ba4e9c58243abb4b57a22758916317a26832422e6a7ff4cfb34cf0c76326a8.

[Toolkit report](toolkit-issues.md) records one confirmed controller protocol
mismatch and one missing feature for overlapping instruction views. Neither
blocks progress. Use complete buttons arrays and retain alternate entry comments.

## Round 1 — commentary in progress

Pass-001 accepted as incomplete. Independent evidence-range count confirms only $00746, $04E58 and $0567B remain. No input or output lead IDs. Commentary input is pass-001, with BIT alternate entries and uncertain tail bytes noted in investigation.md.

## Round 1 — commentary accepted, redirect in progress

Input and output pass-001 unchanged. [Commentary](../commentary/progress.md)
covers 1,087 scaffold entries and 1,254 distinct units. [Verification](../commentary/verification.json)
passed with a fresh reading copy. Frozen maps match the checkpoint. No lead IDs
changed. Redirect starts from the [three isolated bytes](../commentary/uncertainties.md).

## Round 1 — redirect complete

[r1-tail](redirect/r1-tail/handoff.md) retained verified pass-001 unchanged.
Compared 34 independently supported short exits with the three holes, checked
split selectors, stack behavior and alignment, and visited five additional areas.
Produced tail-patrol, tail-defeat and tail-vertical for independent review.
No claim of execution at any of the three sites.

## Round 2 — disassembly in progress

Input pass-001. Review all three r1-tail leads against their controls.

## Round 2 — pass-002 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete. Current-source commentary and final
editorial audit remain pending. [Investigation](investigation.md#round-2--pass-002)
verifies tail-patrol, tail-defeat and tail-vertical as Static RTS instructions
at file 0567B, 04E58 and 00746. No selector or execution claimed. Preserve that
distinction when replacing the three uncertainty blocks in commentary.
All 1,084 prior regions are unchanged. [Coverage check](r2/report.py)
finds evidence in 1,087 regions, 930 code. Code 35,970 bytes and non-code
226,190 bytes including 85,993 Data, 9,125 Text and 131,072 Image.

| Physical PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| 0 | 6179 | 2013 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 6907 | 1285 | 8192 | 0 |
| 3 | 5595 | 2597 | 8192 | 0 |
| 4 | 4633 | 3559 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 2761 | 5431 | 8192 | 0 |
| 7 | 1033 | 7159 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 2437 | 5755 | 8192 | 0 |
| 15 | 6425 | 1767 | 8192 | 0 |
| Header | 0 | 16 | 16 | 0 |
| CHR 0–15 each | 0 | 8192 | 8192 | 0 |

Reused [saved scenarios](scenarios.json), including five additional area
visits, without unchanged replay. Full r1 traces cover 4,480 starts or
9,222 bytes, including 3,950 natural starts or 8,127 bytes. Additional
summaries retain selected hits only. No newly observed claim made.
[Internal state](state.json) validated before and after annotation. Saved
state, [current export](../maps/current.json) and [pass-002](../maps/pass-002.json)
match SHA-256 7fd1aab57ea916c118357a84aea446bfb02be033e59a698cc3dc20b2aed5efc2.
Stock validation passed. [Generated ca65](../generated/pass-002/game.asm)
[rebuilt byte-identically](pass-002-verification.json). The previous commentary
tree is untouched. [Toolkit issues](toolkit-issues.md) remain one confirmed
controller mismatch and one missing overlapping-view feature, neither blocking.

## Round 2 — commentary in progress

Carry pass-001 review to pass-002 after preserving the old tree. Changed regions are 1085–1087 only. No outstanding ready leads.

## Round 2 — commentary complete

[Pass-002 readability](../commentary/progress.md) covers all 1,087 entries
and 1,254 units. The [prior tree](round-1/commentary/) is preserved.
Three new returns have no demonstrated entry. No new structural questions
or lead changes. [Fresh rebuild](../commentary/verification.json) matched
the original and the reading copy was refreshed. Ready for redirect.

## Round 2 — redirect in progress

Accepted pass-002 commentary. Check the zero complement and all three verified leads for contradictions before final acceptance.

## Round 2 — redirect complete

[Pass-002 check](redirect/r2-check/handoff.md) reconciles every direct
transfer with physical starts, including 61 requiring bank contracts.
No contradiction, unknown bytes or new [leads](leads.json). The three
Static returns retain unproved entry. Existing progression evidence reused.
Ready for coordinator editorial and verification review.

## Final acceptance

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and current-source editorial acceptance
are complete for Magician, US NES. [Pass-002](../maps/pass-002.json) is
unchanged after round 2. Both configured store and map validators returned
success. [Checkpoint verification](pass-002-verification.json) and the
[final audit](../commentary/audit.json) rebuilt byte-identically. The
[reading copy](../commentary/reading-after.asm) matches the reviewed source.
The audit counts 1,830 unit records across 1,087 regions. Units crossing
regions account for the difference from 1,254 distinct units.

[Editorial findings](../commentary/editorial-audit.md) and
[uncertainties](../commentary/uncertainties.md) distinguish the three
inferred exits from actual execution. All [leads](leads.json) verified.
No claim of exhaustive gameplay, natural completion or full semantic recovery.
[Toolkit report](toolkit-issues.md) lists one controller protocol bug and
one missing feature for alternate entries, both with workarounds.

[Archive options](../archive-options.json) retain both redirect plans and
handoffs and the prior commentary findings. Only duplicate round 1 instruction
files are marked for omission. No archive, publication or cleanup performed.
