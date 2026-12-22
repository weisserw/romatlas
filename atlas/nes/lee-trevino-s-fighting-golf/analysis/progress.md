# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no baseline or prior checkpoint. No incoming leads.
## Pass 001 — incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

From internal [state](state.json), 645 regions with evidence, code 24653, Data 106432 including 16-byte header, Image 131072. PRG physical 8 KiB counts in order 0–15 as code/data/unknown

    0 1263/6929/0   1 0/8192/0      2 0/8192/0      3 0/8192/0
    4 617/7575/0    5 2359/5833/0   6 617/7575/0    7 1183/7009/0
    8 0/8192/0      9 0/8192/0     10 0/8192/0     11 2299/5893/0
   12 665/7527/0   13 384/7808/0   14 7430/759/3   15 7836/356/0

CHR 0–15 each 0/8192/0 as graphics. Execution sampled 5104 unique opcode offsets (4708 normal and 396 additional conservatively edited), 10368 instruction bytes. No incoming leads. [Scenarios](scenarios.json) link routes, frames, aggregate contexts and budgets. USA, Japan, Practice, Nassau, score, flight, edited hole 18, HOLE OUT and automatic producer credits. No normal completion claim.

[Candidate audit](r1/candidates.log), [traversal](r1/scan.py), [classification](r1/classify.py). Validated reset $C000, NMI $C079, IRQ $C0B7 in slots 14/15, MMC1 $1E control, serial PRG select $C378. Script page b means physical slots 2b and 2b+1 below $C000, unknown low pair allowed for fixed paths. $C0B8 pulls caller return word to $12, indexes by 2A+1 and jumps through $10. Excluded four inline tables. Additional indirect handlers use indexed paired loads and JMP ($04), with consistent internal branches and returns. Cross-window seeds from literal page loads and $A8 course pair. Audio $818B dispatch, paired nibble converters and division loops reviewed independently. $D305 CMP absolute overlaps ORA #$B0 at $D306 for nonzero tens, canonical listing uses CMP. Every fetch checked by CPU alias and physical context. Repeating tile, audio and numeric runs bounded by handlers, vectors or uniform tails checked against operand references and code signatures. Generic Data claims neither a single schema nor exact use of every entry.

Only $1C398–1C39A inclusive remains. Fixed $C388 bytes 4C 88 C3 immediately after $C387 RTS and before reset-called $C38B, no direct call or fetch found. Self-target strongly suggests an intentional trap. Redirect should assess whether exact self-reference plus these boundaries and mapper context independently support an isolated loop versus incidental data, including any indirect entry evidence. No need for long gameplay retries. Full editorial work pending.

Internal validate, save and export succeeded. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, [map](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). [Report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Input pass-001 verified, no incoming lead IDs. Review the full classified source and preserve uncertainty at the three-byte gap.

[Commentary handoff](r1/commentary-handoff.md) verified against pass-001. 646 regions, 1,081 units, no deferred readability ranges, fresh byte-identical source and reading copy. Produced question R1-C1. No classification change.

## Round 1 — redirect active

Input pass-001 with round 1 commentary, R1-C1. Assess exact fixed-bank self-reference and alternative roles.

[Round 1 redirect r1-c388](redirect/r1-c388/handoff.md) completed against verified pass-001. [R1-C1 ready](leads.json) for independent review. Combined reset call, observed writer endpoint and exact self-target, excluded the $C2E7,X read by nibble mask. Entry remains unresolved. Proposed 3 Static Code bytes, accepted 0. Only file $1C398–$1C39A remains. No toolkit issues found [report](toolkit-issues.md).

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

## Round 2 — disassembly active

Input pass-001, ready R1-C1 from [r1-c388](redirect/r1-c388/handoff.md). Preserve round 1 commentary.

## Pass 002 — structural classification complete, editorial review pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Lead R1-C1](leads.json) verified, +3 Static Code. [Independent check](r2/check.py) and [results](r2/check.log) from verified pass-001. Reset selects MMC1 control $1E, fixing banks [unknown, unknown,14,15]. Sampled five-bit writer ends at $C387 RTS. Reset JSR $C046 fixes audio entry $C38B. The sole gap at file $1C398–$1C39A inclusive in bank 14 encodes one unconditional JMP back to precisely its own start $C388. No stack or register precondition and no downstream path beyond itself. The [operand audit](redirect/r1-c388/results.txt) finds no matching tag/pointer layout or reader. Independently decoded AND #$0F then TAX limits $C2B1 to $C2E7–$C2F6. Isolated data would require an unexplained exact origin match between these routines. Region 646 SpinForever describes behavior if entered. Interrupts may divert execution. No caller, purpose or fetch established. Reopen only with competing evidence.

[Scenarios](scenarios.json) reused for USA, Japan, Practice, Nassau, hole 18 and edited finale through credits. No new play or patches. Putting deferred with no link to this isolated transfer. Execution unchanged at 5104 sampled instruction offsets, 10368 instruction bytes. All 645 previous regions preserved. Internal validation, save and export passed, 646 annotated regions, Code 24656, Data 106432 including header 16, Image 131072. PRG banks as code/data/unknown

    0 1263/6929/0   1 0/8192/0      2 0/8192/0      3 0/8192/0
    4 617/7575/0    5 2359/5833/0   6 617/7575/0    7 1183/7009/0
    8 0/8192/0      9 0/8192/0     10 0/8192/0     11 2299/5893/0
   12 665/7527/0   13 384/7808/0   14 7433/759/0   15 7836/356/0

CHR banks 0–15 each 8192 image bytes, zero unknown. [Verified byte-identical](pass-002-verification.json) [map](../maps/pass-002.json) and [assembly](../generated/pass-002/game.asm). [Report](toolkit-issues.md) — no toolkit issues found. Next update round 1 commentary's former gap, review current source and complete editorial gates.

## Round 2 — commentary active

Input verified pass-002. R1-C1 accepted. Carry reviewed pass-001 commentary after preserving its entire directory.

[Round 2 commentary](r2/commentary-handoff.md) covered all 646 regions, incorporated R1-C1, produced no further leads. Source verified byte-identical and reading refreshed, pass-001 commentary retained under round-1/commentary.

## Round 2 — redirect active

Input verified pass-002 and current commentary. Check for contrary evidence or outstanding structural leads before final acceptance.

## Round 2 — redirect complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-002 redirect](redirect/r2-edges/handoff.md) checked boundaries via direct edges, inline return contracts, banked calls and handler words. No conflicting evidence or new proposals. [Ledger](leads.json) retains R1-C1 verified. No new execution or map changes. No toolkit issues found. Final editorial audit and verification pending.

## Round 2 — final acceptance active

Input pass-002, no ready leads after r2-edges. Targeted editorial checks, final audit and verification pending.

## Round 2 — terminal handoff, whole-ROM classification and editorial acceptance complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass 002](pass-002-verification.json) remains current. The [internal map](state.json), [portable map](../maps/current.json), checkpoint and frozen commentary inputs match. Both store and map validation returned ok. Contiguous annotated intervals cover 24,656 code, 106,432 data including header and 131,072 image bytes. See [bank counts](r2/handoff.md), [last redirect](redirect/r2-edges/handoff.md) and [lead history](leads.json). R1-C1 accepted as Static, no open proposals.

[Final editorial review](../commentary/progress.md) and [audit](../commentary/audit.json) passed across 646 regions and 1,081 units. Checked [source](../commentary/source/game.asm) against verification hashes and [reading copy](../commentary/reading-after.asm). Both generated and commented builds match all input bytes. No deferred readability ranges. [Uncertainties](../commentary/uncertainties.md) include loop reachability and individual audio, graphics and shot parameter meanings. Execution samples cover 5,104 instruction starts, 10,368 instruction bytes. [Scenarios](scenarios.json) separate edited finale routes from ordinary inputs. Continuous play through putting and a natural finish remain unverified.

[Document choices](../archive-options.json) preserve both rounds of handoffs, investigation plans and historical review conclusions. Only duplicate prior commentary instructions are omitted among additional documents. Game profile checked against [gameplay research](gameplay.md). No archive, publication or cleanup performed. No toolkit issues found in the [report](toolkit-issues.md).
