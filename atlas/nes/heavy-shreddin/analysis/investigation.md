# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001 disassembly complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal [state](state.json) contains 141 contiguous, evidence-bearing Static regions including 14,212 code bytes and 247,948 other bytes. Empty complement verified by sorted interval adjacency including header. Data includes Image and Padding. Bank rows use physical 8 KiB units. Execution remains partial. The saved [root union](d1/fetches.json) contains 3896 unique physical instruction starts including 2586 from unedited sessions. The ordinary first run has its own summary and no retained root list. No extrapolation to full execution. Full commentary and editorial review remain separate.

| Physical bank | Code | Data incl. images and padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 7701 | 491 | 0 |
| PRG 01 | 3929 | 4263 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 1400 | 6792 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 45 | 8147 | 0 |
| PRG 06 | 0 | 8192 | 0 |
| PRG 07 | 45 | 8147 | 0 |
| PRG 08 | 0 | 8192 | 0 |
| PRG 09 | 45 | 8147 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 45 | 8147 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 45 | 8147 | 0 |
| PRG 14 | 659 | 7533 | 0 |
| PRG 15 | 298 | 7894 | 0 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

[Baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both confirmed byte identity for 48acd170…2fb7. Internal map.validate, save/export and external validation passed. [Map](../maps/pass-001.json) SHA-256 e4d0366a28e6e9c8e6e208f8163c1373a680f95fc0f6eed3915b3b7cf0fc1bd1. [Source](../generated/pass-001/game.asm) rebuilt with configured release. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

No incoming IDs in [leads](leads.json). [Routes](scenarios.json) cover all five event types, final trail selection, failure and trophy. See [gameplay](gameplay.md), [control walk](d1/all.json), [data references](d1/allrefs.json) and [annotation rationale](d1/classify.py). All retained contextual roots match code at the resolved physical offset. Alternate entry points and static-only paths are documented in [investigation](investigation.md). Next step is source commentary, including audio overlaps and static-only entries. No residual structural intervals.

### Primary evidence and decisions

* [Vector discovery](d1/discover.json) from [root contracts](d1/disc.py) used static budget 15,000, stopped conservatively on mapper changes and calls. [Walk](d1/walk.py) and [extended walk](d1/wide.py) use bounded analysis.decode batches and a finite worklist over the two switched code pairs and fixed pair. Keys over $FFFF add $10000 to the CPU address for pair 1. Pair zero maps [0,1,14,15], pair one [2,3,14,15]. The reset serializes control $1E and zero, $C011/$C026/$C041 and $FAFB select pair 1, $C27D restores zero and $FB1D uses $CA from $AD90/$AD97. $C26E selects $C4 only around fixed data transfers, with $C28C as frame wait. Fixed routines have lower slots unspecified where multiple contexts apply. Seven additional bootstrap copies have byte-for-byte identity including vectors. Their high-slot views are structural entry hypotheses only, since MMC1 reset changes the high mapping.
* Three indirect jumps. $80A5 executes PPU updates through $8300. $B0A9 modulates music via $B0AC. $B494 dispatches effects via $B4F9. Each is supported by the stack discipline and shared tails of the routines, plus lookup code, table boundaries and in the third case 21 successive request IDs and matching eight-byte records ending at $B72E. The assembly emits the primary BIT path. Alternate instruction starts at pair 1 $B0BB (LDY #2), $B5A4 (LDA #$3F), $B63F (LDA #$0F) reuse the operands of the preceding BIT instructions. Explain these overlaps in commentary. [All decoded entries](d1/all.json) include both paths.
* Static-only candidates accepted separately from reachability. Pair zero $923E sets $60 flags before the common resolution tests, $9504 duplicates the exact $94D5 no-lives jump beside the retry exit. Both bounded by established control transfers. Pair one $B3A5 returns the low byte of an indexed zero-page addition and increments the high byte on carry. Fixed $FA3A iterates over four APU channels with the established save/restore contract. No live callers asserted. Data selection and layout details remain open within mixed data, especially pair zero $B570..$BC90 and fixed $FC7F..$FD7F (half-open). Repeated masks, tile motifs, bounded neighbor routines, indexed consumers and no contradictory control edges suffice for non-code. Display pages were checked for leading blanks and tile/attribute transitions at +$3C0. CHR has 32 physical 4 KiB pages with varied pattern planes except uniform pages 22 and 23. DMC playback may read across other kinds of data, so the packed sample region is not a claim of exclusive DMA extent.
* [Route runner](d1/route.py), [selector](d1/cheat.py), [level branches](d1/levels.py), [active rides](d1/live.py), [ending](d1/ending.py). Initial exploratory [title timing](d1/play.py) tried Start too early, arriving at title by 498 frames and still waiting at 775. Delayed Start at 816 worked. Initial selector replay timed out with 60s wall limit, so reran with 180s. First ordinary run's root paging was interrupted after the final summary, corrected by stopping at total. All saved aggregate drop counts zero, zero-capacity detail intentionally discarded. Clear trace after each restore, set input at each step. Logs store absolute frame totals, registers, effective slots, summaries and RAM. The final trial snapshot menu has $C2=15,$C3=5. To enter the cup test, set the event to 17 and use top-level SP=$FF, discarding the map wait return on the stack. $961E increments event and trail without depending on incoming A/X/Y, $9624 checks 6, $9796 builds the display using pair one $8400. [Cup log](d1/cuplog.json) and [roots](d1/cuproots.json) distinguish this artificial path. The trophy and later blank transition were observed. No additional boss or standalone credit path established.
* [Report generator](d1/report.py) computes the exact current counts and per-route incremental gains. Pass-specific scripts capture the original analysis and must be used only in isolated replay, since they address canonical state and checkpoint paths. No toolkit changes or ROM edits.
