# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly pass 001 — incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Header and all CHR included. 38,508 bytes of code and 223,643 other classified bytes. 1,233 regions all have evidence. 5,519 observed ROM instruction starts spanning 12,205 bytes, of which 10,135 bytes are supported by normal input and 2,070 additional bytes by edited-state samples. 16,995 instruction starts overall. Static closure carries no reachability claim. No commentary audit yet.

|Storage|Code|Other classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|0|8192|0|0|
|PRG 1|0|8192|0|0|
|PRG 2|244|7948|0|0|
|PRG 3|0|8192|0|0|
|PRG 4|0|8192|0|0|
|PRG 5|1323|6869|0|120|
|PRG 6|0|8192|0|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|2382|5809|1|1527|
|PRG 11|8131|60|1|2158|
|PRG 12|4309|3883|0|1281|
|PRG 13|7382|803|7|583|
|PRG 14|6887|1305|0|2577|
|PRG 15|7850|342|0|3959|
|CHR 0|0|8192|0|0|
|CHR 1|0|8192|0|0|
|CHR 2|0|8192|0|0|
|CHR 3|0|8192|0|0|
|CHR 4|0|8192|0|0|
|CHR 5|0|8192|0|0|
|CHR 6|0|8192|0|0|
|CHR 7|0|8192|0|0|
|CHR 8|0|8192|0|0|
|CHR 9|0|8192|0|0|
|CHR 10|0|8192|0|0|
|CHR 11|0|8192|0|0|
|CHR 12|0|8192|0|0|
|CHR 13|0|8192|0|0|
|CHR 14|0|8192|0|0|
|CHR 15|0|8192|0|0|

[Baseline](baseline-verification.json) verified once. [First checkpoint](pass-001-verification.json) and [reviewed checkpoint](pass-001-reviewed-verification.json) both validated and rebuilt byte identically. The latter includes data-reference evidence and corrects the description at $1A1D1. Current [state](state.json), [map](../maps/current.json), [frozen map](../maps/pass-001-reviewed.json), [source](../generated/pass-001-reviewed/game.asm). Verified SHA256 1b82b268b713672fcd022cbb41fd64154cdf17ac5e38bb6951ccbeb9d0755d94, map c0c833117fd8fc0b0baaa25f380caec209ed4ca2802e73cc35864cfd1f677e83. [Toolkit report](toolkit-issues.md), no toolkit issues found.

No incoming lead IDs. [Scenarios](scenarios.json) and [gameplay](gameplay.md) document normal startup, clubhouse, map, The Garden, pause and restart, plus RAM-driven visits through every other world, Magic Cave, ending and credits. Later samples brought diminishing new execution and no new structural ranges after handler closure. Boss victory remains unverified. No need to force isolated returns for coverage. All remaining gaps are single $60 bytes at $15D4D, $171BA, $1A040, $1A086, $1A094, $1A0D6, $1A0D7, $1A15A, $1A346. Review no-op handler slots versus boundary padding, especially the scene initialization sequence and neighboring accepted stubs. See [investigation](investigation.md).

### Evidence and open questions

All offsets include the header, all ranges half-open. [Vector probe](vectors1.py) ran static discovery with 500-instruction limits. $FF80/$C66C/$C61C yielded 18/7/6 candidates, no diagnostics before conservative bank stops. Reset writes MMC3, vectors and $C5A3 initialize memory. $C5DB synthesizes PRG-RAM code at $7E82 for palette output. Those fetches retain PRG-RAM identity and do not count toward ROM. $F077 and $F096 select slots $A000 and $8000. Fixed slots 14/15 remain in place. [Per-instruction graph](graph-pass-001.json) maps file offset to CPU address, proof type or trace stem, predecessor or contract origin and first observed context. Full accepted contexts and hits are in traces/*.json, schema in scenarios. [Graph](graph1.py), [opcode helper](ops1.py), [map construction](map1.py), [data review](refine1.py). Save scripts describe the initial pass, do not rerun on current state. Static views specify only slots needed plus fixed banks. Scripts use immutable input, check complete instruction spans against existing boundaries, exclude unofficial or conflicting paths, and stop at indirect control or unresolved cross-bank calls. Four hundred distinct dispatch targets agree with official-opcode closure without overlap. Indexed pointers are accepted in conjunction with these contracts, not by address alone.

* Bank 3 tile rows at $A037, stride $A4, dispatch through $D3E2..$D509 with index clamped below $61 by $D32A. Upper row cells are not claimed as targets. The parallel object rows at $A9D3..$AE52, $B353..$B652 use $80 strides and $B653 selector bytes. Load high/low into $0301/$0300, call $F096, push continuation minus 1 and JMP ($0300). $D401/$D443/$D485/$D4C7, $E3DB/$E8E0/$EA8E and $F85D resume from stack-created links. $F841 uses bank 1 scene fields and bank 13 targets, $91F1 in bank 12 uses nine local story handlers with carry-based continuation. The $C144 and $C23E runs repeat absolute-indexed RAM loads, $2007 writes and RTS with nearby indirect entries. Fixed launcher sequences preserve A around immediate bank selection. Static recognition includes local X-indexed parameter copies and object helpers, the $E7A3 alternate allocation path with register-save symmetry, four pairs of Y-initializing tail stubs at $1A41A, and bank 11 $8000 matching reordered fixed helpers at $F03D. See graph1.py for exact roots.
* Nested conditional exits repeatedly retain three-byte JMP joins after an early terminal. The independent constraints are exact three-byte gaps, surrounding conditional alternatives ending at that gap, a same-bank instruction-aligned common continuation, and parallel copies of the pattern across handlers. Two such joins at $17804/$17812 target the very same $9811 return immediately following the carry-clear return. $D3CF jumps to $D3D6 then $D3DD, the paired merge positions skipping two alternate bodies and balancing one saved byte before the zero-result path. This latter contract requires one extra byte on entry, not established for natural execution. These are static structural inferences, worth checking independently. No dead-code or historical compiler claims.
* [Layout proof](layout1.py) independently decodes all 93 scene indices, 91 distinct records. Six fields precede a bit stream with distance and length widths, literal flag, backward copy plus three, zero-distance stop. The bank 11 $9D5D loader, $E40F decoder and $FD92/$FDBE PPU path agree with adjacent exact ends, sometimes separated by one zero. Storage IDs 13..15 route to CHR via MMC3, hence $3AC10 onward is data including layouts and zero tails. Remaining CHR banks show repeated 16-byte two-plane tile structure and no competing streams in this directory. [Density sample](data1.py) shows the boundary at CHR 1 KiB unit 107. Additional bounded record chains decode in PRG 2, 9 and 12. Bank 12 story sources give ten such records in 9. [Cross-check](scan1.py) searched long decodable runs around data areas. Bank 2 $5590..$5684 is distinct code in the $8000 window. Repeated index and sequence patterns in banks 0, 1, 3, 4, 10 and between handlers agree with code boundaries and numeric data, though exact internal layouts remain unresolved. Review broad groups with any contrary fetch or handler evidence. Most short nonzero generic spans have direct indexed consumers recorded by refine1.py. $A125 is instead a pair of stepped nibble sequences separated and terminated by $88. $1A1D1 is two actor position pairs, not a four-byte initialization copy.
* Stored trace union, incremental ROM bytes in graph order, boot 6532, club 1454, garden (house) 468, play 1638, pause 43, later 269, late 107, cave 16, end 159, credits 434, puzzle 489, boss attempt 55, ice 26, space 119, finish 63, alt 193, rail 140. These are sample gains, not exclusive route reachability. Full causal traces were intentionally not collected. No aggregate loss. Selected images and snapshots are local.
* Residual $60 bytes are outside walked paths. In bank 13, compare $8030/$8076/$8084/$80C6..7/$814A/$8336 with the $A653/$A6B0 scene directory in bank 1. For example scenes 41 and 42 select $8083 and $8085, leaving $8084 between them. Check independent constraints on sibling return slots and repeated records. $15D4D and $171BA follow RTS instructions, with different surrounding contracts from scene initialization. A lone legal RTS, or absence of a caller, does not settle code versus data. Hand off these distinct questions to redirect after commentary. A targeted independent comparison is more useful than additional untargeted play.

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Resumed [pass-001-reviewed](pass-001-reviewed-verification.json). The independent physical coverage check found exactly nine missing bytes, within the ten-byte limit. The entire complement in decimal file [offset,length] pairs including the header was `[[89421,1],[94650,1],[106560,1],[106630,1],[106644,1],[106710,2],[106842,1],[107334,1]]`.

The user explicitly authorized generic Data of unknown meaning for these nine bytes alone, waiving the ordinary structural proof and further research. Added eight unlabeled map.annotate regions with Manual provenance and confidence 0.5 to express ambiguity. All nine $60 bytes could represent RTS instructions or padding. The [prior review](redirect/r01-returns/review.md) stands. No new evidence of role or reachability. The [four blocked leads](leads.json) remain unresolved, none consumed or created. No gameplay or further investigation. Execution coverage in the map stays at 12,205 bytes.

The original 1,233 regions are unchanged. The 1,241 regions now partition the file exactly, with 38,508 code and 223,652 other bytes including the nine exceptions. Header 16 classified, zero unknown. Each CHR bank 0 through 15 has 8,192 classified, zero unknown, using 8 KiB reporting units.

|PRG bank|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|244|7948|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|1323|6869|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|2382|5810|8192|0|
|11|8131|61|8192|0|
|12|4309|3883|8192|0|
|13|7382|810|8192|0|
|14|6887|1305|8192|0|
|15|7850|342|8192|0|

map.validate passed before and after the changes. map.save, map.export and [pass-002 verification](pass-002-verification.json) succeeded with a byte-identical rebuild. ROM SHA256 unchanged. State, current export and [checkpoint map](../maps/pass-002.json) share SHA256 `c2d4724f19ba18688f6a71987b944036986ddd7f5f8d846af70f0db88686e27b`. Hand off generated/pass-002 for commentary. [Toolkit report](toolkit-issues.md), no toolkit issues found.
