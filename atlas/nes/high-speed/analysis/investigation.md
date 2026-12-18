# Investigation ledger

See the [round 2 decision](redirect/r2-exits/results.md) for the final five gaps. Earlier pass findings follow in chronological order.

## Pass 1 disassembly

No inbound lead IDs. [Scenarios](scenarios.json) and [gameplay](gameplay.md) document screen evidence and exact branches. All button sequences specify the complete port 1 buttons array on each step. Initial singular button/pressed probes were effectively neutral, verified from $0C and the adapter. Emulator step uses frames, max_operations 99,999,999 and timeout_ms 120000 per step. Reset trace before branches, zero detail capacity and Instruction filter. Dropped detail intentional. Each *Trace1.json and boot1.json contains final state, trace summary and accepted contextual roots including counts. Pilot 115-frame continuous trace reached 30-second deadline, discarded and replaced by short windows. ROM contexts only enter the graph. RAM $0740 execution is separate. $04=$42 is a bank-0 NMI state entering $C9A7 via $CFED. $CA2D reads $C9A0[$E6], selecting cannon, race or $DDB2 awards. $DE indexes $CBCE and $EF/4 indexes $CDFA. $D655 derives $FE. $D0BF normally sets $06A5=8 after $A668 sound idle, a direct bypass restored gameplay. $DDE7 distinguishes the second award and clears counters. Artificial results establish local mechanics and execution only.

### Structural evidence and handoff

- [RPC driver](rpc1.py), [bonus experiment](probe1.py), [routes](scenarios.json), [decoder helper](d1.py), [bounded graph](walk1.py), [reviewed annotations](build1.py), [incremental additions](extend1.py). Historical scripts describe this pass, not reapplication instructions. Use the saved state. The final-score shortcut deliberately takes over after first NMI PHP. $9079 resets presentation via $A86D, uses initialized $13 and score arrays, and ends in $FA70 with the next normal NMI resetting SP. Results screen observed, ordinary win condition untested.
- Static analysis.discover_context on three final-bank vectors, 2000-instruction maximum and no observed expansion, returned 48 candidates and 20 references. $FFD6 selects Y=0 and calls $FFDE before jumping $88DC. $FFDE and $FBC0 select MMC3 C7/C6, Y then Y+1, so normal context is [14,Y,Y+1,15]. Trampoline $FE80 stores A as $10, high byte $11=A0 set at startup, saves and restores the pair around JMP ($10). Only fixed slots needed when switchable slots unknown. Banked JMP interfaces at $A000 in pairs 2/4/6/8/12 end at repeated Rare notices. Pair 6 first slot supplies a data origin, not a proven jump. $A445/$A448/$A44B in pair 6 share BIT skip operands. Map decodes the longest linear view, with aliases explained there.
- Graph uses actual fetches, dispatch contracts and direct official control flow with 6502 lengths. Reconstructs only intended post-switch pair contracts. JSR $FBC0 with no immediate known Y discards variable slots. Resolved constant branches $A0B9 pair 4 (nonzero X count decrement exits via branch), $BE35 and $BE9B pair 2 prevent fallthrough into tables. Audit found no unrecognized instruction roots or instruction overlap except the two BIT skips. $CFC4/$CFED maps frame entries in pair 0. $C097 indexes 96 contact vectors ending at first adjacent handler, substantiated by ball X, velocity and score operations and common exits across the three groups. Pair 2 $AFA4 and $CD05 use $067B,X, double it and call through $AFBE. Handler arrays use matching $067x and $079x fields. Fixed $89B9 has five bounded rectangles and five handlers indexing coordinate bands before $B435 or $C373. Audio $ADB7 pair 6 command vectors lead to indexed ($27),Y parsers and common command continuation.
- Short independent contracts in pair 0 include $A89C converting ball occupancy to carry, $B267 alternate tile writer saving Y/X, $CD80 timer reload, $D4C1 nibble-pair HUD conversion and $D4D4 blank writer, $DAA2/$DAC2 alternate impulses to shared signed velocity paths. Fixed $E14B/$E14F/$E153/$E157 are four parallel STA/RTS sound slots, $F18B and $F197 gateway wrappers, $F48F quarters two 16-bit components, $FFF7 indirect jump through reset vector. Structural only unless trace says otherwise.
- For noncode checked gap boundaries against incoming control flow, indexed data references and register consumers, and inspected adjacent runs and repeated layouts. Explicit map entries carry exact offsets, provenance and format claims. Sample tags and decrement loop tile bank 9 suffix through bank 11 except duplicated 22-byte tail. Shift pages checked cell by cell. Metasprite structures follow $A135/$A184 in pair 12, with offset-2 groups of tile, X, Y and attribute until zero tile. CHR file storage excludes CHR RAM. Labels do not imply knowledge of original source symbols.
- Incomplete. No inbound leads to resolve. Next inspect copied mixed tails across physical banks 3/5/7 (compare $7C9A/$BC9A/$FC9A and equal suffixes without transferring execution status), and the $10F47 audio fragment versus pair 6. Identify exact cutoffs separately from stale instruction fragments. Trace pair 4 $B006 records and adjoining routines around physical $9016, and pair 0 ball-state entry paths in $1896-$1ACE. Mixed tables, indirect dispatch and copied partial routines need further boundary reasoning. No exhaustive interaction sweep. Returning this as an easy-gain handoff, not terminal rejection.

ROM classification: 95.75% (188261 / 196624 bytes classified; 8363 bytes unknown).

1134 regions with evidence, 62 labels. 45456 code and 142805 non-code. Trace windows cover 6373 distinct ROM instruction starts (13426 instruction bytes), 4071 natural and 2302 additional artificial starts. Observed map provenance covers 12973 bytes. Already supported static paths retain Static when subsequently exercised.

| Physical bank | Code | Data including text/images | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5489 | 2250 | 453 |
| PRG 1 | 6758 | 1427 | 7 |
| PRG 2 | 5314 | 2869 | 9 |
| PRG 3 | 3898 | 2110 | 2184 |
| PRG 4 | 2977 | 3398 | 1817 |
| PRG 5 | 3383 | 3133 | 1676 |
| PRG 6 | 2451 | 5741 | 0 |
| PRG 7 | 383 | 6069 | 1740 |
| PRG 8 | 2005 | 6036 | 151 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 1265 | 6637 | 290 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 4749 | 3440 | 3 |
| PRG 15 | 6784 | 1375 | 33 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |

[Exact physical gaps](pass-001-unknown.json), 45 ranges, end exclusive. [Verification](pass-001-verification.json), [checkpoint map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Validated and rebuilt byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Pass 2 disassembly handoff — incomplete

[Independent review and comparison of residual returns](pass2-review.md), [lead outcomes](leads.json), [annotations](pass2.py). R1-BALL, R1-OBJECT, R1-LIGHT, R1-HUD, R1-RACE, R1-COPY, R1-MASK and R1-SHORT verified in full. Added 3909 code and 4448 non-code bytes, all Static. No new leads. All prior regions preserved. Reviewed [progression](scenarios.json) through both awards and multiplayer standings. No replay. Rechecked trace coverage using [count2.py](count2.py).

Map validated in the server and on checkpoint. Current, saved and checkpoint map hash 378fea73c05f222d5628f1e63d9989a979967b628dd3069aa3571aa7021f61a9. Rebuild SHA-256 44ec71adcbde58f552618e04084c35060e34969ec17c7d7efd8de3eb2e981a9b. Pending current-source commentary and redirect review of physical $D74–D75, $2113, $5CEA, $6337 and $1933A. Rounded percentage does not imply completion.

ROM classification: 100.00% (196618 / 196624 bytes classified; 6 bytes unknown).

1260 regions with evidence, 183 labels. 49365 code and 147253 non-code. Trace windows cover 6373 distinct ROM instruction starts (13426 instruction bytes), 4071 natural and 2302 additional artificial starts. Observed map provenance covers 12973 bytes. Already supported static paths retain Static when subsequently exercised.

| Physical bank | Code | Data including text/images | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 5940 | 2250 | 2 |
| PRG 1 | 6764 | 1427 | 1 |
| PRG 2 | 5314 | 2877 | 1 |
| PRG 3 | 5022 | 3169 | 1 |
| PRG 4 | 3737 | 4455 | 0 |
| PRG 5 | 3924 | 4268 | 0 |
| PRG 6 | 2451 | 5741 | 0 |
| PRG 7 | 1135 | 7057 | 0 |
| PRG 8 | 2156 | 6036 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 1353 | 6838 | 1 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 4752 | 3440 | 0 |
| PRG 15 | 6817 | 1375 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |

[Exact physical gaps](pass-002-unknown.json), 5 ranges, end exclusive. [Verification](pass-002-verification.json), [checkpoint map](../maps/pass-002.json), [source](../generated/pass-002/game.asm). Validated and rebuilt byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Completion uses the user's explicit exception. Evidence supports 196,618 bytes, comprising 49,365 code and 147,253 non-code. The other six bring mapped non-code to 147,259 by manual decision only. Their meaning and code-versus-data status remain unresolved.

Independent union of non-Unknown physical ranges in the restored [pass-002 map](../maps/pass-002.json) left exactly the authorized decimal offset and length pairs [[3444,2],[8467,1],[23786,1],[25399,1],[103226,1]]. File offsets include the 16-byte header. The [exit review](redirect/r2-exits/results.md) remains applicable.

| File bytes inclusive | PRG bank | Region ID | Unresolved interpretation |
|---|---:|---:|---|
| $0D74–$0D75 | 0 | 1261 | No independent stack contract establishes a pull and return. |
| $2113 | 1 | 1262 | A return after a jump or residual data could precede the table. |
| $5CEA | 2 | 1263 | The jump and following table leave the possible return ambiguous. |
| $6337 | 3 | 1264 | No independent exit distinguishes a return from leftover data. |
| $1933A | 12 | 1265 | The eight-value lookup stops short of the possible return before the next routine. |

Only these gaps received map.annotate with kind Data, provenance Manual, confidence zero, unknown meaning and no labels or execution views. All 1,260 previous region records compared equal. The 1,265 current records cover the image once. No new execution, research or [lead](leads.json) changes. Prior windows still cover 6,373 instruction starts, including 4,071 natural and 2,302 additional assisted starts.

| Physical bank | Code | Supported non-code | Manual Data | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 0 | 5940 | 2250 | 2 | 8192 | 0 |
| PRG 1 | 6764 | 1427 | 1 | 8192 | 0 |
| PRG 2 | 5314 | 2877 | 1 | 8192 | 0 |
| PRG 3 | 5022 | 3169 | 1 | 8192 | 0 |
| PRG 4 | 3737 | 4455 | 0 | 8192 | 0 |
| PRG 5 | 3924 | 4268 | 0 | 8192 | 0 |
| PRG 6 | 2451 | 5741 | 0 | 8192 | 0 |
| PRG 7 | 1135 | 7057 | 0 | 8192 | 0 |
| PRG 8 | 2156 | 6036 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 12 | 1353 | 6838 | 1 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 14 | 4752 | 3440 | 0 | 8192 | 0 |
| PRG 15 | 6817 | 1375 | 0 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 | 8192 | 0 |

The configured toolkit validated the restored and updated stores. Saved state and [current export](../maps/current.json) match the validated [pass-003 map](../maps/pass-003.json) exactly. Map SHA-256 is `4879e857bb5c1209c01529fbd8191cd40d55fedf6c9a2afb78db83e519323bc6`. The [new source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). Original ROM SHA-256 remains `44ec71adcbde58f552618e04084c35060e34969ec17c7d7efd8de3eb2e981a9b`. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off to commentary for current-source review.

[Retained disassembly record](round3-disassembly.md).
