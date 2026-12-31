# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly in progress

Input is the initialized workspace. No previous checkpoints or leads.

### Round 1 disassembly handoff

Restored empty initialized store and verified [raw baseline](baseline-verification.json). No incoming leads. Recovered 11 indexed dispatches plus direct paths and data formats, see [investigation](investigation.md) and [scenarios](scenarios.json). Ordinary 1P/2P bouts, artificial World and Super championships, next bout and Game Over checked. Output [state](state.json), [current map](../maps/current.json) and pass-001. Next phase is full current-source commentary. Redirect should examine lone ambiguous RTI vs trailer at file $8002, CPU $FFF2 in fixed [0,1,2,3]. All other gaps resolved structurally, reachability partial. [Report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 bytes unknown).

Incomplete despite rounding. Physical counts from 350 Static regions, with Text and Image included in non-code. No claim of full execution or editorial coverage.

| File start | Unit | Code | Non-code | Classified | Unknown |
|---|---|---:|---:|---:|---:|
| $0000 | Header | 0 | 16 | 16 | 0 |
| $0010 | PRG 0 | 1098 | 7094 | 8192 | 0 |
| $2010 | PRG 1 | 4992 | 3200 | 8192 | 0 |
| $4010 | PRG 2 | 7836 | 356 | 8192 | 0 |
| $6010 | PRG 3 | 4444 | 3747 | 8191 | 1 |
| $8010 | CHR 0 | 0 | 8192 | 8192 | 0 |
| Total | | 18370 | 22605 | 40975 | 1 |

[Checkpoint](pass-001-verification.json) passed validation and byte-identical rebuild from [map](../maps/pass-001.json) to [source](../generated/pass-001/game.asm). Sampled unique physical opcode starts on listed branches total 2200 natural, 2602 including artificial, all agreeing with static boundaries. Detail deliberately discarded, aggregate drops zero.

## Round 1 commentary in progress

Input pass-001, verified. One physical byte unresolved. No ready leads consumed.

### Round 1 commentary handoff

Input and structural output pass-001 unchanged. All current source reviewed in [commentary](../commentary/progress.md), 351 entries and 376 units. [Review](../commentary/review.json), [fresh byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) complete. Representative source paths include [note decoding](../commentary/source/game.asm#L1408), [hold release](../commentary/source/game.asm#L7776), [pose records](../commentary/source/game.asm#L10400) and [OAM generation](../commentary/source/game.asm#L11941). NMI tasks confirm [best/current round descriptors](../commentary/source/game.asm#L13467). No incoming or newly ready lead IDs. Next phase redirect should investigate [file $8002, CPU $FFF2](../commentary/source/game.asm#L14171) in [0,1,2,3]. [Limits and proposed check](../commentary/uncertainties.md). No deferred readability ranges. Structural completion and final editorial acceptance remain open.

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 bytes unknown).

Incomplete despite rounding.

## Round 1 redirect in progress

Input pass-001 and reviewed commentary. Coordinator followed DecodeNote duration, decay, rest and period handling, DispatchHold owner/order expansion and edge carry through release, and pad lane rotation into directional priorities. Confirmed corrections for asymmetric complement arithmetic and flag masks in the refreshed copy. Source hash matches verification. No incoming ready lead IDs.

### Round 1 redirect handoff

Input and output pass-001, commentary gate passed. [R01-FFF2](leads.json) added blocked. [Review and ledger](redirect/r01-vectors/review.md) checks the independent stub and trailer claims, all dispatches and standard footer fields. [Primary results](redirect/r01-vectors/check.log) support neither interpretation sufficiently. [Scenarios](scenarios.json) now include unpatched outside round 35 and patched corner tag. No surviving actionable lead, no proposed or accepted bytes. Coordinator rejection review needed. No toolkit issues found in [report](toolkit-issues.md).

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 bytes unknown).

Incomplete despite rounding. 18,370 code, 22,605 non-code. Only file [$8002,$8003), CPU $FFF2 fixed [0,1,2,3] remains. [Checkpoint](pass-001-verification.json) and [commentary verification](../commentary/verification.json) unchanged. Editorial acceptance pending.

### Final editorial acceptance • pass-001

Reused reviewed source with unchanged frozen map and state. Applied redirect findings to shortcut, tag, sprite bounds and vector comments, with consistent input and flag names. [Acceptance record](../commentary/progress.md) and [audit](../commentary/audit.json) complete for 351 entries and 376 units. Byte-identical verification passed. [Reading copy](../commentary/reading-after.asm) refreshed and compared against source. R01-FFF2 remains blocked, one byte unknown. No new leads or toolkit issues.

## Round 1 terminal handoff • classification incomplete

ROM classification: 100.00% (40975 / 40976 bytes classified; 1 byte unknown).

Rounded percentage. Final checkpoint [pass-001](pass-001-verification.json) has 18,370 code and 22,605 non-code bytes. [Coordinator review](investigation.md#coordinator-decision-on-r01-fff2) accepts the [redirect rejection](redirect/r01-vectors/review.md) after inspecting its primary artifacts. [R01-FFF2](leads.json) remains unresolved at physical $8002, CPU $FFF2. No supported next test or ready lead remains. Reopen if new entry or trailer evidence distinguishes the alternate RTI from data. Gameplay sampling is partial, including [patched and unpatched routes](scenarios.json).

Configured store and map validators both returned ok. State, current map, checkpoint and frozen inputs have identical hashes. The [editorial audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the current [source](../commentary/source/game.asm) and unchanged input. The [reading copy](../commentary/reading-after.asm) matches source line for line inside its wrapper. No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) preserve the additional redirect plan and review. Only the scratch counts duplicated here are marked for omission. Game metadata checked against [release and manual sources](gameplay.md#release-identification). No archive, publication or cleanup performed. Free space 20 GiB, scratch 3.2 MiB.

## Round 2 disassembly handoff • pass-002

Resumed terminal [pass-001](pass-001-verification.json). Before writing, the restored state, current map and pass-001 matched byte for byte. Counting all physical positions including the header yielded exactly one gap, decimal offset and length `[[32770,1]]`, with no overlaps or explicit Unknown regions. The user explicitly waived further research and structural proof for that exact gap only and authorized generic Data of unknown meaning. Applied map.annotate with Manual provenance to file [$8002,$8003), PRG 3, fixed [0,1,2,3], CPU $FFF2. [R01-FFF2](leads.json) remains unresolved as a factual question. The $40 could be a standalone RTI or the first trailer byte. No new research, execution evidence or reachability claim.

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

The authorized total includes 40,975 evidence-backed Static bytes and one Manual exception. The original 18,370 code and 22,605 non-code bytes are unchanged. Mapped non-code now totals 22,606.

| Unit | Static | Manual Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG 0 | 8192 | 0 | 8192 | 0 |
| PRG 1 | 8192 | 0 | 8192 | 0 |
| PRG 2 | 8192 | 0 | 8192 | 0 |
| PRG 3 | 8191 | 1 | 8192 | 0 |
| CHR 0 | 8192 | 0 | 8192 | 0 |

[State](state.json), [current map](../maps/current.json) and [pass-002](../maps/pass-002.json) match. Only region 351 and the next ID changed. Internal and checkpoint validation passed, with a [byte-identical rebuild](pass-002-verification.json) from [source](../generated/pass-002/game.asm). Prior checkpoints and input preserved. [Report](toolkit-issues.md) — no toolkit issues found. Next phase should use pass-002 for commentary.

### Round 2 commentary handoff • pass-002

[Previous commentary](round-1/commentary/) preserved before preparing the new frozen baseline. [Current review](../commentary/review.json) covers 351 entries and 376 units with no deferred ranges. The [interrupt tail](../commentary/source/game.asm#L14158) distinguishes authorized Manual Data at file $8002 from evidence of use. R01-FFF2 remains unresolved. No new leads. [Reading checks](../commentary/progress.md) include note decoding, hold frames and text drawing. [Fresh verification](../commentary/verification.json) passed byte for byte, and the [reading copy](../commentary/reading-after.asm) matches all 14,196 source lines. Input and output pass-002 unchanged. Final editorial acceptance remains pending.

### Round 2 redirect handoff

Input and output [pass-002](../maps/pass-002.json) match [state](state.json) and the current map byte for byte. Sorted physical regions cover [0,40976) without gaps, overlaps or Unknown entries. Exact complement `[]`. Of 40,976 classified bytes, 40,975 are Static and only [file $8002, CPU $FFF2](../commentary/source/game.asm#L14167) in fixed [0,1,2,3] is user-authorized Manual Data.

Reused the [prior review](redirect/r01-vectors/review.md) and [primary results](redirect/r01-vectors/check.log). The hook returns at $FFF1 and no vector selects $FFF2. Failed header checks leave an informal trailer possible alongside an independent RTI. [R01-FFF2](leads.json) stays blocked on that factual distinction. No new experiments, added, updated or ready leads, or proposed or accepted redirect bytes. Redirect closed with no remaining classification work. Final editorial acceptance pending. Disk free 20 GiB, scratch 3.2 MiB.

## Round 2 terminal handoff • pass-002 with one authorized exception

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

The [map](../maps/current.json) covers the image under the user's limited exception. Structural evidence supports 40,975 bytes. Only physical `[[32770,1]]` is Manual Data, meaning unknown. The [retained conclusion](investigation.md) and [archive options](../archive-options.json) preserve authorization and ambiguity. The [lead ledger](leads.json) records no ready leads consumed or produced. R01-FFF2 remains unresolved as a question of fact. Execution coverage remains partial as documented in [scenarios](scenarios.json).

| Physical unit | Static code | Static non-code | Manual Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 1098 | 7094 | 0 | 0 |
| PRG 1 | 4992 | 3200 | 0 | 0 |
| PRG 2 | 7836 | 356 | 0 | 0 |
| PRG 3 | 4444 | 3747 | 1 | 0 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| Total | 18370 | 22605 | 1 | 0 |

Both configured validators passed. [Checkpoint](pass-002-verification.json), state, current map and frozen commentary inputs share the same map digest. Checkpoint and [final assembly](../commentary/verification.json) rebuilt byte-identically against the unchanged input. The [strict audit](../commentary/audit.json) passed for all 351 regions and 376 units. I matched each unit to its source label and checked the [reading copy](../commentary/reading-after.asm) against the source. The five-byte hold records explain owner selection, order, animation and partner adjustments. I also checked landing reversal, pad priorities, palette thresholds and the interrupt boundary. [Editorial acceptance](../commentary/progress.md) has no pending ranges.

Checked all 17 Markdown files against the archive selection rules. Retain the additional redirect plan and review and earlier commentary conclusions. Omit only the duplicated scratch counts and three identical copies of generated instructions. Rechecked the [game profile sources](gameplay.md#release-identification). No archive, cleanup or publication performed. No toolkit issues found in the [report](toolkit-issues.md). Disk free 20 GiB, scratch 3.2 MiB.
