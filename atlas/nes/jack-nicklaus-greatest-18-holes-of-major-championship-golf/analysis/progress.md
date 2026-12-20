# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly in progress

Initialized workspace, no input checkpoint or incoming leads. Baseline pending.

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

## Round 1 · Commentary in progress

Input pass-001 verified. No leads consumed or produced in disassembly. Five open fragments above. Coordinator independently counted 131079 classified physical bytes.

## Round 1 commentary, pass-001

[Commentary progress](../commentary/progress.md) records full current-source readability. [Reading copy](../commentary/reading-after.asm) refreshed after fresh [verification](../commentary/verification.json), byte-identical SHA-256 6990bd783ad278b804e469aaef913bd07b90f5037fc9e90cfbea2c101bbf4803. All 502 scaffold entries reviewed, 786 unit records. [Limitations](../commentary/uncertainties.md) include partial feature, statistics and audio semantics. No changes to classification, input, observed evidence, confidence, scenarios or map. Nine bytes remain unknown across the five physical fragments above. Investigate the previously listed redirect questions using the new names SkipDrift and ReturnContactFlags for comparison. No additional structural issues identified. Final editorial acceptance remains pending. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 1 · Redirect in progress

Input pass-001 and round 1 commentary, no existing lead IDs. Review five physical fragments and remaining actionable questions.

## Round 1 redirect, pass-001

[Ledger, rejection review and handoff](redirect/r1/review.md) · [leads](leads.json) · [scenarios](scenarios.json). Input unchanged, 29,020 code, 102,049 data, 10 text, nine unknown. No annotations. Replaced pointer-only tests with contract, exit-pattern and indexed-extent comparisons. **R1-contact ready** for independent review of 110781..110784 end excluded ($B0AD unit 6, three proposed Static bytes). R1-load, R1-drift, R1-menu and R1-club blocked, six bytes with competing roles. New artificial registration and play phase edits produced working hole select, final charts, clean replay screen and Quit. No toolkit issues found in the [report](toolkit-issues.md). Next review contact before current-source commentary and redirect.

## Round 2 · Disassembly in progress

Input pass-001, R1-contact ready. Reuse round 1 gameplay, including the improved final transition, and review contact independently.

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

## Round 2 · Commentary in progress

Input pass-002 after accepting R1-contact. Preserve pass-001 commentary, carry forward review and update the changed range and uncertainties.

### Round 2 commentary handoff

[Readability complete](../commentary/progress.md) across pass-002, 502 entries and 787 unit records. Preserved [round 1](round-1/commentary/progress.md). Updated duplicate return, terrain row edge, replay and statistics fields. [Fresh verification](../commentary/verification.json) byte-identical, reading copy refreshed. No classified backlog. [Four unresolved ranges](../commentary/uncertainties.md) remain for redirect, six bytes. Editorial audit pending.

## Round 2 · Redirect in progress

Input pass-002 with current commentary. Compare accepted R1-contact against R1-load, R1-drift, R1-menu and R1-club under the rejection policy.

### Round 2 redirect handoff

[Review and ledger](redirect/r2/review.md) from pass-002. Compared same-target transfers, short data islands and hole operand use against accepted static routines. [Leads](leads.json) updated, none ready. Zero proposed or accepted this phase. Six unknown bytes at [59128,59130), [63843,63845), [116176,116177), [125456,125457). Stop incomplete pending coordinator review. No changed map or execution coverage. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 2 · Coordinator rejection decision and final editorial acceptance in progress

Pass-002 unchanged. Reviewed [round 1 primary screens](redirect/r1/audit.log), [scope](redirect/r1/audit.py), [round 2 comparisons](redirect/r2/check.log), [review](redirect/r2/review.md) and corresponding source. The origins screen misses arbitrary computed targets, so absence alone decides none of these. PositionPlayers jumps away, and the player/stroke loads supersede both possible hole-load outputs. The drift selector offsets 0, 2 and 4 stop before the called return. The pair beyond it has no independent progression or split into stubs. The two fixed jumps really transfer the caller's return frame, and other QueueBlock tails lack the suffix. Occasional spare returns remain possible. Even together the isolated bytes lack a specific observable contract or a distinguishing non-code pattern. The adjacent accepted contact copy instead reproduces the independently constrained scan mask and return boundary. No different acceptance standard, narrower supported claim or promising test emerged. The improved artificial route covers final charts and Quit. Accept structural exhaustion as incomplete. R1-contact accepted, four residual hypotheses blocked, no pending phase lead. Final commentary checks next.

## Round 2 · Terminal handoff, incomplete classification

[Final summary](handoff.md) at [pass-002](pass-002-verification.json), [current map](../maps/current.json), [leads](leads.json), [assembly](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [editorial audit](../commentary/audit.json) and [verification](../commentary/verification.json). Final naming and contact mask edits passed fresh verification and audit, 502 regions and 787 units reviewed. Updated R1-contact, R1-menu and R1-club source pointers after editorial shifts. No classification change. Configured store and map validators both returned ok. No actionable investigation remaining after rejection review. [Toolkit report](toolkit-issues.md), no toolkit issues found.

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

[Document selection](../archive-options.json) keeps both redirect plans and decisions, prior commentary handoffs and the summary. Omitted items are copied phase instructions and a draft reproduced in full in progress and investigation. No archive or publication performed.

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

## Round 3 commentary · pass-003

[Full source handoff](../commentary/progress.md) after preserving [round 2](round-2/commentary/progress.md). Checked all 502 regions and 787 unit records. Revised the four manual Data notes, including why SkipDrift bounds the selector. The [six bytes](../commentary/uncertainties.md) remain ambiguous. No deferred readability work or new structural leads. [Fresh rebuild](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Final editorial audit pending.

## Round 3 redirect

Checked all five [ledger](leads.json) source locations against [pass-003 commentary](../commentary/progress.md). R1-contact remains verified Static with no known entry. The [four exceptions](../commentary/uncertainties.md) leave zero unmapped bytes but supply no structural or reachability evidence. The [round 2 review](redirect/r2/review.md) still applies. R1-load loses its result, the selector excludes R1-drift, and neither R1-menu nor R1-club distinguishes a spare return from padding. These hypotheses remain blocked pending a discriminating entry, use or layout.

No new tests or proposals. No ready leads for another disassembly pass. Final editorial audit pending.

## Round 3 coordinator · terminal handoff at pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Final conclusions and authorization](handoff.md) separate 131082 evidence-backed bytes from six Manual Data bytes. Compared all pass-002 region records against pass-003. Only the four authorized additions changed coverage. Rechecked the hole lookup, drift offsets and direct call, tail transfers and round 2 comparisons. No changed structural evidence or new leads. R1-contact remains accepted, R1-load, R1-drift, R1-menu and R1-club remain unresolved hypotheses. [Lead ledger](leads.json) updated without a new experiment.

[Final editorial review](../commentary/progress.md) clarified that the pointer table ends before the directly called SkipDrift. [Strict audit](../commentary/audit.json) and [fresh verification](../commentary/verification.json) passed across 502 regions and 787 units. [Reading copy](../commentary/reading-after.asm) refreshed. [Checkpoint](pass-003-verification.json) remains byte-identical. Store and map validation passed. [Toolkit report](toolkit-issues.md), no toolkit issues found.

[Document selection](../archive-options.json) retains the exception, final conclusions, redirect plans and reviews and both previous commentary handoffs. Only duplicated instructions and the incorporated first-pass draft are omitted. No archive, cleanup or publication performed.
