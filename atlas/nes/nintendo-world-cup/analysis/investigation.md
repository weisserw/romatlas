# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly pass 001, incomplete

ROM classification: 95.16% (249476 / 262160 bytes classified; 12684 bytes unknown).

Internal state has 35545 code bytes and 213931 data bytes including CHR, text and header. All 1002 regions have evidence. Commentary pending. [Exact physical gaps](gaps1.json) are decimal half-open ranges. Natural sampled fetch coverage 6990 PRG starts (14707 bytes), plus 415 additional starts (947 bytes) observed only after edits. Trace files contain summary then physical ROM starts. Capacity zero discards detail by design. No aggregate drops in retained runs. RAM $07F0/$07F3 excluded.

| Physical | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 2803 | 4118 | 6921 | 1271 |
| PRG 5 | 1481 | 6028 | 7509 | 683 |
| PRG 6 | 4546 | 2159 | 6705 | 1487 |
| PRG 7 | 2061 | 5575 | 7636 | 556 |
| PRG 8 | 12 | 8180 | 8192 | 0 |
| PRG 9 | 1603 | 5377 | 6980 | 1212 |
| PRG 10 | 1953 | 5896 | 7849 | 343 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 4809 | 0 | 4809 | 3383 |
| PRG 13 | 4796 | 351 | 5147 | 3045 |
| PRG 14 | 5335 | 2567 | 7902 | 290 |
| PRG 15 | 6146 | 1632 | 7778 | 414 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Verified [baseline](baseline-verification.json), map.validate and [pass-001](pass-001-verification.json) byte-identical. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). No incoming leads. [Toolkit](toolkit-issues.md) — no toolkit issues found. Initial 180-frame continuous trace hit 30s timeout and was discarded. Single button/pressed requests left controls neutral. NES uses buttons arrays, see [session helper](pass1.py). All accepted trace windows completed.

[Scenarios](scenarios.json) T/N/VS natural, F/W/loss artificial. $0512 increment and cap at physical $1ED0E, championship branch $1E631. Clock borrow at $CD69 and score increment near $CE4A support edits. RAM patches alone excluded. Reachability beyond sampled intervals unresolved. [Static traversal](flow1.py) joins coverage with vectors, $FF26 bank-pair writes (odd to A000, even to 8000, fixed 14/15) and indexed jump entries. Fixed code leaves switched slots unspecified. Static-only reset discovery stopped at mapper store. Local extension uses aligned 6502 branch, same-pair and fixed calls, return paths and direct jumps. Entry stubs switch and restore pairs via $BFFF. IRQ paths converge on common restore, $9Bxx action dispatch shares exits, separate PPU address setters, queue waits, controller rereads and Game Over text paths have matching register and return contracts. No observed alignment conflicts. Complementary branches delimit data near $185AD and $19E27. $1C6E4 has a possible overlapping NOP skipping TAY. Mismatch fallthrough after $1FF61 is ambiguous. No unsupported overlap entered. Uniform tails, CHR geometry, word directories, indexed rows, pitch and palette patterns inspected against neighboring consumers and code. Resource labels describe broad content only. Internal formats and original boundaries unresolved. CPU RAM copy at $0700 is separate from physical source $1F8F8.

Next inspect indirect action handlers and jumps in PRG 12/13, fixed-bank calls to $8E75, arithmetic helper contracts near $A5FC and unclassified inline records. Further blind match repetition has low return after title, opening match, VS, both halves of final and alternate endings. Selector and context recovery would better distinguish remaining code from records. No editorial completion claimed.

## Round 1 redirect handoff

Input [pass-001](pass-001-verification.json), unchanged 12,684 unknown, zero accepted in redirect. [R1 findings](redirect/r1/result.md) and [exact ledger](redirect/r1/ledger.json) support [ready leads](leads.json) R1-pairs 6,249, R1-actions 6,428 and R1-special 7. Static proposals cover all 180 gaps. Validate especially alternate TAY entry, mismatch NOP and biased table bases. Extended W through The End and automatic title, separate credits unresolved. No actionable range deferred. Independent classification, commentary and verification pending. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Disassembly pass 002, structural coverage complete. Editorial review pending

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal state has 42752 code bytes and 219408 data bytes including CHR, text and header. All 1253 regions have evidence. Commentary pending. [Exact physical gaps](gaps2.json) are decimal half-open ranges. Natural sampled fetch coverage 6990 PRG starts (14707 bytes), plus 415 additional starts (947 bytes) observed only after edits. Trace files contain summary then physical ROM starts. Capacity zero discards detail by design. No aggregate drops in retained runs. RAM $07F0/$07F3 excluded.

| Physical | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 0 | 0 | 8192 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 |
| PRG 4 | 3285 | 4907 | 8192 | 0 |
| PRG 5 | 2086 | 6106 | 8192 | 0 |
| PRG 6 | 4691 | 3501 | 8192 | 0 |
| PRG 7 | 2100 | 6092 | 8192 | 0 |
| PRG 8 | 12 | 8180 | 8192 | 0 |
| PRG 9 | 2215 | 5977 | 8192 | 0 |
| PRG 10 | 2210 | 5982 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 7289 | 903 | 8192 | 0 |
| PRG 13 | 7014 | 1178 | 8192 | 0 |
| PRG 14 | 5434 | 2758 | 8192 | 0 |
| PRG 15 | 6416 | 1776 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

[Pass-002](pass-002-verification.json) byte-identical after map.validate, save, export and checkpoint. [Map](../maps/pass-002.json), [source](../generated/pass-002/game.asm). [Toolkit](toolkit-issues.md) — no toolkit issues found.

[Review](pass2.py) checked the [R1 ledger](redirect/r1/ledger.json) against the exact pass-001 complement, decoding 3343 heads including the skips with effective switched pairs and fixed PRG 14/15. [Contracts](redirect/r1/result.md) and [operand scan](redirect/r1/scan) support these Static additions. Reused [scenarios](scenarios.json) including W extension to The End and timed return. Fetch counts above use pass-001 samples only, including alternate TAY. No new execution or natural selection inferred. No residual physical gaps to target with more play.

* R1-pairs verified +6249. Checked all 13 word tables across both leads, 30 split audio vectors and 29 triple targets for alignment. Physical $1396E follows indirect JMP and takes selectors 1..6 via biased $B95C,Y. Duplicated 563-byte arithmetic prefix matches across pairs. Repetitive rows and isolated separators between independent code boundaries have no conflicting paths. $1D2B2 likely data with lowest confidence, possible RAM address, no supported ROL entry.
* R1-actions verified +6428. Two apparent new flow conflicts resolve locally. BNE then BEQ prevent reaching $18450. $18514 uses selector minus two after 0/1 checks. Selector 4 at $18508 uses pair 2 weight directory $949F, four-byte rows, giving 04/05 at $18519 for results 2/3 and forcing BNE. Structural inference only. Action meanings and complete dynamic domains uncertain.
* R1-special verified +7. Physical $1C6E4 skip preserves Y on BNE or CMP fallthrough. BCC into $1C6E5 executes observed TAY. Region 701 now starts at common LDA, observed TAY evidence retained in skip comment, pass-001 map and traces. Mismatch $1FF65 rereads pair and joins BIT via second immediate NOP. Recovery uncertain. Both byte directives checked in generated source.

No unchanged retries warranted. Next refresh full commentary from pass-002, retaining prior source work and explaining alternate entry. Final editorial and fidelity gates remain open.

Round 2 [redirect](redirect/r2/result.md) checked the full classified graph for unexpected direct entries and tested split row offsets. No structural conflict or residual unknown bytes.
