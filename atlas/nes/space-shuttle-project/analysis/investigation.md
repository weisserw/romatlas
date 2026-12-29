# Investigation ledger

At initialization no regions had been reviewed. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

Incomplete. One physical gap [0x1EB29,0x1EB2C), effective 8 KiB bank 15 at $AB19..AB1B. Counts include the 16-byte header. Total code 33060, non-code 229097. 341 regions, all with evidence, editorial review pending. Accepted opcode starts 1862 (3860 instruction bytes), of which 1023 starts (2148 bytes) have natural trace support. The rest were observed only with debugger shortcuts. Untraced frames do not count.

|8 KiB bank (decimal)|code|non-code|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|9|8183|8192|0|
|2|0|8192|8192|0|
|3|9|8183|8192|0|
|4|0|8192|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|0|8192|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|9|8183|8192|0|
|12|0|8192|8192|0|
|13|9|8183|8192|0|
|14|0|8192|8192|0|
|15|1142|7047|8189|3|
|16|258|7934|8192|0|
|17|9|8183|8192|0|
|18|0|8192|8192|0|
|19|9|8183|8192|0|
|20|0|8192|8192|0|
|21|9|8183|8192|0|
|22|0|8192|8192|0|
|23|9|8183|8192|0|
|24|258|7934|8192|0|
|25|9|8183|8192|0|
|26|6394|1798|8192|0|
|27|6078|2114|8192|0|
|28|8192|0|8192|0|
|29|4700|3492|8192|0|
|30|5871|2321|8192|0|
|31|59|8133|8192|0|

No incoming leads. See [routes and execution gains](scenarios.json), [gameplay](gameplay.md) and [pass evidence](d1/). map.validate passed, map.save and map.export succeeded. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical, image 0201456de72cc611d9143557b75e6a584336cb34d12be8dbe37301d4f2752b20 and [checkpoint map](../maps/pass-001.json) c544b05606b10593bf16663388a3e801fe0c465962eeacd561ba51598a84efc4. [Source](../generated/pass-001/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers.

### D1 evidence and handoff

All unprefixed bank identifiers below denote **hexadecimal 16 KiB MMC1 selections** b with effective slots [2b,2b+1,30,31] in decimal arithmetic. C000..FFFF code is in the fixed pair. File offsets include $10 header. [Map builder](d1/classify.py) contains exact intervals, labels, role justifications, and switch and high alias views. [CFG](d1/cfg.py) and [decoder helper](d1/read.py) retain the audit logic. The latter reads the configured toolkit's opcode metadata. [Discovery](d1/discover.py) on the initial empty store from inspected vectors and independently checked entries returned 121 matching candidates, 75 references, zero diagnostics, no budget stop at 800. Earlier 30-step FFF1 check confirmed stop at mapper store. CFG extends manually over serial MMC1 writes using the following contracts.

- FFFA words C003/FFF1/C006 select NMI/reset/IRQ. FFF1 resets mapper serial state, transferring via C000 to C439. C458 selects control 1E and C468 writes PRG 0E. Other 16 KiB tails contain identical reset bytes and high-vector placement. The high virtual views describe structural placement only. The suffix after the mapper write may execute from fixed bank instead. C857 serializes A, C7EE/C800 select $10/$11, NMI restores $0200. C4C7 through C52C set $11 and $0200, call C857 and jump to bank-specific handlers. C54A/C557 select 07 audio, C5B8..C610 select 0D, C47C selects 08, C4A9 selects 0C. C568 restores the active program bank. C0C9 selects from C40A for idle, buffered or unrolled updates, with C179/183/18D/197 targeting 0D's four 128-store blocks. 0D:$8000+$301*n reads $0295+256*n,Y and successive addresses into $2007 then returns. No assumption that raw pointer targets alone prove these paths.
- $20 denotes phase and $21 zero-based mission. $C52F selects 0E and jumps through DCDC, with duplicates for shared transitions. Independent mission/phase initialization, input polling, frame waits and matched retry paths support entries. 0D:$9618 selects deployment, recovery, rescue or construction. 0E:$AA3E dispatches retries by phase, which supplies the later.py and visits.py entry contracts. $A368 initializes approach after reentry, $A673 handles outcomes and $AA82 handles no attempts left. Fresh $FD stack isolates top-level nonreturning transitions. Successful images and trace windows are distinct evidence. The first short orbital attempts captured loaders, so direct retry gates plus longer settling were used. Early processes stopped after password and deploy2 traces. Extended variants completed. [Checklist](scenarios.json) records inputs, trace gain order, artificial status and restoration. All trace windows used capacity zero, retaining aggregate roots with no aggregate drops. Intentionally discarded detail counts are recorded. Startup hit wall timeout during the second step. [title.json](d1/title.json) gives exact attained cycle for cycle-based replay, separate from menu screenshot. Additional untraced startup check -180 at 10M operations/15s reached bank 0E. No RAM upload inferred.
- [Packet check](d1/assets.py) and map builder replicate C86E run/literal count+1 and FF FF termination for every graphics packet from directories through the final decoded endpoints. 00/01 yield 33/27 nametable and palette pairs, 02..07 yield 6/5/6/7/6/4 four-page pattern sets. 09 tile bitplanes, 0A/0B aligned frames and Y/X pairs match C742, C698 and C6B7. 08/0C nibble streams and fixed bank DMC bytes have separate consumers. End of decoder use may differ from end of data. Other non-code islands were checked for conflicting edges, adjacent return and branch boundaries, indexed operands, repeated value runs and paired structures. Bank 07's score exhibits LE track chains, repeated note lengths and masks. Bank 0D's numeric tail contains smooth paired coordinates and OAM-like quadruples. Fixed D774..DD6F has dozens of indexed references, palette, timing and mask groups. FA40..FE3F contains eight 128-character ASCII screen overlays. Map does not require original resource boundaries within generic groups.
- Independent static islands include 07:A753 pulse adjustment, AA04 carry add, AAEF/AB01 single/all-channel mute with shared register storage, 0E:8DF8 pattern transfer, fixed C5D2 effect bridge, C9C0/D5 transfer variants, CB49 indexed translation preserving Y, D120 upload copy, D2EC scroll loop and D3B4 frame-synchronized sound. These have matching operation, state and exit contracts. No natural caller asserted. A6D2 LDY #4 followed by BIT $02A0 spans the A6D5 alternate LDY #2 operand. Canonical map uses BIT, and alternate joins A6D7. The seven A6C4 destinations and two 0D effect families at 935A and 943A were checked against channel state and handler boundaries. No overlapping map bytes.
- Sole unresolved slice 07:AB19..1B (file 1EB29..2B) follows AB18 RTS, precedes AB1C register save helper. Bytes decode as ROR $06DF, adjacent to audio RAM but with no direct $06DF reference in accepted code, no LE AB19 word in image and no observed entry. AAEF and AB01 call AB1C, bypassing this prefix. A channel flag initializer falling through to save A/X/Y competes with a stray three-byte object. Neither legal decode nor lack of callers determines its role. Redirect should examine indexed audio state extents, possible $06DF aliases, status preservation, and independent helper variants before inferring an alternate entry. Broad scene routes don't discriminate this gap. No incoming lead IDs. All other structural bytes covered, no terminal exhaustion claim.

Next phase reviews full generated source, including the alternate BIT path, replicated tails and bank-sensitive transfers. Keep [saved store](state.json) and [checkpoint](pass-001-verification.json). Generated data fallback at the gap remains unknown.

### C1 handoff · pass-001

[Full source](../commentary/source/game.asm) reviewed and [verified](../commentary/verification.json). No change in evidence-backed classification. For [the remaining three bytes](../commentary/source/game.asm#L1784), combine the D1 call-site evidence with [ClearChannelArea](../commentary/source/game.asm#L11932), which includes $06DF in a broad reset. Compare with the narrower score clear and evaluate status and register effects as an independent alternate entry. [Question and limitations](../commentary/uncertainties.md). No incoming or proposed classification lead IDs.

## Round 2 disassembly · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural coverage complete. 33063 code, 229097 non-code including header, 342 regions with evidence. [R1-01 verified](d2/review.md), +3 Static code bytes at $AB19 in [14,15,30,31]. No known caller or meaning for the bit. All prior regions preserved. No further ready leads. Reused [D1 scenarios](scenarios.json) with 1862 traced starts (3860 bytes), including 1023 natural starts (2148 bytes). No new fetches or state edits.

|8 KiB bank (decimal)|code|non-code|classified|unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|9|8183|8192|0|
|2|0|8192|8192|0|
|3|9|8183|8192|0|
|4|0|8192|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|0|8192|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|9|8183|8192|0|
|12|0|8192|8192|0|
|13|9|8183|8192|0|
|14|0|8192|8192|0|
|15|1145|7047|8192|0|
|16|258|7934|8192|0|
|17|9|8183|8192|0|
|18|0|8192|8192|0|
|19|9|8183|8192|0|
|20|0|8192|8192|0|
|21|9|8183|8192|0|
|22|0|8192|8192|0|
|23|9|8183|8192|0|
|24|258|7934|8192|0|
|25|9|8183|8192|0|
|26|6394|1798|8192|0|
|27|6078|2114|8192|0|
|28|8192|0|8192|0|
|29|4700|3492|8192|0|
|30|5871|2321|8192|0|
|31|59|8133|8192|0|

[Internal validation, save and export](d2/result.txt) passed. [Validated checkpoint map](../maps/pass-002.json) SHA-256 00e6c95440b7414a242becc6857796f584b959242908362c8944ab6120b5d51b. [Generated assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) SHA-256 0201456de72cc611d9143557b75e6a584336cb34d12be8dbe37301d4f2752b20. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blocker. Overall completion pending current-source commentary, editorial review and final verification. Update the old unknown note and retain reachability limits.

### Round 2 redirect · pass-002

[Terminal review](redirect/r2/review.md) and [static playback model](redirect/r2/check.txt) distinguish programmed reads from storage. Countdown descriptors overlap following starts by one byte. Launch DAC can read 59 bytes of uniform FF including 29 delay commands. No conflict with physical roles. Empty unknown complement. R1-01 remains verified. No new proposals or observations.
