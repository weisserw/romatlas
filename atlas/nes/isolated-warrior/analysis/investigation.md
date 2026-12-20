# Investigation ledger

Final status at pass-003 is incomplete. See the [six-gap decision](redirect/r3a/report.md) and [coordinator review](progress.md).

## Round 1 — initial graph

No incoming leads. The [graph traversal](graph.py) seeds from traced opcode starts, vectors and independently reviewed bank contracts. Vector word hypotheses at file $2000A match reset SEI/CLD/stack setup, interrupt save/RTI and IRQ JMP ($49). Static discover_context budget 200 per vector returned 13/48/1 candidates respectively in reset slots 0,1,14,15. Indirect IRQ unresolved until $F603 and following select paired words. $C041 saves/restores lower slots, selects high nibble and successor, low nibble times three into JMP services. $C075 changes the first slot. Use only local, fixed and explicitly selected contexts. Bank 8 fourth slot is a JMP zero placeholder between identical three-byte services, no actual invocation assumed. $E36C and $E44F load stage and checkpoint resources at $A000, including bank 7 overrides. $E49D, $D615 and $E61D split doubled object IDs at $60, select bank 12/13 and read LE record callbacks +13, +7, +11 via JMP ($47). Regular records link object state, sprite data and same-slot or fixed handlers. Index holes were skipped. High-bit short records do not justify normal callbacks. Corresponding object-field accesses, bounded branches and returns or fixed tail transfers support structure. Additional orphan blocks at file $10F48 (timed wait and scene flag), $1C41C (balanced nibble conversion), $18A92/$1AADD/$1B7BF (object slot state, motion, display and tail calls), $1CF25 (duplicate carry-set return immediately after equivalent terrain handler) have structural contracts only. $E5ED selects command words. $CDD2 and companion paths select four terrain arrays with doubled indices starting at 2. $871B selects item actions. All reviewed paths have disjoint instruction boundaries, official opcodes and no lost traced starts. No natural claim follows from Static entries.

[Initial annotation script](map1.py) uses bounded gap review against adjacent flow, indexed operands, repeated tile layouts and pointer arrays. Bank 0 late FA/EA D0xx, CB and CD patterns resemble foreign handheld residue, generic data in NES context. Bank 11 has separate plausible **6502** residue near $17D40 sandwiched between note streams and the zero tail. Resolve whether its hardware and RAM contract belongs here before claiming code. Inspect its stacked RTS dispatch at $17D50 and $17F2A against $C084/$C0C0 helpers and the existing sound driver. Other residuals are isolated returns or short transfers and one INC. Check adjacent state transitions, shared epilogues and independently supported preconditions. No lead IDs were provided or rejected. Longer routine gameplay has diminishing value because normal scene dispatcher paths already mapped and residuals lack a known scene dependency.

### Round 1 disassembly — incomplete

ROM classification: 99.76% (261538 / 262160 bytes classified; 622 bytes unknown).

35,917 code bytes, 225,621 data bytes including header and graphics. 8,417 code bytes observed across natural and artificial traces. All 574 regions have evidence. Editorial review pending. No incoming leads. [Baseline](baseline-verification.json), [first checkpoint](pass-001-verification.json), [controller provenance update](update.py) and [current verified checkpoint](pass-001b-verification.json). Internal validation passed. ROM hash dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb matched both rebuilds. [Current map](../maps/current.json), [source](../generated/pass-001b), [routes and traces](scenarios.json), [investigation](investigation.md), [gameplay](gameplay.md). No aggregate losses. Initial neutral input runs corrected by buttons array and verified with $5F. No new boundaries in corrected logs. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next inspect bank 11 residual dispatch and isolated snippets after commentary.

Unknown file offsets plus decimal lengths are 140D7+1, 1465B+1, 157A5+3, 17D40+599, 18FC0+1, 18FC6+1, 1947C+1, 1961D+5, 1A793+1, 1AA7F+1, 1B482+3, 1B9A7+1, 1BE09+1, 1D352+3.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4959|3228|5|
|PRG 11|711|6882|599|
|PRG 12|6245|1939|8|
|PRG 13|6772|1413|7|
|PRG 14|7565|624|3|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

Round 1 redirect [findings](redirect/r1a/report.md) and [exact complement](redirect/r1a/ledger). See R1-FRAGMENT and R1-TAIL for independent review. No map edits.

### Round 2 disassembly — incomplete

ROM classification: 99.99% (262146 / 262160 bytes classified; 14 bytes unknown).

36,453 code and 225,693 data including header and graphics. All 598 regions have evidence. All 574 previous annotations retained unchanged. Observed code remains 8,417 bytes including artificial routes. [R1-FRAGMENT](redirect/r1a/report.md) verified 525 code + 72 data. R1-TAIL verified 11 code. All 608 additions Static only. [Checks and annotations](pass2.py), [lead history](leads.json), [investigation](investigation.md). Internal validation passed. [Map](../maps/pass-002.json) and [generated source](../generated/pass-002) validated and [rebuilt byte-identically](pass-002-verification.json) against dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Unknown file offsets plus decimal lengths are 140D7+1, 1465B+1, 157A5+3, 17D40+2, 18FC0+1, 18FC6+1, 1947C+1, 1A793+1, 1AA7F+1, 1B9A7+1, 1BE09+1. Reused [seven scenes, controls, boss introductions, bonus and ending](scenarios.json) without new execution. No gameplay path tied to the gaps. Review new material in commentary, then reconsider isolated returns, HUD increment and prefix only with discriminating evidence.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|0|8192|0|
|PRG 2|0|8192|0|
|PRG 3|0|8192|0|
|PRG 4|0|8192|0|
|PRG 5|0|8192|0|
|PRG 6|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4959|3228|5|
|PRG 11|1236|6954|2|
|PRG 12|6250|1939|3|
|PRG 13|6775|1413|4|
|PRG 14|7568|624|0|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

**R1-FRAGMENT verified.** [Decoded again](redirect/r1a/fragment) from bank 11 in slots [11,?,14,15]. At file $17D42..17F96 inclusive the four 16-byte setups push high then low, RTS adds one, and every interior result aligns at a handler in $8000 space. [Checks](pass2.py) validate all branch alignments, table bases and endpoints. The two masked direction arrays cycle with a two-place shift. The phase arrays have independent eight-byte base spacing, paired sums 5 then seven 6s, bounded by dispatch. $9D32 gains support beyond legal decoding because $C0A2 falls exactly on the same three-byte grid as every other fixed call and jump ($C084 + 3n), then indexed state decrement and phase reset mirror the later increment and reset. $9F72 retests and clears the same timer using the same call as $9EBF. Structure survives mismatches to present services. Correction to [r1a](redirect/r1a/report.md) — $C087 starts ADC $44 inside the bank dispatcher. $C08A is its neighboring STA operand. $81F9 is the high operand of JSR at $81F7. $809D, $C0A2 and $C0C0 also remain operands. No valid external service or reachability inferred.

**R1-TAIL verified.** Slots [b,?,14,15], first slot unknown for fixed. Bank 12 $960D..11 after contact and RTS duplicates the threshold transfer of $873A/$8F24/$9A8B with changed immediate. $DBBC stores threshold for unsigned comparison, $DC3E drops only the allocation subcall return. Bank 13 $9472..74 matches $855B and $94D8 after contact and firing in differing orders. $DD32 uses the same X slot and origin with descriptor +17/+18 and returns carry indicating retirement. Fixed $D342..44 duplicates $D373 exactly. $D319 and $D390 both save Y then read two page bytes through $73, differing later in cell width. Require prepared delta and no saved temporary on stack. None requires fallthrough from the bypassing JMP or RTS. No retry needed for either accepted lead without a conflict.

**Unresolved.** [Gap surroundings](redirect/r1a/ledger) and [earlier audit](redirect/r1a/report.md) remain applicable. The $9D30..31 prefix 00 A8 after FA could include a partial operand and TAY or data. No repeated argument setup establishes Y usage at $C0A2. The three branches at $977B, $9780 and $9784 select $9798 beyond the possible INC. Fixed HUD writes at $FB8F and $FBB8 use offsets $39 or $25 onward on the reviewed paths, beyond $21. No corroborating counter behavior. The nine lone $60 bytes lack the context-specific arguments and destinations that distinguish the accepted detached transfers from padding. A distinct return contract or independent record boundary would change this. No evidence justifies forcing gameplay or entering the incompatible fragment. [Boss and ending limits](scenarios.json) unchanged.

### Round 3 disassembly — incomplete

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Rounding masks six gaps. File offsets plus lengths are 140D7+1, 157A5+3, 17D40+2, 1A793+1, 1AA7F+1, 1BE09+1. 36,458 code and 225,693 data including graphics and header. 603/603 regions have evidence, all 598 prior regions preserved. [R2-EXITS](leads.json) verified five Static RTS bytes across three groups. [Checks](pass3.py), [comparisons](redirect/r2a/verify.py), [rationale](investigation.md). Reused [scenarios](scenarios.json), 8,417 observed code bytes including artificial routes. No new execution. Internal and exported map validation passed. [Map](../maps/pass-003.json), [source](../generated/pass-003), [byte-identical verification](pass-003-verification.json) against dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next review current source and reassess remaining gaps in redirect.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–6 each|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4960|3228|4|
|PRG 11|1236|6954|2|
|PRG 12|6253|1939|0|
|PRG 13|6776|1413|3|
|PRG 14|7568|624|0|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

[Round 2 redirect](redirect/r2a/report.md) reopened the earlier collective rejection using distinct stack, sequence and arithmetic constraints. Rechecked ROM bytes with verify.py, reviewed [source](../commentary/reading-after.asm) and decoded each JMP and following RTS separately in slots [b,?,14,15]. Each single byte ends against a known boundary. These are inferred detached instructions requiring an exposed caller return. No fallthrough, historical edit or execution claimed.

* Bank 12 file $18FC0, $18FC6 and $1947C. Y restoration on both split paths feeds the pass-one shot accesses at the two destinations. Matching PLA TAY and same relative RTS position even inside the split handler, odd following starts and independent HitKind91 score call with explicit return outweigh separator alignment. X restoration at the third repeats the complete $8904 save, FinishEncounter and restore sequence with the cue exit inserted at the original return position. Some comparable exits omit RTS, so this is local evidence only.
* Bank 13 $1B9A7. Five matching draw/contact call pairs with an explicit RTS at precisely +6 and TestActorContact returning either directly or after balanced index restoration favor the same seven-byte structure here over a spacer before HitKind91. The only changed byte in those sequences is the transfer opcode.
* Bank 10 $1465B. ORA combines exactly the two just-updated modular position bytes, detecting wrap after 1024 steps from zero. Its result dies on the current back edge. This independent exit test with no stack change, the live queue-full RTS and the following complete 32-value permutation favor a detached loop exit over alignment. The current implementation continues on wrap.

Residual correction to r2a for bank 13 $9DF9. Bank 10 $80E6 has identical player coordinate subtractions and cleared high bytes in a different order before JSR DrawElevated RTS, but sets height from $E1 and uses a different sprite directory and frame. Stronger same-bank comparison at $9C33 matches all 35 initial bytes from $9DD1 including helper call and sprite selection. After extra Y adjustment its frame 8 JMP $C600 is identical, immediately followed by BNE at $9C6F. [Checks](pass3.py). This supports the drawing routine while leaving the isolated byte compatible with a spacer before even $9DFA. No matching JSR RTS with the same setup found. The other [residual reviews](redirect/r2a/report.md) stand. Neither shot processing nor the bank-changing dispatch has an independent alternate exit test or matched call sequence. The duplicate return before coordinate data has no separate contract. HUD cell usage and the fragment prefix still lack corroborating operations. Stage 6 encounter, stage 7 wait, credits and passwords have no demonstrated connection to these bytes. Another forced entry would merely execute a chosen decode. Revisit if a distinct contract, alternate reader or evidence distinguishing alignment emerges.

## Round 4 disassembly — pass-004, complete under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [saved state](round-3/state.json) and current export both matched [pass-003](../maps/pass-003.json). Independent physical counts confirmed exactly six gaps totaling nine bytes. The user explicitly waived structural proof for those nine bytes alone. Applied map.annotate with generic Data, Manual provenance, confidence 0.5, no labels or CPU views. Meaning remains unknown. The [earlier review](redirect/r3a/report.md) still applies.

|PRG bank|Physical file range including header|Offset + length|Prior ambiguity|
|---|---|---|---|
|10|$140D7|82135 + 1|Return or separator before shot offsets|
|10|$157A5–$157A7|87973 + 3|Possible detached HUD increment or data|
|11|$17D40–$17D41|97600 + 2|Audio boundary or instruction fragment|
|13|$1A793|108435 + 1|Second return or separator before coordinate pairs|
|13|$1AA7F|109183 + 1|Return or separator after bank-changing transfer|
|13|$1BE09|114185 + 1|Return or separator after drawing jump|

All 603 prior regions preserved. The 609 regions now cover 36,458 code and 225,702 noncode bytes. Observed code remains 8,417 bytes including artificial routes. No new reachability claims, [scenario](scenarios.json) runs or [lead](leads.json) changes. All three prior leads remain verified.

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–6 each|0|8192|0|
|PRG 7|159|8033|0|
|PRG 8|4123|4069|0|
|PRG 9|0|8192|0|
|PRG 10|4960|3232|0|
|PRG 11|1236|6956|0|
|PRG 12|6253|1939|0|
|PRG 13|6776|1416|0|
|PRG 14|7568|624|0|
|PRG 15|5383|2809|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

Internal validation passed before and after edits. [State](state.json), [export](../maps/current.json) and [pass-004](../maps/pass-004.json) match byte for byte. [Checkpoint verification](pass-004-verification.json) passed with a byte-identical rebuild and unchanged ROM SHA-256 dc8a593ede8cba3bda0b25be3087a7acefca1aa1c6104032bbdc0ea927149bfb. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Hand off [pass-004 source](../generated/pass-004) for commentary review of the six Manual regions.

### Round 4 redirect closure

The [pass-004 map](../maps/pass-004.json) covers file offsets $00000–$4000F continuously in 609 regions. The user authorized generic Manual Data of unknown meaning only for the nine bytes below. The [r3a review](redirect/r3a/report.md) remains applicable. Its candidate CPU aliases use PRG slots [b, ?, 14, 15], where b is the physical bank indicated here. File offsets include the header.

* Bank 10 $140D7 and bank 13 $1A793, $1AA7F and $1BE09 remain ambiguous between detached returns and separators. Existing exits account for the paths and the bank change at the third site defeats the proposed same-bank return analogy.
* Bank 10 $157A5–$157A7 could encode a detached increment of $0159. The branches skip it and the HUD writes establish no raw counter operation there.
* Bank 11 $17D40–$17D41 could be independent data or an instruction fragment. The audio command restores the pointer and the following actor code needs neither byte.

Authorization settles the map disposition alone. No new structural proof, execution or natural reachability claim follows. The requested scope ends here with zero unclassified bytes and no further investigation.
