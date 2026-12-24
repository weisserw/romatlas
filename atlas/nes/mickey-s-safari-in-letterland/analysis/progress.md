# Disassembly progress

Pass-002 is ready for archive under the [three-byte exception](manual-fallback.md). The round 2 final handoff supersedes the terminal incomplete pass-001b result.

## Round 1 — disassembly active
Initialized workspace, no input checkpoint or leads. Baseline pending. Free disk 22 GiB, scratch absent.

## Round 1 disassembly — pass-001b

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. Header 16 data. CHR banks 0–15 each 8192 data, zero unknown. PRG physical 8 KiB counts follow.

|Bank|Code|Data|Classified|Unknown|
|---|---|---|---|---|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|3008|5184|8192|0|
|10|795|7397|8192|0|
|11|2108|6084|8192|0|
|12|855|7337|8192|0|
|13|1822|6370|8192|0|
|14|7432|759|8191|1|
|15|5915|2275|8190|2|

All 744 regions have structural evidence. Code 21935, data including text and graphics 240222. Sampled fetch coverage 10187 instruction bytes, 4626 unique starts including 4150 with natural evidence. Other code Static. No editorial review yet.

Baseline and both pass-001 and pass-001b passed validation and verified byte-identical generation. Latest [pass-001b verification](pass-001b-verification.json), [map](../maps/pass-001b.json), [source](../generated/pass-001b/game.asm). SHA256 292268616129d7984ca883cb0adf6dbacc6928472e5ea954dad10e8e775c4ce0. The initial checkpoint had six unknown bytes. A final reference check established 17FBF..17FC1 as the three difficulty cursor positions via X clamped in bank 11 DF19..DF35. Saved and exported the updated internal map. No incoming leads. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 22 GiB free, no workspace scratch, 4.8 MiB traces.

See [round 1 investigation](investigation.md) for structural evidence and [scenarios](scenarios.json) for inputs and coverage. Natural Normal/Yukon, edited Caribbean and shelf-to-museum ending. Unresolved singletons 1C399, 1E093 and 1F13F need boundary and contract research in redirect. Commentary should review the entire current source.

## Round 1 — commentary active
Input pass-001b, validated byte-identical. No lead IDs consumed or produced. Full source review pending.

### Commentary handoff and round 1 redirect active
Pass-001b unchanged. [Review](../commentary/progress.md) covers all 744 classified regions, no backlog. Matched [verification](../commentary/verification.json) to both source hashes. No lead IDs exchanged. Redirect takes [three questions](../commentary/uncertainties.md) and deferred progression checks. Disk 22 GiB available.

## Round 1 redirect handoff • pass-001b unchanged

Incomplete. 262157/262160 classified. Proposed 0, accepted 0. No incoming, added, updated or ready lead IDs. [Attempt](redirect/r1/plan.md) and [rejection review](redirect/r1/review.md) for coordinator inspection. Internal map identical to checkpoint. Exact unknowns 1C399 (14 at 8389), 1E093 (15 at E083), 1F13F (15 at F12F). Independent actor array bounds and wrapped read reject another palette index. Interrupt stack, vector assignments and script and collision callbacks fail to distinguish isolated NOP/RTI/RTS from spacers. No supported revised test remains.

[Scenarios](scenarios.json) include all four outstanding lands, harder settings, word reveal, practice, credits and return to title. Longer routes interrupted after stage samples, changed to the state dispatcher for three screens. [Fetch checks](redirect/r1/fetch.txt) cover 3831 physical starts, 536 new to sampled execution, all in the prior ledger, no aggregate drops. All new samples artificial. Further page playback or repeated interactions have no identified discriminating gate. Existing commentary and verification unchanged, final editorial audit pending. [Toolkit report](toolkit-issues.md), no toolkit issues found. Disk free 22 GiB, attempt 2.7 MiB, no workspace scratch.

## Coordinator rejection decision and final editorial acceptance pending

Reviewed [r1](redirect/r1/review.md) against [boundary bytes and tables](redirect/r1/check.txt), [native callback traversal](redirect/r1/scripts.txt), the instruction ledger and current assembly. At $8389 the wrapped color fetch reads setup instructions and the negative cache slot would appear free, consistent with the parallel 35-type limit. This rejects the additional palette cell only. At $E083 the frame route has five extra stack bytes and the raw entry could support RTI, but the actual split stores and service table give no independent evidence for such a stub. At $F12F the parallel probe returns have separate zero branches, while this transfer ends with JMP and even the default tile slots point elsewhere. None of the three opcodes has a distinguishing local contract. Odd offsets followed by even starts leave spacing plausible, but mixed alignment and differing values give no basis for treating them uniformly as non-code. Neither natural execution nor a known caller was required. No supported narrower inference or discriminating next method remains. Accept terminal incomplete at pass-001b, no further classification cycle. Carry new script and gameplay observations into editorial acceptance.

## Round 1 final handoff — terminal incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

The percentage rounds up. Physical 1C399, 1E093 and 1F13F remain unknown. [Rejection review](redirect/r1/review.md) and [lead register](leads.json) leave no ready proposals. The 744 supported regions comprise 21935 code bytes and 240222 data bytes. The original 4626 sampled instruction starts plus 536 new artificial starts give 5162 distinct starts. [Scenarios](scenarios.json) cover all six land settings across routes, with edits and direct dispatch including a credit page skip. No claim of continuous play or verified audio.

[Checkpoint](pass-001b-verification.json) unchanged. Store and portable map validation passed with the configured binary. Current map, internal store and frozen commentary inputs match pass-001b. [Editorial handoff](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [limitations](../commentary/uncertainties.md) and [audit](../commentary/audit.json) cover 747 inventory entries including three explained gaps, 1031 unit records, and a fresh byte-identical build. No toolkit issues found per [report](toolkit-issues.md). Disk 22 GiB free, no workspace scratch. [Document selections](../archive-options.json) preserve both redirect documents. No archive or publication performed.

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The loaded pass-001b complement matched the user-authorized exception exactly, physical decimal `[[115609,1],[123027,1],[127295,1]]`. [Manual fallback](manual-fallback.md) records the unresolved NOP, RTI and RTS versus spacing interpretations respectively. These three generic Data annotations have unknown meaning, Manual provenance and zero confidence. Structural evidence still covers 262157 bytes. All 744 earlier regions are unchanged. Totals are 21935 code and 240225 data including Image and Text. Header 16/16 classified, each PRG bank 0–15 and each CHR 8 KiB block 0–15 has 8192/8192 classified, zero unknown throughout. PRG 14 includes one exception and PRG 15 includes two.

No leads exchanged or new scenarios run. [Prior scenarios](scenarios.json) and execution evidence stand. State and export agree, validation passed and [pass-002](pass-002-verification.json) rebuilt byte-identically with map SHA-256 de366bd28590dcbc73f429568371bc3fc928247f96c4fe5be30dd776da70a042. [Toolkit report](toolkit-issues.md) records no toolkit issues found. Disk 22 GiB free, no new scratch. Hand off to commentary for the three changed entries.

## Round 2 commentary handoff — pass-002

[Readability review](../commentary/progress.md) complete across 747 regions and 1031 unit records. Preserved [round 1](round-1/commentary/progress.md), retained 744 unchanged reviews and revised the three Manual Data boundaries with their [limitations](../commentary/uncertainties.md). No deferred ranges, new questions or lead IDs exchanged. Fresh [verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues encountered, 22 GiB free. Ready for redirect closure and subsequent editorial audit.

## Round 2 redirect closure — pass-002

Checked [map](../maps/pass-002.json) coverage across 262160 bytes, zero unknown. All 744 earlier regions match pass-001b. The three [Manual Data exceptions](manual-fallback.md) leave the [boundary evidence](redirect/r1/check.txt) and [round 1 review](redirect/r1/review.md) unchanged. No new evidence distinguishes NOP, RTI or RTS from spacing at those sites. No research or gameplay repeated.

[Lead register](leads.json) has no incoming, added, updated or ready IDs. Redirect proposed and accepted zero bytes. [Toolkit report](toolkit-issues.md) records no toolkit issues found. Disk 22 GiB free, no new scratch. Hand off to the coordinator for final editorial acceptance and verification.

## Round 2 final handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural evidence supports 21935 code and 240222 data bytes. The user authorized [Manual Data](manual-fallback.md) solely for physical decimal pairs `[[115609,1],[123027,1],[127295,1]]`. NOP, RTI and RTS respectively remain ambiguous with spacing. The resulting total of 240225 data bytes includes those three exceptions. No change to the earlier gameplay or reachability conclusions. No [ready leads](leads.json).

The validated [map](../maps/current.json), saved store, frozen commentary inputs and pass-002 map agree. Both [checkpoint](pass-002-verification.json) and [commented source](../commentary/verification.json) rebuilt byte-identically against the original SHA-256 292268616129d7984ca883cb0adf6dbacc6928472e5ea954dad10e8e775c4ce0. The [strict audit](../commentary/audit.json) passed across 747 regions and 1031 unit records. [Review](../commentary/progress.md), [reading copy](../commentary/reading-after.asm) and [limits](../commentary/uncertainties.md) are current.

[Archive options](../archive-options.json) account for all 17 Markdown files under analysis and commentary. Both redirect documents, the prior commentary handoff and limitations, and the fallback record are explicitly selected. Only prior copies of commentary instructions are listed for omission. The verified [US NES profile](gameplay.md) is preserved. No archive, cleanup or publication performed. Disk 22 GiB free, scratch absent. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
