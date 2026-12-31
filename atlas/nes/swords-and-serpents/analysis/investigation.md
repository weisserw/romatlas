# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## D1 — pass-001 verified, classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Unique physical bytes from the validated internal state, including the header. Code 30296, other classified 100791. All 493 regions have evidence. Observed opcode starts 2417 covering 4783 instruction bytes. This combines natural and edited trials. Source commentary and editorial review pending.

|8 KiB PRG|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|5050|3142|8192|0|
|10|675|7517|8192|0|
|11|0|8192|8192|0|
|12|3478|4714|8192|0|
|13|5753|2438|8191|1|
|14|7767|425|8192|0|
|15|7573|619|8192|0|

[Baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) byte-identical to initialized input. map.validate, map.save, map.export and checkpoint succeeded. [Frozen map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm), [gameplay](gameplay.md), [scenarios](scenarios.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

No incoming leads. D1 reached a natural encounter and artificial staircase, dragon and Hall of Fame. Static flow and record checks in [investigation](investigation.md). Only file $1AA03 remains unknown, bank 13 at $A9F3 under [12,13,14,15]. Adjacent equip path tail-jumps to $E09C. The $60 alone cannot establish code. Redirect should check independent return contracts and alternate entry references.

### D1 evidence review

The notation 4, 5 or 6 before a switched CPU address denotes a 16 KiB UxROM selector. Effective slots are [2s,2s+1,14,15]. The fixed window needs only [null,null,14,15] when the switch is unknown. $C241 writes $C03F,Y with the matching value then returns, $C1EC temporarily maps audio selector 5 and restores $46. Physical file offsets include 16 header bytes.

- [RPC](d1/rpc.py), [decoder](d1/d.py), [traversal](d1/walk.py) and [annotation pass](d1/classify.py) are historical scripts for the initial empty map only. Do not rerun against current state. The vector-only discover_context run from $C049/$C047/$C0B4 visited 66 with 39 references, indirect stop at $C0E5. All candidates agreed with the expanded walk. Five analysis.pointers hypotheses from $C0FF matched PPU handlers with the common exit. The direct flow walk on analysis.decode records stops at jumps, indirect dispatch, RTS and RTI and checks conflicting starts. No overlaps or illegal flow stops. Fixed-to-window targets needing manual review were matched against explicit bank loads, wrapper contracts or fetched contexts, including selector 4 character UI, 5 sound and 6 inventory and events. Adjacent 3-byte JMP entries at $C000 and 4:$A4EC have coherent service contracts and same-bank handlers. 4:$BE8B copies controller owner to active port, consumed through $BEF8 → $C01B → $E262 → $E358, matching the assignments at $BF02. Alternate entry unobserved.
- $C9BC uses 8 controller slots and $EEB5 uses the spell index. 6:$A7CD contains action records pointing to flag checks at $A81E and $A87C and XP reward at $A8FF. The 5:$8173 split address consumer dispatches channel steps, including pitch offsets at $8281/$8289. $82F7 joins noise writer $8324 after transposition. $800D clears sound flags and silences $4015. The fixed $E40E wrapper preserves and restores the current bank around 4:$A501. These roles rely on data flow and return structure, not pointer values alone.
- $F580 run lengths and $E154 cross-bank increments match exact endpoints, including 14 picture streams and startup assets. $E538 templates occupy counted 16-byte groups up to PRG-relative $FA7E. The floor lists have aligned triple-FF ends and packed XY, all 16 scanned from 5:$A0EA. The last ends at $AB96. The generic intervals were checked against code boundaries, available indexed consumers, call signatures and repeated shapes including post-template sparse packed patterns, tile layouts and message blocks. Data grouping does not claim exact internal fields.
- Each [scenario](scenarios.json) links to compact analysis.contexts tuples [file offset, CPU PC, PRG banks, hits]. Port 1 reasserted after loads. Aggregate drops zero. Capacity zero intentionally dropped all instruction detail. Start, up, battle, stairs, dragon, win and ending windows respectively retained 237, 1335, 937, 523, 361, 532, 640 unique physical opcode addresses in their cumulative timelines and omitted 87591, 182926, 57807, 67661, 83588, 161358, 200278 detail events. A preliminary 120-frame fully traced step timed out at 30 s and was discarded, then short windows completed. No debugger register changes needed. The exact full end sequence was inspected through frame 4265. File [finale.png](d1/finale.png) records the terminal screen.
- Residual [0x1AA03,0x1AA04) lies between 6:$A9F0 JMP $E09C and $A9F4 PHA. No direct flow in the walk. Raw little-endian matches include $1A9A5 (overlapping operand/opcode), not by themselves callers. No supported fallback as data either. Separate return-path and dispatch analysis needed before classifying.

### R1 — pass-001 and C1

[Plan](redirect/r1/plan.md), [review and exact residual](redirect/r1/review.md), [static checks](redirect/r1/report.txt) and [leads](leads.json). Combined stack, vector, instruction overlap and comparative return evidence fails to resolve file $1AA03. All other immediate JMP/RTS pairs have an independently supported return target. Consumer and bound checks give four map evidence proposals without new bytes. No replay or edits to source/state.

## D2 — pass-002 verified, classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Unique internal map totals are 30296 code and 100791 other classified bytes. All 493 regions retain evidence. [D2 checks and edits](d2/revise.py) via map.load and map.annotate changed labels or evidence in 11 Static data regions only. No changes to IDs, bounds or code views. map.validate, map.save and map.export succeeded. [Map](../maps/pass-002.json), [assembly](../generated/pass-002/game.asm) and [verification](pass-002-verification.json) confirm byte-identical reconstruction. C1 preserved for commentary refresh. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|8 KiB PRG|Code|Other|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|0|8192|8192|0|
|6|0|8192|8192|0|
|7|0|8192|8192|0|
|8|0|8192|8192|0|
|9|5050|3142|8192|0|
|10|675|7517|8192|0|
|11|0|8192|8192|0|
|12|3478|4714|8192|0|
|13|5753|2438|8191|1|
|14|7767|425|8192|0|
|15|7573|619|8192|0|

[Lead outcomes](leads.json) from independent review of C1 consumers and input bytes under [12,13,14,15] for selector 6, [null,null,14,15] for fixed reads and [6,7,14,15] for selector 3. Each closes on present evidence.

- R1-floor — Verified floor caption directory with contiguous positioned strings, 15 gate rows plus sentinel, six bounded loot lists ending at $B5DF. Accepted all three renames.
- R1-fixed — Replaced two fill descriptions with wall and sprite palette lookups. Anchored mask AND at $EEA8 and seven side entries before $ED66. Selector 7 would index code and is outside the supported table.
- R1-mixed — Verified four action vectors and gate dialog, three stock lists and funds dialog, 16 field vectors and six counted hazard lists. Updated combined descriptions.
- R1-locations — Verified 259 distinct pairs and terminator. Both scans use an eight-bit ordinal. Retained generic sparse suffix after file $FC94.

Reused [D1 scenarios](scenarios.json) including ordinary battle and edited stairs, dragon and Hall of Fame. No new execution claims or trials. Aggregate observed coverage stays 2417 opcode starts and 4783 instruction bytes across natural and edited trials. [R1 review](redirect/r1/review.md) and [comparisons](redirect/r1/report.txt) still apply. File [$1AA03,$1AA04) in bank 13, CPU $A9F3 under [12,13,14,15], has no supported entry or data use. ShowNotice returns through the inherited stack after the tail jump. Other JMP then RTS pairs have separate return entries. Neither replay nor these data corrections distinguish a redundant RTS from residue. C1-return remains blocked pending independent entry, data or layout evidence.

## D3 — authorized batch exception

[Pass-003 evidence, counts and verification](progress.md#d3--pass-003-verified-under-the-users-batch-exception) carry forward D2 and [R2](redirect/r2/review.md). Only bank 13 changed, now 5753 code + 2438 proven other + 1 Manual Data fallback, zero unmapped. File [109059,109060) remains structurally ambiguous. The user authorized this sole exception. C1-return remains blocked, four repairs verified. No new trials. [Checkpoint](pass-003-verification.json) byte-identical.
