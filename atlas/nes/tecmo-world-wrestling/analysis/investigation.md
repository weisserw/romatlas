# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## D1 / pass-001 • incomplete

No incoming leads. No prior rejection inherited. Physical intervals use header-inclusive hex, end exclusive. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [discovery](d1-discovery.json), [classification script](d1-map.py), [debugger helpers](d1.py), [routes](scenarios.json). Script is historical, apply mode requires the original empty map. Do not reapply to populated state.

### Structural checks

- Mapper 1. Last bank reset FFE0 starts with SEI, PPU control and shift reset then writes control 1A from the replicated stub. Handoff from 14/15 to 0/1 in the high pair is visible in menu trace. Reset stubs at +3FE0..3FF9 of each 16 KiB bank share bytes, aligned vector trailers and loop targets. Distinguish the BFE0 alias at pages 2/3 (16 KiB numbering) from the high-slot view. Normal play fixes [0,1] below C000 and uses paired [2b,2b+1] above. BCF0 shifts A to FFFF five times. BF00 saves registers then drives DMA and frame update. Menu bank 4 vectors C805 and C8AF run NMI and RTI. Static vector discovery visited 72 with no diagnostics. Only use paths until mapper changes, transport the independently established fixed low pair, and follow cross-slot entries with known bank setup. Static context null high means unspecified.
- D1 tested the 90DD pointer hypothesis via analysis.pointers and decoded the indexed JMP consumer at 90DA. First handler 915D, 64 entries in that interval. Parallel opponent E800 (bank 1) consumes E80D through E88C, targeting both low and high handlers. Action records selected through bank 5 F800. C8EC and D0A9 in bank 5 each have 76 paired handlers with constant relocation and terminus at first handler. D543 in bank 7 uses a 1F mask. See dispatch dictionary for physical counts and all other before-handler intervals. C8F5 in bank 4, C316/C4E5 in bank 6 and C521 in bank 7 pop the return and index inline pairs. CF34 in bank 6 and C55B in bank 7 instead advance return by two. Traversal deliberately breaks fallthrough there. Branch, call, tail-jump and contiguous instruction closure from fetches and those contracts checked for overlaps and unexpected opcodes (none). No assumption that every selector occurs.
- Extra static anchors in d1-map.py include veneers BC00..0C and bank 5 C000..1E (aligned tail jumps to coherent services), C00D PPU HUD digit writes, C365 timer recomputation joining C376 and C6FC replay dispatch in bank 1 (880B after 87A6 bank setup). CA51 and CA6F parallel CA2C using DC/DExx and E0 streams into BD72 at nametable addresses. Bank 4 C3E5 masks C9 and translates screen glyphs via E1DC. Bank 5 D9B7 checks player flags like its neighbor, DC5E/DF23 are mirrored edge clamps on the 30-stride fighter blocks. Bank 6 C32D finishes a queue record at 040B+X and C6DE duplicates the 27 completion write/return immediately before it. These have structural support only unless traced. RAM 0680 code copies from 107B9 by C77E countdown 19..00 then calls D200 in bank 7. The map treats the 26 ROM bytes as an upload template, no ROM execution claim.
- Data bounded by terminated code and independent entries, inline-consumer checks, absolute/indexed reference review and repeated formats. Generic Data conveys non-code where finer layout uncertain. Large banks reviewed by sample windows and opcode-density outliers plus references. Sprite banks 2/3 have pointer grids and repeated offsets, confirmed by AE7E replay routine selecting bank 2 F550/F59A and bank 3 ED80, then B079 sprite rendering. Bank 4 menu lettering/layout, bank 5 action records, bank 6 credits/commentary, bank 7 ending text and sound command patterns separated from interpreter paths. Large resource labels describe groups including uniform tails, no claim of single contiguous table or full consumption. CHR is PPU pattern backing by board and header, no claim every tile displays. Small constants between terminated paths checked against references in d1-map.py. Physical 383C bit pattern next to DMC setup is non-code, actual sample fetch identity unconfirmed.

### Gameplay evidence

See [research](gameplay.md), [replay](scenarios.json), and traces/d1-*.json (per-window roots, hits, full contexts and summary). P2 manual override in scenarios is required for pair/grapple, absent from raw helper log. First attempt with singular input syntax had no actual buttons and was discarded for coverage. A preliminary 120-frame trace hit a 5s timeout and was not used. Final routes reached every requested budget with aggregate_dropped zero. Detail intentionally discarded at capacity 0. Snapshots session-local, clear after load and reassert inputs. Coverage is sampled. In merge order new physical instruction starts were menu 1036, gym 273, squat 3, exercise 0, ring 1651, fight 666, king 446, end 72, credits 208, mid 74, versus 89, pair 106, grapple 131, loss 291, squats 111. Excluded 14 distinct RAM offsets. Later natural hits can overlap earlier artificial results, evidence names the first accepted trace in merge order.
- Training snapshot f343 [0,1,8,9]. D433 increments opponent 91 and C0BB consumes it. Edit 91 to 06 or 0A before declining gym, confirm 0591 and in-ring loop. 8588 uses 0590/91 to select internal wrestler IDs. 896D checks inverse ordinal 0A then jumps 8A2E to victory bank 7 C003. From king f535 [0,1,2,3] write 20=0B,81=02 for result bit 08 at 8811 and P1 winner test 892E. Delay then stadium text confirms win. From clean ring f527 [0,1,2,3] use 20=0B,B1=02 then 25=01 after one frame to expire 8907 countdown. LOSER screen. No register edits. Later tournament, victory and loss are artificial. Further button variations unlikely to resolve remaining isolated gaps. Full credits roll and natural championship remain untested.

### Redirect questions

D1-Q1 physical 1E91..1E95 decodes LDX $3A / BPL $9ED5 with fallthrough $9E85, exactly the two neighboring dispatch destinations. Test A preservation, X liveness and $3A sign domain against adjacent alternatives. Strong structural candidate despite absent caller. D1-Q2 physical 5659..565C (bank 1 D649) between RTS and independent D64C. 40 99 82 has no direct reference identified. Inspect surrounding PPU code, indirect/split references and parallel layouts. D1-Q3 physical 519F,549D,1617C,16207 all isolated 60 after RTS. First pair is at matched player handlers, second pair after mirrored routines. Compare terminal conventions and early returns before treating as instructions or data. D1-Q4 physical 2D1C EA between action return and opponent dispatcher. Check for aligned or alternate entry evidence. No data decision from absence of coverage. No incoming lead IDs to close.

ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

Rounded percentage, incomplete. Physical 8 KiB PRG and CHR counts. Last column counts bytes of instructions with observed starts, including artificial execution. All 950 regions contain evidence, 85 labels. Static confidence 0.97, observed 1.0.

```
Bank Code Noncode Unknown ObservedCode
header 0 16 0 0
P00 7663 525 4 2154
P01 6280 1911 1 851
P02 5117 3070 5 1558
P03 3863 4329 0 80
P04 0 8192 0 0
P05 25 8167 0 0
P06 0 8192 0 0
P07 25 8167 0 0
P08 5598 2594 0 2783
P09 25 8167 0 0
P10 7660 532 0 979
P11 385 7805 2 105
P12 3528 4664 0 590
P13 25 8167 0 0
P14 2537 5655 0 1342
P15 25 8167 0 22
CHR each 00–15 0 8192 0 0
All 42756 219392 12 10464
```

RPC validation, save and export passed. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, original SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. [Checkpoint map](../maps/pass-001.json) SHA-256 f74cdcea8b53ea07671d132e93007995f3f084c6a6638fd91348ad89cc95de73. [Toolkit issues](toolkit-issues.md) has one confirmed NES-01 input issue, worked around using buttons arrays, no blockers.


## D2

Pass-002 incomplete. [Independent checks](d2.py), [R1 evidence](redirect/r1/handoff.md), [source](../generated/pass-002/game.asm). Resumed pass-001, all 950 original regions identical. Two verified [leads](leads.json), both Static at 0.97. Close both unless contrary evidence emerges.

- R1-Q1, Code 951 SelectDiveByScroll [1E91,1E95), MMC1 [0,1,null,null]. $9E66/6F/7C and their following jumps already choose the same two targets. $9E81 LDX ScrollX retains signed separation in A, BPL to $9ED5 or fall through to $9E85. Both reload X and compare action to $14. Earlier actions preserve A via TAX/TXA across the ±48 origin change, later ones adjust A by eight. SEC/CLC precede those adjustments. Even the held-pose quartet ADC #4 consumes carry cleared by the local CPX. Fixed pair through the signed shift at $9F4A. Matching ring $D3B6 test preserves a computed boundary. Operand semantics and both exact destinations argue against accidental data. Preceding JMP skips this block, entry and natural execution unresolved.
- R1-Q2, Data 952 ReverseHudTileIds [5659,565C), [0,1,2,3]. $D61F sets PPU address $227C. X=3 then LDA $D648,X / STA $2007 / DEX / BNE writes 82,99,40 from $D64B down through $D649. Zero exits to scroll restore. Neither RTS base nor $D64C queue touched. [Pair roots](../traces/d1-pair.json) in this view give two setups, six loads/stores, two exits, zero aggregate drops. Excluded same CPU aliases in [0,1,14,15]. Counts support execution of consumer only.
- Connected paths and constants already classified. Reused [progression](scenarios.json) through gym, versus, grapple, later opponents, loss, victory and assisted staff roll/final wait. No new runs or edits to emulation. No selector in these paths implicates the five singleton gaps. Preserve [R1 rejection review](redirect/r1/handoff.md) for R1-Q3a (519F,549D), Q3b (1617C,16207) and Q4 (2D1C). Matched endings do not distinguish redundant RTS from separators, EA can prefix the dispatcher or provide spacing. Reopen on distinct entry or independent layout evidence. Next commentary should replace both C1 uncertainty notes and retain the unresolved dive entry.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Rounded, incomplete. Physical 8 KiB banks. Observed code includes artificial scenarios. 952 evidence records, 87 labels.

```
Bank Code Noncode Unknown ObservedCode
header 0 16 0 0
P00 7667 525 0 2154
P01 6280 1911 1 851
P02 5117 3073 2 1558
P03 3863 4329 0 80
P04 0 8192 0 0
P05 25 8167 0 0
P06 0 8192 0 0
P07 25 8167 0 0
P08 5598 2594 0 2783
P09 25 8167 0 0
P10 7660 532 0 979
P11 385 7805 2 105
P12 3528 4664 0 590
P13 25 8167 0 0
P14 2537 5655 0 1342
P15 25 8167 0 22
CHR00 0 8192 0 0
CHR01 0 8192 0 0
CHR02 0 8192 0 0
CHR03 0 8192 0 0
CHR04 0 8192 0 0
CHR05 0 8192 0 0
CHR06 0 8192 0 0
CHR07 0 8192 0 0
CHR08 0 8192 0 0
CHR09 0 8192 0 0
CHR10 0 8192 0 0
CHR11 0 8192 0 0
CHR12 0 8192 0 0
CHR13 0 8192 0 0
CHR14 0 8192 0 0
CHR15 0 8192 0 0
All 42760 219395 5 10464
```

RPC validation, save and export passed. [Pass-002 verification](pass-002-verification.json) byte-identical to original SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. [Checkpoint](../maps/pass-002.json), current map and state SHA-256 944e04b1e2f12dfd5ef4e2784a3ddcb460e89ebfb520dfb936e0ad60fb835e9c. [Toolkit issues](toolkit-issues.md) unchanged, one confirmed NES-01 input bug with buttons-array workaround, no blocker or new findings.

## Round 3 disassembly — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Map coverage under the explicit user exception. Evidence supports 262,155 bytes (42,760 code and 219,395 non-code). The user explicitly authorized generic Data of unknown meaning for the following five one-byte ranges only, waiving structural proof. They exactly matched the pass-002 complement before annotation. Physical decimal [offset, length] includes the header.

| Range | Hex offset | 8 KiB PRG | Prior unresolved alternatives |
|---|---|---|---|
| [11548, 1] | 2D1C | 01 | R1-Q4 prefix NOP or spacing before the dispatcher |
| [20895, 1] | 519F | 02 | R1-Q3a separate RTS or spacing after a walk body |
| [21661, 1] | 549D | 02 | R1-Q3a separate RTS or spacing after a walk body |
| [90492, 1] | 1617C | 11 | R1-Q3b separate RTS or spacing after the outer return |
| [90631, 1] | 16207 | 11 | R1-Q3b separate RTS or spacing after the outer return |

Applied map.annotate with Manual provenance and zero structural confidence, IDs 953–957 in offset order. [R2 reasoning](redirect/r2/handoff.md) and [lead outcomes](leads.json) stand. No new research, execution or reachability claim. Observed code remains 10,464 bytes including assisted scenarios. All 952 prior regions unchanged.

Each PRG and CHR bank now has 8,192 mapped bytes and zero gaps. The header has 16 mapped bytes and zero gaps. Relative to the D2 bank table above, P01 now has 6,280 code and 1,912 non-code including one manual byte, P02 has 5,117 and 3,075 including two manual bytes, P11 has 385 and 7,807 including two manual bytes. All other rows unchanged. Total mapped non-code 219,400.

Validation, save and export succeeded. State, current and [pass-003](../maps/pass-003.json) match SHA-256 f8ef05ed30b330af3e7d182a6af85ee9e68e05479051e377190b5e9c15462ce9. Checked continuous coverage with no overlaps. [Rebuild](pass-003-verification.json) byte-identical to unchanged input SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. [NES-01](toolkit-issues.md) remains nonblocking with buttons-array workaround. No new toolkit findings. Hand off pass-003 for commentary with the five exceptions preserved.
