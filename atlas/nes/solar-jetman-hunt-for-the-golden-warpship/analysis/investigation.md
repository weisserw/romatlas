# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 — first disassembly, incomplete
No incoming lead IDs. [Verification](pass-001-verification.json), [map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [routes and gains](scenarios.json), [manual findings](gameplay.md). No terminal exhaustion claim.

### Address and code evidence
Wn denotes one 32 KiB AxROM window, slots [4n..4n+3]. For CPU x in $8000..FFFF its physical offset is 16 + 32768n + x - $8000. A latch write changes all four slots together. The $10 bit selects a nametable, leaving the PRG index unchanged. [Static walker](d1/cfg.py), [candidate and reference report](d1/annotation.log), [annotation rules](d1/map1.py) and [coverage merger](d1/gaps.py) record the actual roots, excluded edges, patterns and physical intervals. The initialized store was empty. A static-only analysis.discover_context at reset W0:$FF88, budget 200, identified SEI, LDA #0, STA $FFCB and stopped on that mapper store. Local traversal uses the toolkit decoder's length and legal mnemonic information. It follows both relative paths, JSR targets and return sites, direct jumps, stops at indirect jumps and returns, and handles known latch writes separately. Five diagnostic exits are expected. The apparent fallthrough to W0:$8066 is infeasible after DEY/BPL then BMI and the six-byte tag is also read and copied. The other four exits are RAM addresses $0596 and $05A9. Loops $D831 and $DD22 prove exact ROM origins of two RAM uploads, classified as ROM data. No RAM coverage credited.

* Reset and NMI at $FF88 and $FFE3 select W0. At $FFE9 W0 jumps through $050A. The W0 $D7D7 family installs interrupt handlers using X/Y immediates, including $B696 at $8178 and $B0B6 at $9142. Their stack resets, JMP continuations and register/PPU work support those entries. W4:$800F is the sound slot called after switching to 4 at $FF98. The common $FFAC routine saves $75, combines bank and mirroring bits, dispatches via $FFC8 JMP ($72), and restores its caller's mapping. Matching $FF88..FFCB templates in every window prove structural copies even for instructions after stores that actually fetch elsewhere. The leading JMP arrays are spaced by three, align with Y selectors and land at coherent service handlers. IRQ vectors point to RTI or a stacked-status fixup and RTI.
* Split target pairs at W0:$95F0/$95F7 (states 1..7), $A81A/$A844 (area callbacks) and $BE18/$BE23 (player type) feed JMP ($10), directly or via $BF0B. W1:$88E5 reads $89BC/$89C3. W4:$A650 doubles the command index and dereferences $A663. W7:$BD57 chooses separate callback tables by object sign, dereferencing via $BD7E. Positive IDs read $AA4D/$AA75 plus ID. Negative cases used in the walk start at ID $86, addresses $AA9D/$AAD2. ID $85 would produce $C6AB inside another path and was excluded. W7:$C6F8 uses $C5AF/$C5B4. Table spacing, adjacent aligned handlers operating on the expected indexed actor fields, return conventions and internal branch destinations support the selected routines. No claim of complete selector domains.
* Additional static contracts include W0:$9767 tile digit output via $9693, $8C7E fixed object slot via $8B00 columns, $967F decimal multiplication and addition, $B918 PPU writes, $BA9C..BD15 independent position/velocity variants, $D362 palette fading, $D40E paired subtraction, $D44A PPU writes, $D9CF slot scan and $DA18 bounded split arithmetic. Short alternate entries join matching bodies. $8440 chooses two existing title branches, $9EE7 clears $58 then enters $9EEB, $B7D3 calls the shared interrupt prologue, $DE34 fills a line with 1 instead of the adjacent zero option. W1:$901F starts OAM hiding at X=4. W2:$8FDE checks X then clears velocity fields. W7:$AC40/$ACC6 update typed objects, $B81E starts the free-slot loop at X=$17, $BBA3/$BC07 split A into high and low increments like W0:$BD0B, $BF0A initializes actor state and $D2E3 scans $0317 slots. Static confidence comes from the joint dataflow, bounded code gaps, branch alignment and neighboring field contracts. Natural entry unproven.
* W2:$8AC5/$8D57/$8E55/$8EF0/$8F8C each contain LDA #$C8. Branches can enter the second byte as INY to advance the record cursor. The single physical listing uses the two-byte view. Consult the second entry when commenting. No other overlapping candidates survived.

### Data evidence
[Inspection script](d1/review.py) checks absolute bases and both ends of intervals. [Screen](d1/screen.py) highlights long sequences of likely instructions for review. Examples recovered from those scans include W0 player routines, W4 audio handlers and W7 actor callbacks. Screening is heuristic and never an absence-of-code proof. Exact accepted spans and reasons are in the map. Direct bases are operand evidence, not runtime accesses. The small constant runs generally have indexed references bounded by transfers, with repeated offsets, masks, split addresses and numeric sequences. W2:$83E1 is a three-byte pi-digit pattern flanked by RTS and the next loader. W6:$892E sits between a return and a position routine and decoding across its numeric bytes leads to implausible I/O and a branch into constants. Large blocks combine independent endpoints with repeated bit masks, address tables, compact records, two-plane texture and/or run encodings. W1 includes tile placement and flag groups then image-like payloads, W2 indexed screens, W3 the map directory at $859A and tile runs, W4 object and channel stream directories, W5 transfers via $8217, W6 and W7 packed image and object assets. Exact interior resource boundaries generally unproven. Text splits include the finite credit sequence ending in $80 at W0:$D2E1, menu, equipment, system and cargo names. $FF runs called Padding are bounded by hardware code or vector structures.

### Runtime checks and limitations
[Scenarios](scenarios.json) link each PPM and JSON with actual PC, context, RAM $3B..41 after each segment, trace summary and ROM fetch offsets. Negative segment sizes mark traced frames. No aggregate loss, no successful route budget stop. Per-event detail intentionally discarded with zero capacity. One long initial tracing timeout was discarded, then shorter windows and segmented untraced waits were used. Unique ROM starts across retained windows 8,399, of which 5,842 have normal input support. Assisted and natural paths remain distinct. Each alternative restores its parent before writes. $D33C clears $3B and $8761 computes $EA from it. Changing $3B/$EA before landing to 11/3 gave visibly different terrain. $9398 is the post-message path requiring W0, empty foreground stack, initialized game state and $DB selector. $D899 tests $DE/$DF=FF/F0, then $93DD initializes area $1A. A frame-edge test was interrupted, so idle3 resumes later within the same frame after NMI. $DB=7 branches to $DE43, initializing the ending actors, and $D05E gates the roll on $031A. State 7 via $95C6 tests the transition requested at $A382. Shop uses the $8761 preflight entry. No conventional end-to-end progression inferred. Boss combat, unassisted late-game play and optional map equipment deferred. Extra play now mainly revisits classified services, with little prospect of resolving the remaining mapper slots.

### Residuals and redirect questions
Inclusive physical $00FFF9..FFFB, $017FF9..17FFB, $01FFF9..1FFFB, $027FF9..27FFB, $02FFF9..2FFFB, $037FF9..37FFB, $03FFF9..3FFFB are the seven W1..7:$FFE9 triplets. A repeated $4C followed by FF FF looks like a JMP $FFFF placeholder in the NMI continuation slot, yet both FF bytes could be fill. W0 has JMP ($050A) at precisely that slot. All normal NMI entries switch away before fetching it. Separate structural slot evidence from execution and assess how the aligned replicated boundaries discriminate placeholder/data versus a jump contract. W4:$8056 physical $020066 is an isolated RTS after JMP $FFAC and before the independently established $8057 service. The tail dispatcher already returns to the caller. Inspect other W4 callback conventions, possible inline stubs and action dispatch before deciding whether an independent one-byte stub has structural support. These are open questions for redirect, no failed selector blanket or terminal rejection. Review the windows' static secondary entries and dense payloads if contrary evidence appears.
ROM classification: 99.99% (262138 / 262160 bytes classified; 22 bytes unknown).

1470 regions with evidence, 46 labels. 57760 code, 204378 data including 2961 Text and 6592 Padding. 17338 map bytes marked Observed.

| PRG 8K | Code | All data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 7683 | 509 | 8192 | 0 |
| 1 | 7563 | 629 | 8192 | 0 |
| 2 | 7288 | 904 | 8192 | 0 |
| 3 | 2155 | 6037 | 8192 | 0 |
| 4 | 5890 | 2302 | 8192 | 0 |
| 5 | 80 | 8112 | 8192 | 0 |
| 6 | 244 | 7948 | 8192 | 0 |
| 7 | 211 | 7978 | 8189 | 3 |
| 8 | 4814 | 3378 | 8192 | 0 |
| 9 | 682 | 7510 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 655 | 7534 | 8189 | 3 |
| 12 | 1713 | 6479 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 74 | 8115 | 8189 | 3 |
| 16 | 1037 | 7154 | 8191 | 1 |
| 17 | 1239 | 6953 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 82 | 8107 | 8189 | 3 |
| 20 | 485 | 7707 | 8192 | 0 |
| 21 | 0 | 8192 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 82 | 8107 | 8189 | 3 |
| 24 | 1918 | 6274 | 8192 | 0 |
| 25 | 756 | 7436 | 8192 | 0 |
| 26 | 0 | 8192 | 8192 | 0 |
| 27 | 441 | 7748 | 8189 | 3 |
| 28 | 3025 | 5167 | 8192 | 0 |
| 29 | 4991 | 3201 | 8192 | 0 |
| 30 | 4558 | 3634 | 8192 | 0 |
| 31 | 94 | 8095 | 8189 | 3 |

## Round 1 redirect, pass-001
[Attempt and rejection review](redirect/r1-switch/review.md), [audit and exact complement](redirect/r1-switch/audit.txt), [handoff](handoffs/round-1-redirect.md). C1-NMI proposes seven shadow transfers, C1-RTS lacks a return or data contract. Last checkpoint and assisted ending check reached. No classification changes.

## Pass 002 — disassembly handoff, incomplete

Resumed pass-001. [Internal state](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [verification](pass-002-verification.json). Internal and exported maps validated. Rebuild byte-identical. Map SHA-256 a6b27d7f87e2baeb5a98c36ca2972117fe46d3bb66e303c45daf6fa06b481d38, ROM SHA-256 77a878028b7e11fadfb1f76899c8e64022783784092eb0e651f6369121741efe.

[C1-NMI verified](leads.json) by [independent decoding](d2/check.txt) using [this script](d2/check.py) on pass-001 with --apply. W1–7 map [4w..4w+3]. Physical starts $00FFF9, $017FF9, $01FFF9, $027FF9, $02FFF9, $037FF9 and $03FFF9 each gain three Static Code bytes. Both vectors place a transfer after six bytes of setup, switching to W0. Reset preserves JMP even where execution switches away. Sound likewise preserves JSR after mapping W4. At $FFE9, W0's JMP ($050A) independently places the end at $FFEC. Treating $4C as a marker plus earlier FF fill would leave unexplained the jump opcode exactly at this vector-determined position in an otherwise aligned template. Accept JMP $FFFF as a shadow slot only. $FFFF holds the high IRQ vector byte, varying across copies. No target discovery or execution claim.

C1-RTS remains blocked at file $020066, W4 [16..19] $8056, byte $60. [Prior review](redirect/r1-switch/review.md) and [audit](redirect/r1-switch/audit.txt) show JMP $FFAC at $8053, no stack return here and independent $8057 service. Neither residual epilogue nor spare byte has independent support. Reopen on new entry, redundant epilogue pattern or data use. Reused [scenarios](scenarios.json) through natural flight and assisted late terrain, final encounter, victory check and credits. No new route addresses the residual. No replay. 8,975 distinct sampled ROM starts including 5,842 natural. [NES-001](toolkit-issues.md) remains one confirmed nonblocking input API/documentation bug. No new issues. Full current-source commentary and editorial acceptance pending. 20 GiB free, no scratch used.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

1477 regions with evidence, 53 labels. 57781 code, 204378 data including 2961 Text and 6592 Padding. 17338 map bytes marked Observed.

| PRG 8K | Code | All data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 7683 | 509 | 8192 | 0 |
| 1 | 7563 | 629 | 8192 | 0 |
| 2 | 7288 | 904 | 8192 | 0 |
| 3 | 2155 | 6037 | 8192 | 0 |
| 4 | 5890 | 2302 | 8192 | 0 |
| 5 | 80 | 8112 | 8192 | 0 |
| 6 | 244 | 7948 | 8192 | 0 |
| 7 | 214 | 7978 | 8192 | 0 |
| 8 | 4814 | 3378 | 8192 | 0 |
| 9 | 682 | 7510 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 658 | 7534 | 8192 | 0 |
| 12 | 1713 | 6479 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 77 | 8115 | 8192 | 0 |
| 16 | 1037 | 7154 | 8191 | 1 |
| 17 | 1239 | 6953 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 85 | 8107 | 8192 | 0 |
| 20 | 485 | 7707 | 8192 | 0 |
| 21 | 0 | 8192 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 85 | 8107 | 8192 | 0 |
| 24 | 1918 | 6274 | 8192 | 0 |
| 25 | 756 | 7436 | 8192 | 0 |
| 26 | 0 | 8192 | 8192 | 0 |
| 27 | 444 | 7748 | 8192 | 0 |
| 28 | 3025 | 5167 | 8192 | 0 |
| 29 | 4991 | 3201 | 8192 | 0 |
| 30 | 4558 | 3634 | 8192 | 0 |
| 31 | 97 | 8095 | 8192 | 0 |

## Round 3 disassembly — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof. The validated pass-002 physical complement matched decimal [[131174,1]] exactly, within the ten-byte limit. Added only unlabeled Manual Data at file $020066, W4 [16..19] $8056, confidence 0.5, meaning unknown. [C1-RTS](redirect/r2-epilogue/review.md) remains ambiguous between a residual return and a spare byte. No new evidence or gameplay. C1-NMI unchanged.

[Handoff and bank counts](handoffs/round-3-disassembly.md) cover 57,781 code and 204,379 data bytes including the header. Every PRG bank has 8,192 classified and zero unknown. Bank 16 now has 1,037 code and 7,155 data. [Pass-003](../maps/pass-003.json) matches state and current map. Both validations passed and the [rebuild](pass-003-verification.json) is byte-identical. [Scenarios](scenarios.json) unchanged at 8,975 sampled starts including 5,842 unassisted. No new issues beyond [NES-001](toolkit-issues.md). Commentary pending. 20 GiB free, no scratch.

## Pass-003 closure

[Commentary](handoffs/round-3-commentary.md), [redirect closure](handoffs/round-3-redirect.md) and [strict editorial audit](../commentary/audit.json) complete. Zero unknown map bytes. Structural evidence covers 262,159 bytes. The user-authorized Manual Data exception for [[131174,1]] leaves the original C1-RTS question open. No ready leads.
