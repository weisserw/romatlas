# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001, incomplete

No incoming leads or prior classified regions. Inspected and verified the [raw baseline](baseline-verification.json) once. Restored the initialized store. Configured release via run.py serve, api.describe and emulator.capabilities. [Scenarios](scenarios.json) and [gameplay](gameplay.md) record normal and artificial progression. The starting disk had 23 GiB available and local evidence occupies under 10 MiB.

ROM classification: 99.99% (131079 / 131088 bytes classified; 9 bytes unknown).
The 497 regions cover 29,020 code bytes, 102,049 data bytes and 10 text bytes. There are 49 labels.
Physical half-open gaps $0E6F8..$0E6FA, $0F963..$0F965, $1B0BD..$1B0C0, $1C5D0..$1C5D1, $1EA10..$1EA11

|8 KiB bank|Code|Data incl text|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 5366 | 2826 | 8192 | 0 | 271 |
| 3 | 1325 | 6867 | 8192 | 0 | 197 |
| 4 | 0 | 8192 | 8192 | 0 | 0 |
| 5 | 2059 | 6133 | 8192 | 0 | 0 |
| 6 | 1969 | 6223 | 8192 | 0 | 799 |
| 7 | 3314 | 4874 | 8188 | 4 | 88 |
| 8 | 0 | 8192 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 1998 | 6194 | 8192 | 0 | 0 |
| 12 | 394 | 7798 | 8192 | 0 | 36 |
| 13 | 901 | 7288 | 8189 | 3 | 128 |
| 14 | 6504 | 1687 | 8191 | 1 | 1699 |
| 15 | 5190 | 3001 | 8191 | 1 | 798 |

Every region carries evidence. Provenance records 4,016 bytes in 1,890 distinct observed instructions (3.06% of file by instruction span). Boot and normal postshot windows contributed 711 starts total. Artificial load18, strike and finish added 406, 720 and 53 starts respectively. [Trace collector](dis1/cov.py) retains contextual roots, slot maps and summaries. Intentional zero-capacity detail drops with zero aggregate loss. No timed-out run was used. Inspection-only scenarios supply no fetch claims. Confidence is the map default, not a probability. Commentary and editorial review pending.

### Structural checks

The [static audit](dis1/scan.py) uses physical file offsets and tag N:AAAA where N is the 16 KiB unit, mapping [2N,2N+1,14,15] for units 0–6. Unit 7 uses fixed $C000..FFFF with low pair unspecified. [Vector probe](dis1/probe.py) validated fixed $C001 reset, $C04A NMI and $C0C0 RTI. Static discover_context budget 20000 returned 20 candidates without exhaustion and stopped at calls. Extended via toolkit opcode lengths [extraction](dis1/decode.py), bounded local CFG, slot checks and manual dispatch review. Reset, NMI and observed roots support the branch graph, including $C268 mode dispatch. Switchable calls preserve the active unit on return or use explicit restore. Only direct mapper write in accepted code is $C195 indexed by Y. $C18D saves $8000 to $3C before using the $FFD0 identity table. $C199 restores it. $C19E/$C1AD use $3D around audio unit 3. The assigned dictionary records cross-window decisions, including $D9A2 via $CF06 in unit 3, $DE21 via $DDBF/$E4E4 in unit 1 and $E564 via $E4D6 in unit 3. Fixed-only code views intentionally omit the switchable pair.

Twenty inline dispatches consume LE targets via $C619 (double A, pop both return bytes, read Y+1 and Y+2, jump through $02). Counts use consecutive coherent bank-local handlers and end at following code, not just maximum selected indices. Audio JMP ($E2) uses scaled directories $9CD2 and $9E66..81 in unit 3. [Annotations](dis1/annot.py) record individual independent routine contracts. Static-only code includes optional entry paths with no asserted caller. Hard stops prevent impossible BEQ fallthrough at $C923 and speculative runs into indexed data at unit 1 $BB44 and unit 2 $A3DB/$A878. The last two are FF-terminated transfers ending before Y wrap. The $BB42 branch assumes nonzero $88 for that return, and the following scaled numeric pairs have independent reads from $BA7E onward. No observed root conflicts.

[Gap inspection](dis1/islands.py) checked indexed operands, surrounding boundaries, repeated records, apparent instruction islands and conflicting control transfers before generic fallback. For example the long apparent instructions at unit 1 $B1EC are aligned little-endian address series, unit 3 $A578 repeats audio commands, and unit 6 $BC52 contains sequential tile IDs. $C710 decodes PPU count/literal transfers, $C8C3 queues list commands. $F65B chooses course unit using $0609 and $F393 selects three parallel LE pointers. Eighteen holes account for the directory through $F6FC including hole 15's unit 3 $BAF6/$BF3C/$BF80 within a mixed numeric/data tail. Raw bit patterns, FF runs and short indexed constants are data without claiming exact internal formats. See [state](state.json) for ranges and individual evidence. The scripts are historical first-pass helpers, not intended to overwrite a resumed store.

### Redirect questions

* Unit 3 $A6E8..E9 is A5 40 between a JMP and $A6EA. LDA hole index would be overwritten by LDX followed by LDA player data. Look for split-address entry or related prologue evidence.
* Unit 3 $B953..54 are two $60 bytes adjoining the selected RTS at $B952 before the step-three sequence $B955. Test a stub family versus a numerical prefix.
* Unit 6 $B0AD..AF is A5 01 60 duplicating $B0B0's result epilogue. The visible BEQ skips the first copy and the other edge loops. Assess the duplicate under the accumulator contract.
* Fixed $C5C0 and $EA00 are single $60 bytes after tail jumps, without identified entry. Distinguish unselected epilogues from data by testing consistent structural conventions or independent selectors. No direct LE reference established. Ambiguity concerns structural role, not just lack of execution.

The deliberate alternative mode, later hole and end transition exposed no new structural path into those gaps. Redirect can investigate the contracts separately without replaying the same scenarios. No lead IDs were supplied. no toolkit issues found. See [report](toolkit-issues.md).

map.validate passed. Saved [state](state.json), exported [map](../maps/current.json) and verified [pass-001](pass-001-verification.json) with [checkpoint map](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). Byte-identical SHA-256 6990bd783ad278b804e469aaef913bd07b90f5037fc9e90cfbea2c101bbf4803. Map SHA-256 7d39677742d8cb5250c1c675d0d28c885e9eb7a8dbfead2e4b420812561fe623.

## Round 2 disassembly, pass-002, incomplete

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

The [internal store](state.json) retains every pass-001 region and adds region 498. All 498 have evidence. Unique physical spans give 29,023 code, 102,049 data and 10 text bytes. Confidence remains at map default. Observed coverage remains 4,016 code bytes across 1,890 instruction starts.

|8 KiB bank|Code|Data incl text|Classified|Unknown|
|---|---:|---:|---:|---:|
|header|0|16|16|0|
|0|0|8192|8192|0|
|1|0|8192|8192|0|
|2|5366|2826|8192|0|
|3|1325|6867|8192|0|
|4|0|8192|8192|0|
|5|2059|6133|8192|0|
|6|1969|6223|8192|0|
|7|3314|4874|8188|4|
|8|0|8192|8192|0|
|9|0|8192|8192|0|
|10|0|8192|8192|0|
|11|1998|6194|8192|0|
|12|394|7798|8192|0|
|13|904|7288|8192|0|
|14|6504|1687|8191|1|
|15|5190|3001|8191|1|

**R1-contact verified.** Resumed pass-001 with api.describe and map.load. Independent analysis.decode with PRG [12,13,14,15] at 110769 shows CPY #$60, BEQ $B0B0 and JMP $AFC1 ending immediately before 110781. At 110781 and 110784 both two-instruction decodes give LDA $01 and RTS. These are the only two copies of this triple. In [pass-001 source](../generated/pass-001/game.asm), the $AFAC scan starts with zero, merges 6, 2 or 1 into $01, and advances Y by three. Its $D5C3 wrapper supplies unit 6 and a JSR frame. Either epilogue would pop that frame and load exactly the contact mask with matching N/Z, unchanged X/Y, carry and RAM. The caller later reloads RAM for contact decisions and does not require A to survive restoration. The specific live operand, stack behavior and exact adjacent observed implementation distinguish the first copy from arbitrary data. Feature triples are in RAM. Annotated only [110781,110784) as Static. Known loop and exit both bypass it. No entry established. The surrounding scan, return and consumers are already covered.

Reused [scenarios](scenarios.json), including Stroke drive, Skins, hole 18 and the improved artificial charts, replay menu and Quit route from [redirect](redirect/r1/review.md). No new execution claim or unchanged replay. No route suggests a new discriminator for the four residual gaps. Retain [blocked leads](leads.json) with prior audit results. Half-open file offsets follow.

* R1-load [59128,59130) unit 3 $A6E8. A and flags overwritten. Need an alternate use or independent constant evidence.
* R1-drift [63843,63845) unit 3 $B953. Selected return and table stop before the pair. Adjacent progression does not extend back through it. Need separate stub or non-code pattern evidence.
* R1-menu [116176,116177) fixed $C5C0 and R1-club [125456,125457) fixed $EA00. Isolated possible returns after tail jumps still compete with padding. Revisit on independent return convention, origin or fill evidence.

map.validate passed. Saved state, exported [current map](../maps/current.json), rebuilt [pass-002 source](../generated/pass-002/game.asm) from [checkpoint map](../maps/pass-002.json) SHA-256 1e3dc37aabe2ad3001e9f315c1423ec9866162e51fc03ee8654fadeebd960482. [Verification](pass-002-verification.json) byte-identical SHA-256 6990bd783ad278b804e469aaef913bd07b90f5037fc9e90cfbea2c101bbf4803. [Toolkit report](toolkit-issues.md), no toolkit issues found. Next refresh commentary for $B0AD and retain the bypass caveat. Redirect can review the six remaining bytes against the prior rejection evidence.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Complete under the user's batch exception. Loaded state matched all 498 [pass-002](../maps/pass-002.json) regions. A physical coverage check including the header found exactly six uncovered bytes, within the ten-byte limit. The user authorized only these gaps as generic Data of unknown meaning without structural proof. Manual IDs 499–502 have confidence 0.0. The prior 131082 bytes retain their evidence unchanged.

Reused the [terminal review](redirect/r2/review.md) and [scenarios](scenarios.json). No new experiment, entry or reachability claim. These [lead](leads.json) hypotheses remain blocked on evidence even though map coverage is complete. Offsets are half-open.

| Lead | File interval | CPU | Effective PRG slots | Remaining ambiguity |
|---|---|---|---|---|
| R1-load | [59128,59130) | $A6E8 | 6/7/14/15 | Possible hole load loses both outputs, constants also possible |
| R1-drift | [63843,63845) | $B953 | 6/7/14/15 | Selector stops earlier, possible return stubs or data prefix |
| R1-menu | [116176,116177) | $C5C0 | ?/?/14/15 | Bank switch jump bypasses possible return or padding |
| R1-club | [125456,125457) | $EA00 | ?/?/14/15 | Queue jump bypasses possible return or padding |

502 regions cover 29023 Code, 102055 Data and 10 Text bytes. Observed instruction coverage remains 4016 bytes including artificial runs. Header is 16 Data bytes. Each physical PRG bank has 8192 classified and zero unknown bytes.

| Bank | Code | Data | Text |
|---|---:|---:|---:|
|0|0|8192|0|
|1|0|8192|0|
|2|5366|2826|0|
|3|1325|6867|0|
|4|0|8192|0|
|5|2059|6133|0|
|6|1969|6223|0|
|7|3314|4878|0|
|8|0|8192|0|
|9|0|8192|0|
|10|0|8192|0|
|11|1998|6194|0|
|12|394|7798|0|
|13|904|7288|0|
|14|6504|1688|0|
|15|5190|2992|10|

map.validate passed. Saved [state](state.json) matches [export](../maps/current.json). [Pass-003](../maps/pass-003.json) passed stock validation and [assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json), ROM SHA-256 6990bd783ad278b804e469aaef913bd07b90f5037fc9e90cfbea2c101bbf4803. [Toolkit report](toolkit-issues.md), no toolkit issues found. Carry the four exceptions into commentary.
