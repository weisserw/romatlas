# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized mapper 7 workspace without a baseline or prior checkpoint. No incoming leads. Output checkpoint and verification pending.

## Round 1 disassembly handoff — pass-001, incomplete

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

Internal map has 375 disjoint annotated regions, every one with structural evidence. Code 15,258 bytes, non-code 115824 including header, text and padding. No editorial review yet. Observed instruction starts 2393, of which 1188 natural and 1205 additional in assisted windows. No reachability inferred for static code.

| Physical bank | Code | Other classified | Total classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 6444 | 1742 | 8186 | 6 | 2250 |
| 1 | 4215 | 3977 | 8192 | 0 | 981 |
| 2 | 956 | 7236 | 8192 | 0 | 530 |
| 3 | 428 | 7764 | 8192 | 0 | 375 |
| 4 | 1038 | 7154 | 8192 | 0 | 435 |
| 5 | 82 | 8110 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 416 | 7776 | 8192 | 0 | 60 |
| 8 | 418 | 7774 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 88 | 8104 | 8192 | 0 | 0 |
| 12 | 1109 | 7083 | 8192 | 0 | 488 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 0 | 8192 | 8192 | 0 | 0 |
| 15 | 64 | 8128 | 8192 | 0 | 8 |

- No incoming leads. Verified raw baseline once. [Pass verification](pass-001-verification.json) records byte identity, ROM and map SHA-256 for [pass-001](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). Internal map.validate OK, saved state.json and exported ../maps/current.json. Input untouched.
- [Scenarios](scenarios.json) and [gameplay](gameplay.md) document natural setup and clue, assisted Double Jeopardy, Daily Double, Final Jeopardy and winner. [Evidence notes](d1/notes.md) cover bank contracts, discovery, inference limits and residual. No pending productive gameplay shortcut for the unresolved controller-adjacent fragment.
- Exact unknown complement [0x0FFB,0x1001) in PRG bank 0, CPU $8FEB–$8FF0. Review the setter apart from the orphan RTS. Next phase is full commentary, then redirect. no toolkit issues found ([report](toolkit-issues.md)). No blockers for commentary.

## Round 1 — commentary active

Input pass-001, verified and matched to current export. No lead IDs consumed or produced by disassembly. Full readability and fresh verification pending.

## Round 1 commentary handoff — pass-001

[Current-source review](../commentary/progress.md) complete for all classified bytes and the explained gap. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No map, state, scenario or coverage changes. Final audit reserved. No toolkit issues found ([report](toolkit-issues.md)).

Redirect should assess the lone return at 0x0FFB separately from [0x0FFC,0x1001), page zero, as described in [uncertainties](../commentary/uncertainties.md). No additional unknown span or code/data contradiction found. The page-one resource at physical [0x9DC6,0x9EBD) is a pair of decoding trees copied to RAM by [InstallTrees](../commentary/source/game.asm#L8450). Source uses DecodeTrees instead of PanelTileRuns and PoseHandlers for the portrait dispatch. Both remain data. No lead IDs added.

## Round 1 — redirect active

Input verified pass-001 with reviewed commentary, no prior lead IDs. Check the six-byte gap and map evidence corrections raised above.

## Round 1 redirect handoff — pass-001 incomplete

[Plan](redirect/r1/plan.md), [primary checks](redirect/r1/result.txt), [review](redirect/r1/review.md) and [lead recipes](leads.json). Split dispatch and indexed RAM analysis did not establish entry. Local setter comparisons and independent endpoint support R1-SET for review (5 bytes). R1-RET remains blocked (one byte). Batch R1-TREE, R1-POSE and R1-TEXT with setter to correct five Data regions. No other productive lead identified. All six bytes remain unknown pending disassembly. Counts, verification, commentary and scenarios unchanged. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — disassembly active

Input pass-001. Evaluate R1-SET, R1-TREE, R1-POSE and R1-TEXT from r1, preserving the separate R1-RET assessment.

## Round 2 disassembly handoff — pass-002, incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

All 376 internal regions carry evidence. Code 15263, other classified 115824 including header. Execution coverage unchanged at 2393 instruction starts (1188 natural plus 1205 assisted). Reused [scenarios](scenarios.json) through the [winner](gameplay.md). No additional input, edits to RAM or forced entry. Opponent permutations supply no specific test for the gap. Page 0 maps [0,1,2,3], page 1 maps [4,5,6,7].

| Physical bank | Code | Other classified | Total classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 6449 | 1742 | 8191 | 1 | 2250 |
| 1 | 4215 | 3977 | 8192 | 0 | 981 |
| 2 | 956 | 7236 | 8192 | 0 | 530 |
| 3 | 428 | 7764 | 8192 | 0 | 375 |
| 4 | 1038 | 7154 | 8192 | 0 | 435 |
| 5 | 82 | 8110 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 8192 | 0 | 0 |
| 7 | 416 | 7776 | 8192 | 0 | 60 |
| 8 | 418 | 7774 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 88 | 8104 | 8192 | 0 | 0 |
| 12 | 1109 | 7083 | 8192 | 0 | 488 |
| 13 | 0 | 8192 | 8192 | 0 | 0 |
| 14 | 0 | 8192 | 8192 | 0 | 0 |
| 15 | 64 | 8128 | 8192 | 0 | 8 |

Reproduced [r1 results](redirect/r1/result.txt) exactly and checked [linked consumers](redirect/r1/review.md) against the pass-001 reading. Additional [page-zero decode](d2/check.py) and [results](d2/result.txt) check aligned setters and direct and indexed references. [Lead history](leads.json) retained. No verified item needs retry absent contradictory evidence.

- R1-SET verified. Static Code 376 [0x0FFC,0x1001). Ten aligned page-zero setter tails include $8FE6 and $92FF with nearby state destinations. The immediate load establishes A independently, the store fills the gap between fields $74 and $76, and RTS under a normal return frame ends precisely before the release target. A stale code tail would retain this structure. No competing data pattern or overlapping direct or indexed operand. No claim of caller or field purpose.
- R1-TREE verified. Static Data 310 DecodeTrees. Checked InstallTrees stopping at +246, both RAM bases and ASL traversal from $60/$92. All 49 and 74 pairs accounted for once.
- R1-POSE verified. Static Data 137 PoseHandlers and 141 PoseSequence. Manual mask 7 and computer group bit plus two random bits constrain doubled IDs. OR $00/$10 spans 16 words with five valid pose handlers. Frame bits 4–5 index exactly four steps.
- R1-TEXT verified. Static Data 209 DecimalGlyphs and 211 CharacterTiles. Checked the 100 packed values against nibble extraction and five following row offsets against the break counter and PPU address addition. Biased lookup and digit and letter runs support the 96-byte translation between routines. No claim of every index being selected.

- R1-RET stays blocked. Sole residual [0x0FFB,0x0FFC), bank 0 $8FEB. Four branches target the flanks $8FEA and $8FF1. The preceding RTS cannot fall through and the setter needs no prefix. An independent stub and a stray byte remain plausible. Neither a repeated fill nor an anchored stub convention is established. Reconsider on evidence of a distinct entry, dispatch slot or comparable layout. No unsupported reachability inference.

[Changes](d2/update.py) loaded pass-001 state through serve, map.validate OK, saved state.json and exported [current](../maps/current.json). [Pass-002](../maps/pass-002.json) validated and [generated assembly](../generated/pass-002/game.asm) verified byte-identical with [hashes](pass-002-verification.json). Next phase is full current-source commentary including the setter and one-byte gap, then redirect. No commentary changes this pass. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active

Input pass-002 verified. Prior review is based on pass-001. No new lead IDs.

## Round 2 commentary handoff — pass-002

[Current review](../commentary/progress.md) complete for all classified source and the explained unknown. [Round 1](round-1/commentary/) preserved. All 377 entries reviewed. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No changes to map, state, scenarios or coverage. Editorial audit reserved.

Redirect retains R1-RET at [0x0FFB,0x0FFC), page 0. [Source and limits](../commentary/uncertainties.md) separate the isolated byte from SetFieldToEight. No new structural lead or changed gameplay prerequisite. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — redirect active

Input verified pass-002 with current commentary. R1-RET remains unresolved. Reassess in light of R1-SET acceptance.

## Round 2 redirect handoff — pass-002 incomplete

[Attempt r2](redirect/r2/plan.md) compared the newly isolated byte with independent singleton returns, dispatch contracts and data packing. [Exact complement and rejection review](redirect/r2/review.md) for coordinator inspection. R1-RET remains blocked at file [0x0FFB,0x0FFC), CPU $8FEB page 0 [0,1,2,3]. 131087/131088 classified. No proposals, no accepted changes, no ready [leads](leads.json). Prior assisted winner route retained. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — coordinator rejection review and final acceptance in progress

Accepted the [r2 reasoning](redirect/r2/review.md) after checking [branch operands](d2/result.txt), [raw context](redirect/r1/result.txt), [short regions and padding](redirect/r2/result.txt) and the current source. The four paths branch around 0x0FFB, with $8FD6 + $14 and $8FF7 − $0D both hitting $8FEA. That RTS is anchored. The following setter has a repeated store pattern, a plausible state slot and an independent endpoint. Its stack contract establishes no role for an extra RTS before its load. Setup fetches word pairs, bank calls force high $80, and full frame dispatch resets SP. EmptyService has its own jump. None supplies an analogous position for a second RTS. These tests constrain those paths alone. No actual caller is required for static inference. No comparable packing convention or run supports generic data either. Existing late gameplay through winner and forced execution would not discriminate these possibilities. R1-RET remains a local ambiguity with no credible revised test, no workflow blocker and no ready lead. Structural outcome is terminal incomplete at pass-002. Final editorial acceptance pending.

## Terminal handoff — round 2, pass-002, structurally incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Rounding hides one unknown byte, file 0x0FFB, CPU $8FEB, AxROM bank set [0,1,2,3]. The [current source](../commentary/source/game.asm#L2132) preserves it verbatim. No ready [lead](leads.json) remains after [rejection review](redirect/r2/review.md) and coordinator inspection above. Retain R1-RET for new evidence. No new execution claims since round 1. See [routes](scenarios.json), [gameplay](gameplay.md) and [investigation](investigation.md).

Both store and portable map validated again. [Checkpoint verification](pass-002-verification.json) and [commentary verification](../commentary/verification.json) are byte-identical. [Editorial audit](../commentary/editorial-audit.md) passed for [377 regions and 532 unit records](../commentary/audit.json). [Reading copy](../commentary/reading-after.asm) refreshed. [Unresolved meanings](../commentary/uncertainties.md) remain separate from readability. No toolkit issues found ([report](toolkit-issues.md)).

Historical source references retain their original lines. Use the [preserved round 1 assembly](round-1/commentary/source/game.asm) for r1. For r2 add 21 lines to source citations after the definitions. Current examples include [repeat logic](../commentary/source/game.asm#L2098), [setter](../commentary/source/game.asm#L2140), [bank call](../commentary/source/game.asm#L7910), [empty service](../commentary/source/game.asm#L8348) and [tree installation](../commentary/source/game.asm#L8490).

[Document selection](../archive-options.json) supplements the standard archive set with both redirect plans and reviews, round 1 evidence and prior commentary handoffs. Only old copies of phase instructions are omitted from additional Markdown. Nothing archived or published.

## Round 3 disassembly — pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The saved state, current map and pass-002 matched exactly, including the verified input size and SHA-256. The physical complement was exactly `[[4091,1]]` (offset and length in decimal), file [0x0FFB,0x0FFC), PRG bank 0, CPU $8FEB under AxROM [0,1,2,3]. Under the user's explicit batch exception to structural proof, map.annotate added only region 377 as Manual generic Data of unknown meaning, confidence 0.0. [R1-RET](redirect/r2/review.md) remains ambiguous between an independent RTS and a stray byte. The exception closes the map gap without resolving that question. No research, gameplay or new reachability claims.

Code 15,263 bytes, Data 111,534, Padding 2,725 and Text 1,566. Header 16 classified and 0 unknown. Each PRG bank 0 through 15 has 8,192 classified and 0 unknown. Previous annotations unchanged. Internal validation passed, state saved and [current map](../maps/current.json) exported. [Pass-003](../maps/pass-003.json) validated and [rebuilt byte-identically](pass-003-verification.json). Commentary can use [pass-003 source](../generated/pass-003/game.asm) and retain the uncertainty at $8FEB. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

## Round 3 commentary active

Reconciling pass-003 against the preserved pass-002 review. Only region 377 changes.

## Round 3 commentary handoff — pass-003

[Current-source readability](../commentary/progress.md) complete for 377 regions and 532 unit records. [Round 2](round-2/commentary/) preserved. The [byte between RepeatDirections and SetFieldToEight](../commentary/source/game.asm#L2132) is generic Data by batch exception. [R1-RET](../commentary/uncertainties.md) remains ambiguous. No new leads or deferred ranges. [Verification](../commentary/verification.json) passed byte-identically and the [reading copy](../commentary/reading-after.asm) was refreshed. No toolkit issues found. Redirect next, final editorial audit pending.

## Round 3 redirect handoff — pass-003

[Current map](../maps/current.json) matches [pass-003](../maps/pass-003.json). Sorted physical intervals cover [0,131088) without gaps or overlap. All prior regions match pass-002. Only region 377 fills [4091,4092), PRG bank 0, CPU $8FEB under AxROM [0,1,2,3], as Manual generic Data by explicit user exception.

The [round 2 rejection review](redirect/r2/review.md) still applies. [Branches](d2/result.txt) bypass the [isolated $60](../commentary/source/game.asm#L2132). Neither an independent RTS nor a stray byte has structural proof. R1-RET remains ambiguous with no new evidence or ready [lead](leads.json). No new experiments, reachability claims or toolkit issues. Redirect closed for coordinator audit.

## Terminal handoff — round 3, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Bank totals and exception](pass-003.md) separate 131,087 evidence-backed bytes from one user-authorized Manual Data byte at `[[4091,1]]`. Map coverage is complete under that exception. Structural proof remains unresolved for R1-RET. The local branch destinations and the adjacent setter support the [prior rejection review](redirect/r2/review.md) without establishing the role of the isolated $60. No new [leads](leads.json), gameplay or reachability claims.

Revalidated the saved store, [current map](../maps/current.json) and [checkpoint map](../maps/pass-003.json). All three match the frozen commentary baseline. The [generated checkpoint](pass-003-verification.json) and [commented source](../commentary/verification.json) rebuilt byte-identically. [Final review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for 377 regions and 532 unit records. [Reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found ([report](toolkit-issues.md)).

[Document selection](../archive-options.json) retains the exception, gameplay profile, final conclusions, earlier commentary handoffs and redirect reviews. Only superseded instruction copies are marked for omission. No archive, publication or cleanup performed.
