# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly

No supplied leads. Verified reset $E141 [0,1,14,15] and $E000 NMI in bank 15, IRQ $8000 bank 14 after $E15F selects inverted PRG. Startup-only analysis.discover_context from physical $1E151, max_instructions 3000 use_observed false stopped after six candidates at JSR, no diagnostics. pass1/flow.py extends direct paths using actual accepted instruction contexts (pass1/*.json), matching bank contracts and bounded indirect handler families. pass1/dis.py reads configured toolkit opcode definitions. $43 initialized $40 and $FC80 uses R7 for $A000. $E000 and $8000 slots invariant during ordinary play, $C000 variable. Static caller continuation assumes normal subroutine register/bank restoration where needed. Only selected slots in map, full per-fetch tuple evidence in local aggregates. pass1/dual.txt lists alternate opcode offsets inside BIT operands. pass1/annotate.py and refine.py document accepted edits, historical scripts only, do not rerun over current state.

$A026 (12) script JMP uses $A036 and indexed lengths at $A106. Excluded two $B4A6 targets as code, since that is independently selected by stage setup $8469 / $8826 and has the same five shared $9Axx vectors as five sibling directories. Other handlers consume script bytes via ($FD),Y or implement matched carry exits. $E995/$E986 paired object dispatch uses split arrays with 48 entries whose handlers update indexed object fields and rejoin common tails. Also checked $B7D5 (10), $8FA8, $94C4 and $F058. Standalone structural entries at end of flow.py match adjacent script predicates, PPU helpers, IRQ sequencing via $11/12 and $8013, paired coordinate copies, timed waits, APU register bursts and local flag setters. No caller or natural reachability claimed for orphan bodies. FF tails and repeated non-code ranges checked for competing execution paths and instruction clusters (pass1/screen.py). Identical clipped reset-like sequences recur between packed tile runs, incompatible $FFFA/B/D writes, variable trailing operand and no matching control flow. Generic data includes these packets, exact encoder unresolved. CHR classification by physical layout only. Code/data evidence for all 619 entries, semantics subject to commentary.

No aggregate drops. Zero detail capacity intentionally dropped all detailed events. Replay routes and captures in scenarios.json. pass1/count.py union by physical opcode, in comparison order reset 733, normal +1948, loading +1025, password +387, submission +25, advance +32, final stage +465, ending +5/+0/+20, stages 2/4/1/3 +37/+27/+8/+108. Input progression sampled all stages, distinct opponents and terminal state. No ordinary victory claim. More play unlikely to discriminate bank 10 tail. Startup timeout preserved only as diagnostic, replay via reset. Counters and verification below.

Intermediate pass-001 had 23 unknown. Reviewed final three contracts in refine.py. $19561..1956F is a native fragment (five exact ordered noncontiguous stores matching $F768 sequence, cut by independent directory, no complete routine). $1F0C4 SEC/RTS pairs with CLC/RTS, caller $EE85 tests carry. $1F16A restores Y like three structurally identical paths, actual $F14E bypasses this copy. Final residual [0x15EB8,0x15EBC) bank 10 $BEA8 [14,10,*,15]. A2 8B A0 01 after RTS before FF resembles LDX/LDY loading $018B password buffer just written by $BE9D. $BC60 uses $018A (length-prefixed) and $91B4 consumes length. No matching call after this pair. Redirect should compare X/Y setup patterns, distinguish payload from length and test code-fragment versus table/tail interpretation using adjacent password roles. Four bytes alone not enough on decoding. No terminal rejection. Review partial-code consistency with $19561.

### Round 1 disassembly handoff — incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Verified baseline then pass-001 and refined [pass-001-reviewed](pass-001-reviewed-verification.json), map SHA256 db95991a2a1042ae341acff96dad0724a1e47672ed1aacccd945ee8c628f2713. Internal validation and export succeeded, generated/pass-001-reviewed byte-identical. 25,275 code and 236,881 noncode bytes. 619/619 evidence entries, 58 labels. Commentary pending. 4,820 unique observed instruction starts cover 10,194 bytes including artificial samples and alternate entries (10,178 in primary Observed regions). No leads consumed. See investigation.md, scenarios.json and pass1 scripts. One open question, bank 10 $BEA8 password setup fragment vs tail data [15EB8,15EBC). No terminal decision. [Toolkit report](toolkit-issues.md), no toolkit issues found.

|Physical bank|Code|Noncode|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–9 each|0|8192|0|
|10|1611|6577|4|
|11|938|7254|0|
|12|5570|2622|0|
|13|3377|4815|0|
|14|6903|1289|0|
|15|6876|1316|0|
|CHR 0–15 each (8 KiB)|0|8192|0|

### Redirect 1 — pass-001-reviewed

[Review and evidence](redirect/r1-tail/handoff.md). Derived downstream raw X/Y contract and confirmed during Continue. Lead password-payload-xy ready for independent review. Four Static code bytes proposed, zero accepted this phase, [89784,89788) still unknown. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 disassembly — structural classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Review](pass2/handoff.md) verified password-payload-xy. Region 620 [89784,89788) Static X/Y setup matches adjacent writer and actual transfer source after header increment. No entry established. All 619 previous regions unchanged, 620/620 with evidence. [Pass-002](pass-002-verification.json) validated and byte-identical, internal and exported map SHA256 c9c3b19b858f8eb99f0d28b93c56a9cc40068065a0f3caccb49c6b2409eb6b6f. [Routes reused](scenarios.json), unchanged 4,820 observed instruction starts covering 10,194 bytes including artificial runs. Commentary refresh and editorial review pending. [Toolkit report](toolkit-issues.md), no toolkit issues found.

|Physical bank|Code|Noncode|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0–9 each|0|8192|0|
|10|1615|6577|0|
|11|938|7254|0|
|12|5570|2622|0|
|13|3377|4815|0|
|14|6903|1289|0|
|15|6876|1316|0|
|CHR 0–15 each (8 KiB)|0|8192|0|
|Total|25279|236881|0|
