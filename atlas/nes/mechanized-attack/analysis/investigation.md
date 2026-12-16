# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · Structural evidence and unresolved tails

ROM classification: 100.00% (196622 / 196624 bytes classified; 2 bytes unknown).

Incomplete. Internal map with 264 Static regions. Header 16 classified, PRG 8 KiB banks 0 and 7 each 8191 classified and 1 unknown, PRG 1 through 6 and CHR 0 through 15 each 8192 classified and 0 unknown. No incoming lead IDs. [Checkpoint](pass-001-verification.json) confirms byte identity. [Routes](scenarios.json) and [screen samples](../traces/pass1.png) retain execution evidence. [NES-001](toolkit-issues.md) worked around. All offsets below prefixed by file refer to physical bytes including header. CPU values are hexadecimal.

- [dis1.py](dis1.py) checked reset $C000, NMI $CE2A and IRQ $CF0C in [0,1,6,7]. Static discover_context with 5000-instruction budget returned 43 candidates and no diagnostics, stopping on mapper-sensitive operations. Reset $C390 serializes control $1E. $C3D6 writes the bank shadow to $33 and shifts into $FFF0. Fixed PRG slots 6/7 survive the bank changes. The fixed code map intentionally leaves the variable slots null. $D19D selects pair 0/1 for $8000, $D12A for $A11F, NMI $CECE for $A048 and reset $C0C0 for $A020. Mode dispatch $D1D2 reads $D0C8 plus four times $051C and selects pair 4/5 before calling the ten entries. $AC00/$AC03 and $BA00 in that pair are ending and continue handlers. The code uses pair 2/3 for background data via $D71D.
- [graph1.py](graph1.py) with [d1.py](d1.py) walks direct calls, branches and successors using the configured toolkit's 6502 opcode metadata. The same 7077 instruction starts and 15778 bytes result with observed roots omitted. $C140–C199 is a regular JMP service array including three self-loops and a JMP to $CDBB. That routine doubles the selector, pops the JSR return, reads the indexed word after it and tail jumps. Hence 59 inline barriers, including actor-state lists surrounded by indexed constants. Their extents were checked against the adjacent code starts and loads, with $CAFA the first handler at $CAE8. At $805B selector 7 references $8069 inside the list, so it was excluded from traversal. The 76 word slots extend exactly to $80F3. Other handlers follow consistent state and object RAM contracts and return or rejoin the loop. No selector reachability assumed. $A29E AND #$1E proves the 16-word audio jump domain, and the selected code processes channel state. Separate $CDD6–CE29 is a structurally supported row-clear routine, caller unknown. No conflicting starts, BRKs or unofficial paths. No artificial state writes counted as execution.
- [map1.py](map1.py) records physical extents and per-region evidence. Repeated masks, notes and durations after the audio engine, background pages selected via $D96B/$D97B and $B800, sprite header pointers indexed at $CCA7, and stage script pointers indexed at $EEF8 account for the large data runs. Checked indexed and absolute references, record repetition and bank tails, searched data gaps for conflicting calls to known routines, compared every traced root against code. Isolated constant runs have their own references or pattern evidence. CHR is the 128 KiB header-declared graphics store. Zero runs are bounded by the adjacent structure or bank edge. The map makes no original packing or reachability claim.
- File $15BF, CPU $95AF [0,1,6,7]. $924B reads the directory at $92D7 with duplicate first pointer and eleven distinct 64-byte bodies ($92EF through $95AE). $9268 forms 8 times direction plus frame with carry clear on the supported path. The next byte $60 is outside the last body before the zero run. File $F394, CPU $F384 in slot 7, follows a terminating RTS at $F383 and precedes the zero tail. Neither CPU word appears as a literal little-endian address in PRG. No observed fetch, local fallthrough, or demonstrated record role. A lone RTS, terminator or padding tag are competing explanations. Redirect should test whether comparable bank endings or a producer of computed return addresses establishes either role independently. More ordinary play has no clear discriminating target. This is an easy-gain handoff, not a terminal rejection.

[Traces](../traces/) contain compact [file offset, CPU address, effective banks, hits] roots and trace summaries. Capacity zero deliberately discards detail, aggregate_dropped was zero. Early ignored presses are neutral probes only. Selected capture order is title, settings, choice, coast, train, armored vehicle, branch, ending, death, yes, no, reset. Screen frames and run evidence stay local.

## Round 2 · pass-002 verified

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

All 266 Static regions have evidence. Sorted internal coverage is contiguous with no overlap. The 264 prior regions are unchanged. Code 15778, non-code 180846 (Data 34987, Text 688, Padding 14099, Image 131072). Header 16/16 non-code. CHR 0–15 each 8192 non-code, zero unknown.

| PRG bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
|0|4199|3993|8192|0|
|1|1231|6961|8192|0|
|2|0|8192|8192|0|
|3|0|8192|8192|0|
|4|0|8192|8192|0|
|5|773|7419|8192|0|
|6|6386|1806|8192|0|
|7|3189|5003|8192|0|

[Leads](leads.json) R1-01 and R1-02 verified as one Static Data byte each at files $015BF and $0F394. [Independent check](dis2.py) and [redirect evidence](redirect/r1-tails/handoff.md) support the repeated boundary pattern outside the final motion body and intermission return. No new execution claim. [Reused routes](scenarios.json) include controller combat, settings, assisted train, boss, branching, continue and scrolling ending. Existing mixed natural and assisted traces cover 3179 starts and 6980 instruction bytes. Full credits duration untested and light gun unavailable. Neither discriminates these structural roles.

RPC and CLI validation passed. [Checkpoint](pass-002-verification.json) rebuilt [source](../generated/pass-002/game.asm) byte-identically. State, current and checkpoint map SHA-256 9f1fb4d4f972880778369f067ddccad98a46f3a26a1c2a10e0641e32d061c15f. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) retains one confirmed controller validation bug NES-001, no blocker or new finding. Structural classification complete. Commentary refresh and final editorial verification pending.

### Independent review and handoff

Run `python3 -B analysis/dis2.py` against frozen pass-001. Its linear walk uses each mapped execution view and checks all 7077 instruction starts independently of the redirect graph traversal. Neither destination receives a mapped branch, JSR or JMP. Neither address or predecessor occurs as a literal word in either order in PRG. The transfer exclusion in the map concerns established control flow. The [indirect and stack review](redirect/r1-tails/handoff.md) finds no other entry contract. This does not prove runtime unreachability.

- R1-01, $95AF [0,1,6,7]. [Motion](../commentary/source/game.asm#L3542) masks both indices to seven. Three shifts clear carry and yield a maximum combined index of 63. Duplicate base then eleven distinct bases at stride 64 end at $95AE inclusive. Even the broader doubled byte selector cannot put the candidate within a 64-byte window. A standalone RTS has no supporting entry. The boundary matches the two independent data controls below.
- R1-02, $F384 [null,null,6,7], mode 2 [4,5,6,7]. [Intermission](../commentary/source/game.asm#L10753) returns at $F35C, $F365 or $F383, the last required after STA $051C. Unlike this surplus $60, the second returns at file $255 and $ADB1 have explicit selectors at $7D and $AD24. The 8- and 9-zero queue cases require their own RTS immediately after INC. The spare-return interpretation is possible but lacks a distinct operation and fails to explain the repeated surplus after three data layouts.
- All four long zero runs following $60 have a single surplus byte at independently derived endpoints, one per 16 KiB PRG unit. The [strip consumer](../commentary/source/game.asm#L8333) and attribute offsets give 88+24 bytes per strip in [2,3,6,7]. Stored indices through 65 give file $5410 + 66 × 112 = $70F0 exclusive. Affine pointers continue into zeros, so this comparison concerns stored selectors only. Five [event scripts](../commentary/source/game.asm#L10248) in [4,5,6,7] consist of threshold $0020 and command $89 which sets negative status and returns. Last stub at file $AB43 ends before $AB46. Those two comparison bytes already fall within Data. No claim of an assembler convention, fill function, terminator or original intent.

Retain the isolated new bytes separately from adjacent payloads and zeros. Revisit only if conflicting evidence emerges. Commentary should refresh the two former Unknown sections and clarify the controls within BackgroundPatterns and StageEvents, then review the full current source. No new lead or gameplay prerequisite.
