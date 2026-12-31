# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001 · incomplete

No incoming lead IDs. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both byte-identical. Validated state matches [checkpoint map](../maps/pass-001.json). [Counts](pass1/counts.md) follow.

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

Code 25050, non-code 106031 including header. All 665 regions have evidence. Sampled execution covers 4573 distinct physical opcode positions (4310 natural), spanning 9766 instruction bytes (9200 natural). No commentary review yet.

| PRG 8 KiB | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 4390 | 3800 | 8190 | 2 |
| 1 | 516 | 7676 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 864 | 7328 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 2518 | 5674 | 8192 | 0 |
| 11 | 1060 | 7132 | 8192 | 0 |
| 12 | 3490 | 4700 | 8190 | 2 |
| 13 | 549 | 7643 | 8192 | 0 |
| 14 | 5992 | 2199 | 8191 | 1 |
| 15 | 5671 | 2519 | 8190 | 2 |

Unknown file offsets inclusive $01399 $01A11 $1830A $1830B $1CC43 $1FD90 $1FD91

### Structural work

The scripts use 16 KiB UxROM page k internally. The switchable CPU window is [$8000,$C000) in 8 KiB banks [2k,2k+1], fixed slots [14,15] at $C000. Physical PRG starts at 16. Fixed code keeps switchable slots null in the map. Exact observed variants are in each scenario JSON under contexts. No CPU aliases to RAM counted.

* Validated reset polling and NMI register save contracts against $FFFA..FFFF. IRQ word zero. Static discovery with 2,000 budget returned 18 reset and 185 NMI candidates before conservative barriers ([reset](pass1/0xc000.json), [NMI](pass1/0xc6e0.json)). [Decoder extraction](pass1/ops.py) from configured binary, [control flow](pass1/cfg.py), [review of gaps](pass1/gaps.py), [candidate checks](pass1/check.py) and [annotations](pass1/apply.py) preserve exact methods. These scripts document the pass against initial empty state. Do not replay writes against later maps.
* Followed direct flow, both sides of branches, fallthrough after ordinary calls, accepted opcode roots and separately reviewed lower-window calls. Fixed slot dispatch uses writes to $D5BF+k (also stores at $7C00). $C076/$C07E and race calls at $C2B3/$C5B2/$C5CB/$C63B/$C661 select page 6. $C2F6 and $C618 select page 3 for buffered rendering. $C0DC and $C1B2 use page 0 for title and mouse-like menu. Page 0 $863B sets $04C9=2, enabling $C6EF to call the PPU writer $AF63. $C0EC and $D473 select page 5 $AB66, whose $ACAC table leads to outcome screens. $AD73 plays music and runs a timed display, $ADCB emits a color code, $AE09 initializes entry, $B003 draws the crash panel. The page 5/6 audio engines both have five jump stubs, register and channel state, and paired indirect command tables at $8B2E and $8D8C/D. Handler bodies consume Y-indexed stream bytes, update per-channel state and return. Pointer words alone were excluded as proof.
* Static fragments include page 0 $931B rejoining common hit test $9356 after an unconditional exit, $9381 disabling NMI before jumping to an ambiguous monitor entry, parallel PPU tile writers $9DF2 and $9E1A, shift/add multiply loop $B53F, fixed $EBB3 angle lookup feeding $EBBC, $ED21 four-byte motion check joining $ED2E, $F12F indexed fetch joining $F13A and $F884 Y scan returning to $F868. No live caller assumed. Fixed $FD82 onward has PPU setup, register frame save and restore, a $7FF0 handshake and dispatch that patches operands. Its CPU layout and control flow support monitor code even though self-modification does not work as ordinary UxROM writes.
* Two special cases matter for later review. $F872 LAX ($30),Y was fetched in race samples. At $E77A BIT consumes the bytes of LDA #0 to preserve A=1 from $E778. $E6F6 instead jumps to the observed $E77B LDA. Both reach $E77D STA $65. Map uses the three-byte static form to represent both with one physical owner. Execution counts retain the alternate fetch.
* Non-code checked against instructions, references, gap endpoints and repeated layout, including scans for plausible opcodes and hardware accesses ([scout](pass1/scout.py)). $D3AC uses five split sources, transferring 32 pages of planar patterns each. The fifth includes page 3 renderer code, retained as code. $F7AC selects page 4 sparse object streams via class and circuit indexed split addresses. Other large blocks include menu tile rows and attributes, scripted text, audio records, stepped tables, sparse tails and uniform runs. Labels summarize identifiable content. Generic Data can combine adjacent types, without claiming unique schemas or the extent of subobjects. Reference bases in annotations are operand addresses, not necessarily effective reads.

### Runtime and next questions

[Scenario ledger](scenarios.json) records parent chains, effective buttons, RAM patches, frames, PC gains and per-step evidence. [Gameplay](gameplay.md) covers published hypotheses. Early exploratory 125-frame trace hit a six-second timeout and was discarded before clean restart. Detail capacity zero intentionally drops raw events, aggregates had zero drops. The observed metric covers only sampled windows. [NES-01](toolkit-issues.md) covers silent neutral inputs before menu.

Class 1 controller route reached track 1, turning and pause. Branches reached sales, specifications and upgrade garage. $AEF2 matches 16 cells, with the second match setting $04DE=3 and $04EA=4. Wrote the second pattern to the menu snapshot, saw class 3 and used the $9229 hit test with cursor ($28,$72) to select circuit 9. Race samples confirmed $2F=8 and distinct traffic. $E6AF sets success $78=5 when progress matches target. $C431 returns through $C0F7 and $D456 tests nine marks starting at $04DF. Patching both conditions after track initialization gave a class 2 code from class 1, and the trophy from class 3. $78=1 separately reached crash loss. No untouched season win claimed. More ordinary races repeat these systems without an evident route to the residuals.

Redirect should inspect the three isolated RTS bytes $9389 and $9A01 on page 0 and $CC33 fixed, all bypassed by adjacent jumps. Look for independent stack, branch or shared epilogue evidence. At page 6 $82FA STA $27 follows RTS, just before a clear routine. Check homologous reset fragments and callers in the vehicle flow. Fixed $FD80 is targeted twice but starts with $3F $10 before STA $2000 at $FD82. Actual decoding runs into BRK, and a hypothetical patched immediate would need independent support. Examine monitor conventions and any patches. These are questions for redirect, not final rejections. No repeated gameplay or arbitrary entry injection appears discriminating.

## Redirect 1 • pass-001

[Attempt r1-contracts](redirect/r1-contracts/review.md) includes the exact internal complement and competing interpretations. R1-TRAVEL, R1-SCROLL, R1-MENU and weaker R1-ACCOUNT ready for review. R1-PREFIX blocked. [Handoff](handoffs/round-1-redirect.md).

## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Code 25055, non-code 106031 including header. All 669 regions have evidence. Sampled execution reused from pass-001 covers 4573 opcode positions (4310 natural), spanning 9766 instruction bytes (9200 natural).

| PRG 8 KiB | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 4392 | 3800 | 8192 | 0 |
| 1 | 516 | 7676 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 864 | 7328 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 2518 | 5674 | 8192 | 0 |
| 11 | 1060 | 7132 | 8192 | 0 |
| 12 | 3492 | 4700 | 8192 | 0 |
| 13 | 549 | 7643 | 8192 | 0 |
| 14 | 5993 | 2199 | 8192 | 0 |
| 15 | 5671 | 2519 | 8190 | 2 |

Unknown file offsets inclusive $1FD90 $1FD91

R1-TRAVEL, R1-SCROLL, R1-MENU and R1-ACCOUNT verified as static code (+5 bytes) by [contract and alignment tests](pass2/review.md). R1-PREFIX blocked on monitor entry versus data. Reused [scenario ledger](scenarios.json) through class 3 and trophy, no new execution. All prior regions retained. Validated, saved and exported state equals [pass-002](../maps/pass-002.json), [byte-identical rebuild](pass-002-verification.json). [NES-01](toolkit-issues.md) input workaround remains available, no new issues. Next review current source including all four new fragments and retain prefix uncertainty.

### Round 2 redirect · pass-002

[R1-PREFIX](redirect/r2-prefix/review.md) remains blocked. Both incoming paths supply A=0. Stored RLA crosses the setup, with no independent IRQ contract. The $3F10 race palette address is immediate. No actionable lead or independent split. [Exact complement and tests](redirect/r2-prefix/results.txt).

## Round 3 disassembly · pass-003 · complete under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Of 670 regions, 669 retain their original evidence for 131086 bytes (25055 code and 106031 non-code including the header). The other 2 bytes are a user-authorized batch fallback. Mapped non-code totals 106033 bytes including this exception. No new execution evidence. [Prior scenarios](scenarios.json) sampled 9766 instruction bytes, 9200 during ordinary play.

The internal pass-002 state matched the checkpoint and current export. Independent physical byte coverage across the whole image left exactly decimal `[[130448,2]]`, within the 10-byte cap. The user waived structural proof solely for that range, file $1FD90–91, fixed bank 15 at CPU $FD80–81 with slots [*,*,14,15]. Added region 670 via `map.annotate` as unlabeled generic Data, Manual provenance, confidence 0.0, meaning unknown. All earlier annotations remain unchanged.

[R1-PREFIX](redirect/r2-prefix/review.md) remains structurally ambiguous. Two jumps target $FD80 but the stored instruction overlaps the setup store and reaches BRK without an established handler. No independent data format was found. The [blocked hypothesis](leads.json) stays on record. The administrative fallback makes no execution or reachability claim. No investigation or gameplay repeated.

| PRG 8 KiB | Code | Supported non-code | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| 0 | 4392 | 3800 | 0 | 8192 | 0 |
| 1 | 516 | 7676 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 864 | 7328 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 2518 | 5674 | 0 | 8192 | 0 |
| 11 | 1060 | 7132 | 0 | 8192 | 0 |
| 12 | 3492 | 4700 | 0 | 8192 | 0 |
| 13 | 549 | 7643 | 0 | 8192 | 0 |
| 14 | 5993 | 2199 | 0 | 8192 | 0 |
| 15 | 5671 | 2519 | 2 | 8192 | 0 |

Internal validation passed before and after annotation. Saved state and portable export match [pass-003](../maps/pass-003.json), SHA-256 `043d8aa4cd1e3826fe07953d0bb30eb52fa8afd36480bc05b372e279c5545b6d`. Checkpoint map validation passed and [verification](pass-003-verification.json) confirmed a byte-identical rebuild. [NES-01](toolkit-issues.md) remains nonblocking. No new findings. Hand off to commentary to reconcile the new region and retain its uncertainty.

[Round 3 disassembly handoff](handoffs/round-3-disassembly.md)
