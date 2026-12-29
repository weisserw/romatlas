# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.
## Round 1 disassembly handoff

**Incomplete.** No incoming leads or prior analysis to supersede. The [initialized baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical. Internal [state](state.json) validated and equals [current](../maps/current.json) and [pass-001 map](../maps/pass-001.json). [Source](../generated/pass-001/game.asm) and all captures stay local. No toolkit issues found, see [report](toolkit-issues.md). No toolkit blocker. Initial short trace timed out with the default step timeout, then larger explicit limits worked. One longer ramp attempt ended externally and was replaced by shorter replay. No hardware accuracy claim.

### Scope and reproduction

Use [scenarios](scenarios.json) in order with [play.py](d1/play.py) and [room.py](d1/room.py), see [gameplay](gameplay.md) and [route logs](d1/routes.log) for exact budgets and endpoint banks. Logs from independent forks can interleave. Snapshot imports restore CPU, buttons are explicitly reasserted. PNG and RAM stems match capture names. Trace capacity zero deliberately discarded detail. Per-window .ctx files preserve summary, drops, hits and exact contexts, with no aggregate overflow. Each clear starts a fresh timeline. Nontraced gaps and reached targets are excluded. Early tests verified reset and title timing before the retained replay. No ROM or register edits.

Controller-only title, opening, trading, street, Rad Pack and later levels use normal inputs including a built-in shortcut. At [unlock](d1/unlock.png), $05A7 reached 4 after Start A Select B on port 2. From this snapshot Right, Left, Up separately initialized [Mall](d1/mall.png), [Beach](d1/beach.png), [Warehouse](d1/planet.png). [Stunt](d1/stunt.png) shows the half-pipe timer advancing after title Select. Repeating the same interactions has diminishing value relative to static dispatch review. No exhaustive reward or collision search.

For artificial branches from unlock, stop after port 2 Up at $B0E1 in [16,17,30,31], then write $04F6=FF or separately $04F7=41 before room setup. $B10A reads $AF0A,X, $B1BE calls $E3D7 and pair 4/5 $90C0 selects rooftop spawn $9204 for the flag, or $9149 checks room $41 for object AD. Compare [rooftop](d1/boss.png), [fight](d1/fight.png), [pickup](d1/permit.png), associated RAM and bossinit/boss/permit/item contexts. [Success](d1/ending.png) follows $04D8=$FA=6, $035D=0F at key. From boss use 4 instead of 6, as queued by the $D8BA path after the permit condition. Start during [night](d1/final.png) reached [terminal ramp](d1/end2.png). These reproduce $C8D9 writes with banks [0,1,30,31]. No claim of defeating the boss naturally. No separate credits transition known.

### Static decisions

Addresses below are hex CPU addresses unless physical is specified. In scripts i is a 16 KiB pair number, file offset 10 + i × 4000 + low 14 bits. Normal MMC1 view is [2i,2i+1,30,31]. Fixed routines omit unknown low banks. [Vector discovery](d1/vectors.json) produced 66 candidates without budget exhaustion from the validated NMI/reset/IRQ entries, first page retained. $C4B3 waits for video, selects pair 5 through $C3F1, jumps to $A091. $CADD saves registers and dispatches through RAM $A9 or takes title/ramp overrides. $D02A reprograms DMC. No RAM stub classified as ROM.

[Opcode metadata](d1/op.py), [physical address and trace checks](d1/model.py), [static graph](d1/static.py), [handlers](d1/extra.py), [split targets](d1/batch.py) and [sibling examination](d1/close.py) underpin [annotation plan](d1/plan.json), applied via [write.py](d1/write.py) with [final object table](d1/add.py). Scripts document the initial build, do not apply to a populated state. Graph traversal checks overlap and illegal decode, follows same-window direct transfers, treats indirect jumps as barriers, and omits unresolved fixed-to-switched targets. Bank-specific entry contracts come from selector wrappers and state conventions. Continuations use their storage window only. In particular the CPU slot of instructions in the fixed pair does not depend on the lower pair after a mapper write. $F79B and $CB18 index 19 split vectors each, $822B indexes 25 actions. $913A selects trick handlers, $82AC in video pair 1 reads command columns at $B684 and $B6A7. The anomalous $AC21 pair was not a code seed. $E253 dispatches via $E256/$E26E. Handler families use repeated typed state tests, bounded movement adjustments, common tail calls, register and stack discipline. Examples include $B512 onward testing Y, controller bits and $038D, and $EBB6, $EC55, $ECEA building three OAM entries through $F081 and $EDAA. Evidence is structural unless sampled.

Pair 7 is physically distinct and exactly identical across all 16384 bytes to fixed pair 15, including vector values, absolute intra-window operands, data islands and code boundaries. The structural upper-slot view [null,null,14,15] is consistent with MMC1 32 KiB mode, e.g. [12,13,14,15]. It describes the encoded link addresses of a duplicated bank. Actual use in this view, execution through other aliases and original purpose are unresolved. No observed provenance transferred. Retain separate residuals.

[Data review](d1/audit.py) checked additional plausible control sequences inside gaps alongside absolute stores, direct references, neighboring consumers and repeated layouts. No unopposed code claim rests only on decoding. For example apparent RTIs in pair 2 at B30A onward recur inside packed records with no interrupt prologue, and apparent branches at pair 0 A84E are repeating D041 words. Pairs 2/3 show page dictionaries and grouped fields, pair 4 sprite components selected through $F402, pair 8 tile runs and room tables, pair 14 repeating music patterns after the driver. Pair 5 title samples end in $0F as tested at $A0A9. Pairs 9–13 have repeated $800D player called via $C8C2 with split addresses and delay columns. Each component is tested before unpacking to $4011. Terminators align with all next sample starts. Text and packed controls sometimes share generic Data spans where internal boundaries remain uncertain. Generic roles and $FF tail padding are structural, not claims about unique consumers or original layout. CHR classified by header and separate pattern address space. Revisit any span contradicted by future code evidence.

### Redirect questions

[Counts and exact complement](d1/counts.md) list 18 intervals. Isolated $60s at pair 0 B219/B3A6/B48E/B4B5 and pair 1 8574, plus DC72/DDA7/EF26/EF32 in both copies, frequently follow terminal paths or repeat RTS. Some conditional branches step past these exact bytes. Test dispatch columns and repeated handler epilogues for deliberate empty actions versus artifacts. Raw adjacent little-endian hits including B3A6 lack selector semantics. At C1D9 and D582 the jumps repeat nearby transfers into $A114 or $D4D7 but no incoming direct edge was established. Inspect table-encoded callers and duplicated handler templates before claiming stubs. At pair 5 A0ED–A0F3, three NOPs, JMP $A099 and RTS follow an unconditional jump to the same loop. Distinguish an alternative timing tail from filler or a disconnected return via other PCM loops. These ambiguities survive the direct graph and sampled states. No ready incoming lead IDs attempted. Editorial coverage still pending.
ROM classification: 99.99% (393200 / 393232 bytes classified; 32 bytes unknown).

58050 code and 335150 non-code bytes. All 1148 regions have structural evidence, 75 labels. No editorial review yet. Sampled 5874 distinct PRG instruction starts covering 12916 bytes, 11342 controller-only and 1574 additional bytes seen only after RAM edits.

| Physical unit | Code | Data incl. text, graphics, padding | Unknown | Sampled code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 7199 | 993 | 0 | 2317 |
| PRG 1 | 6316 | 1872 | 4 | 1644 |
| PRG 2 | 2185 | 6006 | 1 | 1229 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 1506 | 6686 | 0 | 1018 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 1283 | 6909 | 0 | 180 |
| PRG 11 | 1958 | 6227 | 7 | 642 |
| PRG 12 | 6111 | 2081 | 0 | 934 |
| PRG 13 | 1976 | 6216 | 0 | 181 |
| PRG 14 | 7269 | 915 | 8 | 0 |
| PRG 15 | 5198 | 2992 | 2 | 0 |
| PRG 16 | 13 | 8179 | 0 | 0 |
| PRG 17 | 1036 | 7156 | 0 | 297 |
| PRG 18 | 128 | 8064 | 0 | 0 |
| PRG 19 | 0 | 8192 | 0 | 0 |
| PRG 20 | 128 | 8064 | 0 | 0 |
| PRG 21 | 1394 | 6798 | 0 | 28 |
| PRG 22 | 128 | 8064 | 0 | 0 |
| PRG 23 | 0 | 8192 | 0 | 0 |
| PRG 24 | 128 | 8064 | 0 | 0 |
| PRG 25 | 0 | 8192 | 0 | 0 |
| PRG 26 | 128 | 8064 | 0 | 88 |
| PRG 27 | 0 | 8192 | 0 | 0 |
| PRG 28 | 1499 | 6693 | 0 | 1033 |
| PRG 29 | 0 | 8192 | 0 | 0 |
| PRG 30 | 7269 | 915 | 8 | 2297 |
| PRG 31 | 5198 | 2992 | 2 | 1028 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Remaining physical file ranges, inclusive, in hex. `03229–03229`, `033B6–033B6`, `0349E–0349E`, `034C5–034C5`, `04584–04584`, `160FD–16103`, `1C1E9–1C1EB`, `1D592–1D594`, `1DC82–1DC82`, `1DDB7–1DDB7`, `1EF36–1EF36`, `1EF42–1EF42`, `3C1E9–3C1EB`, `3D592–3D594`, `3DC82–3DC82`, `3DDB7–3DDB7`, `3EF36–3EF36`, `3EF42–3EF42`.

## Redirect pass-001

[Exact complement](redirect/r1-exits/check.txt) and [dispositions](redirect/r1-exits/handoff.md). Four leads propose 27 bytes of 32. No map changes.

### Round 2 disassembly • incomplete

[Pass-002](pass-002-verification.json) byte-identical, state validated and matches [checkpoint](../maps/pass-002.json) and current. [Review and handoff](d2/handoff.md), [ranges and evidence](d2/review.txt), [confidence and views](d2/plan.json), [lead history](leads.json). Verified R1-TILE +11, R1-PAIR +6, R1-CHASE +4 and R1-PCM +6, all Static. Reused [progression](scenarios.json), no new execution or patches. Five ambiguous return bytes remain. Commentary next. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

58077 code and 335150 non-code bytes. All 1162 regions have structural evidence, 75 labels. Round 2 commentary pending. Sampled 5874 distinct PRG instruction starts covering 12916 bytes, 11342 controller-only and 1574 additional bytes seen only after RAM edits.

| Physical unit | Code | Data incl. text, graphics, padding | Unknown | Sampled code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 7199 | 993 | 0 | 2317 |
| PRG 1 | 6319 | 1872 | 1 | 1644 |
| PRG 2 | 2185 | 6006 | 1 | 1229 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 1506 | 6686 | 0 | 1018 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 1283 | 6909 | 0 | 180 |
| PRG 11 | 1964 | 6227 | 1 | 642 |
| PRG 12 | 6111 | 2081 | 0 | 934 |
| PRG 13 | 1976 | 6216 | 0 | 181 |
| PRG 14 | 7277 | 915 | 0 | 0 |
| PRG 15 | 5199 | 2992 | 1 | 0 |
| PRG 16 | 13 | 8179 | 0 | 0 |
| PRG 17 | 1036 | 7156 | 0 | 297 |
| PRG 18 | 128 | 8064 | 0 | 0 |
| PRG 19 | 0 | 8192 | 0 | 0 |
| PRG 20 | 128 | 8064 | 0 | 0 |
| PRG 21 | 1394 | 6798 | 0 | 28 |
| PRG 22 | 128 | 8064 | 0 | 0 |
| PRG 23 | 0 | 8192 | 0 | 0 |
| PRG 24 | 128 | 8064 | 0 | 0 |
| PRG 25 | 0 | 8192 | 0 | 0 |
| PRG 26 | 128 | 8064 | 0 | 88 |
| PRG 27 | 0 | 8192 | 0 | 0 |
| PRG 28 | 1499 | 6693 | 0 | 1033 |
| PRG 29 | 0 | 8192 | 0 | 0 |
| PRG 30 | 7277 | 915 | 0 | 2297 |
| PRG 31 | 5199 | 2992 | 1 | 1028 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Remaining physical file ranges, inclusive, in hex. `0349E–0349E`, `04584–04584`, `16103–16103`, `1EF42–1EF42`, `3EF42–3EF42`.

### Round 3 disassembly • structural coverage complete

[Verified rebuild](pass-003-verification.json) byte-identical. Internal state validated and equal to current and [pass-003](../maps/pass-003.json). [Independent review](d3/handoff.md), [views and evidence](d3/plan.json), [lead outcomes](leads.json). Verified Static returns R2-LAYOUT +1, R2-VIDEO +1, R2-LANDING +2, R2-TITLE +1. A0F3 weakest, warm frame preserved but no entry inferred. Reused [progression and warm experiment](scenarios.json), no additional inputs, edits or observed coverage. Commentary and editorial gates pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

58082 code and 335150 non-code bytes. All 1167 regions have structural evidence, 75 labels. Round 3 commentary pending. Round 1 retained trace sample includes 5874 distinct PRG instruction starts covering 12916 bytes, 11342 controller-only and 1574 additional bytes seen only after RAM edits.

| Physical unit | Code | Data incl. text, graphics, padding | Unknown | Sampled code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 7199 | 993 | 0 | 2317 |
| PRG 1 | 6320 | 1872 | 0 | 1644 |
| PRG 2 | 2186 | 6006 | 0 | 1229 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 1506 | 6686 | 0 | 1018 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 1283 | 6909 | 0 | 180 |
| PRG 11 | 1965 | 6227 | 0 | 642 |
| PRG 12 | 6111 | 2081 | 0 | 934 |
| PRG 13 | 1976 | 6216 | 0 | 181 |
| PRG 14 | 7277 | 915 | 0 | 0 |
| PRG 15 | 5200 | 2992 | 0 | 0 |
| PRG 16 | 13 | 8179 | 0 | 0 |
| PRG 17 | 1036 | 7156 | 0 | 297 |
| PRG 18 | 128 | 8064 | 0 | 0 |
| PRG 19 | 0 | 8192 | 0 | 0 |
| PRG 20 | 128 | 8064 | 0 | 0 |
| PRG 21 | 1394 | 6798 | 0 | 28 |
| PRG 22 | 128 | 8064 | 0 | 0 |
| PRG 23 | 0 | 8192 | 0 | 0 |
| PRG 24 | 128 | 8064 | 0 | 0 |
| PRG 25 | 0 | 8192 | 0 | 0 |
| PRG 26 | 128 | 8064 | 0 | 88 |
| PRG 27 | 0 | 8192 | 0 | 0 |
| PRG 28 | 1499 | 6693 | 0 | 1033 |
| PRG 29 | 0 | 8192 | 0 | 0 |
| PRG 30 | 7277 | 915 | 0 | 2297 |
| PRG 31 | 5200 | 2992 | 0 | 1028 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Remaining physical file ranges, inclusive, in hex. None.
