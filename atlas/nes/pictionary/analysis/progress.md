# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Initialized state, no baseline or inbound leads. Worker to inspect and establish baseline.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 99.93% (261982 / 262160 bytes classified; 178 bytes unknown).

Internal map 848 regions, all with evidence. Code 19597 (11027 Static and 8570 Observed), non-code 242385 (209561 Data and 32824 Text). Only initial structural labels so far, editorial review pending. Observed sites are 3246 natural opcodes covering 6810 bytes plus 849 additional artificial-only sites covering 1760 bytes. Per-bank counts include the iNES header separately and count physical intervals once regardless of CPU aliases.

| Storage | Code | Data incl. text | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5691 | 2500 | 8191 | 1 |
| PRG 1 | 2220 | 5936 | 8156 | 36 |
| PRG 2 | 0 | 8192 | 8192 | 0 |
| PRG 3 | 43 | 8113 | 8156 | 36 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 43 | 8149 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 8192 | 0 |
| PRG 7 | 43 | 8149 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 43 | 8149 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 43 | 8149 | 8192 | 0 |
| PRG 12 | 5101 | 3087 | 8188 | 4 |
| PRG 13 | 43 | 8149 | 8192 | 0 |
| PRG 14 | 5994 | 2198 | 8192 | 0 |
| PRG 15 | 333 | 7758 | 8091 | 101 |
| CHR 0–31 each (4 KiB) | 0 | 4096 | 4096 | 0 |

96 labels. No inbound leads. [Scenarios](scenarios.json) records all branches, buttons, budget, additional fetch sites, frames, RAM edits, results and links. [Gameplay](gameplay.md) covers mode selection, minigames and victory. Normal regular, practice and alternative branches were followed by shorter artificial challenge and final-square tests. More board repetition has little prospect for the remaining sites. No claim of natural victory or full compatibility.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically, map SHA-256 7ace96de60d7b972ffb1de2731d035d6f6c851c54a85ee8f42761e958f13bdd6 for [saved map](../maps/pass-001.json). Internal map.validate succeeded before save/export. Source [game.asm](../generated/pass-001/game.asm). No blocker, [no toolkit issues found](toolkit-issues.md). No separate scratch worktree, cited local captures 174 MiB, free 21 GiB.

Unknown physical inclusive hex intervals and redirect questions:

- 01286 lone RTS after unconditional sprite jump. Check alternate exits or cloned routine.
- 03F3B–03F5E and 07F3B–07F5E repeat partial earlier reset, RAM copy and serial writes. Determine defensible high-window and ROM-vs-upload boundaries independently from overwritten prefix.
- 18A81, 18C15, 1912D, 19260 are BIT abs skip prefixes overlapping independently entered LDA instructions. Classification of the complete alternative instructions may need a representable overlapping view or bounded workaround. Retained the LDA paths and left the prefixes open.
- 1FC02–1FC0F interrupts low-valued credits. Check other copies for numeric or overwritten record evidence. 1FE90–1FEBD has JMP stubs whose targets now conflict with current tables and mixed bytes, so check surviving opcode islands against the following OAM/PPU helpers.
- 1FF3B–1FF43, 1FFAE, 1FFEB–20009 are interrupted reset residue, isolated RTI and damaged serial writer/trailer. Test relative branches, vector substitutes and matching surviving writes. Distinguish fragments from current execution.

### Round 1 — commentary active
Input pass-001, verified, 178 unknown. [Disassembly handoff](handoff-disassembly-001.md). No lead IDs consumed or produced. Percentage reported.

### Round 1 — commentary complete

Input and output structural checkpoint pass-001, unchanged. ROM classification: 99.93% (261982 / 262160 bytes classified; 178 bytes unknown). All 860 scaffold records reviewed for current-source readability including uncertainty notes. No deferred classified ranges. [Handoff](handoff-commentary-001.md), [byte-identical verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). No lead IDs consumed or produced. [Questions for redirect](../commentary/uncertainties.md). Final editorial audit pending. [No toolkit issues found](toolkit-issues.md).

### Round 1 — redirect active
Input pass-001 and [commentary handoff](handoff-commentary-001.md). Source hash verified, no incoming lead IDs.

### Round 1 redirect research • r1-a
[Handoff](handoff-redirect-001.md) for pass-001. Added R1-mode, die, copy, interrupt, check, serial, tag, stubs and field (all prefixed R1-). 155 proposed bytes via template, branch, split vector and cyclic field comparisons. No accepted changes. ROM classification: 99.93% (261982 / 262160 bytes classified; 178 bytes unknown). See [NES-001](toolkit-issues.md).

## Round 2 — disassembly active
Input pass-001, nine R1 leads in [handoff](handoff-redirect-001.md). Independent review required.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 99.99% (262137 / 262160 bytes classified; 23 bytes unknown).

[Map](../maps/pass-002.json) validated, saved and exported. [Checkpoint](pass-002-verification.json) rebuilt [source](../generated/pass-002/game.asm) byte-identically. 865 regions, +140 Code and +15 Data. No old byte changed structural kind. Static additions only. Prior observed coverage unchanged, 8570 bytes including two alternate operand bytes now in the Static BIT view. [Scenarios](scenarios.json) and [gameplay](gameplay.md) reused through victory. No new input or state patch could establish displaced opcodes, repair a stream or resolve overlapping representation. [NES-001](toolkit-issues.md) missing alternate starts, no new issues. Free 21 GiB, no scratch.

|Storage|Code|Data incl. text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5692|2500|8192|0|
|PRG 1|2254|5936|8190|2|
|PRG 2|0|8192|8192|0|
|PRG 3|77|8113|8190|2|
|PRG 4|0|8192|8192|0|
|PRG 5|43|8149|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|43|8149|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|43|8149|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|43|8149|8192|0|
|PRG 12|5103|3087|8190|2|
|PRG 13|43|8149|8192|0|
|PRG 14|5994|2198|8192|0|
|PRG 15|402|7773|8175|17|
|CHR 0–31 each|0|4096|4096|0|

[Independent pass](pass2.py) from pass-001, [redirect evidence](redirect/r1-a/review.md), [lead ledger](leads.json). All verified structurally without new reachability claims. Revisit only with contradictory evidence.

- R1-mode pass-002 +2 Static. RTS low/high halves independently resolve to starts three bytes apart. $2C consumes exactly A9 00 before both mode stores. Preserve $911E artificial fetch twice in finale.json via evidence and pass-001 ID 433, alternate $9251 Static. No retry absent conflicting evidence.
- R1-die pass-002 +1 Static. Each of three draw tails has A9 index, 85 3F, JMP $DC84, RTS. Distinct next operation and exact post-index template favor redundant return over stray data despite no direct edge. No retry absent conflicting evidence.
- R1-copy pass-002 +66 Static. BPL returns to indexed load, copy source starts directly after RAM jump and matches the independent control sequence for 16 bytes. Both conditional high views supported. No RAM execution inferred. No retry absent conflicting evidence.
- R1-interrupt pass-002 +3 Static. Two distinct terminal boot jumps followed by $40 at a boundary before padding or the control routine plus the separate vectored single RTI favor short interrupt returns over isolated data. No retry absent conflicting evidence.
- R1-check pass-002 +7 Static. BNE and BMI land precisely at initialization and post-fold setup respectively. DEY underflow explains BMI, loop top disrupted. No retry absent conflicting evidence.
- R1-serial pass-002 +21 Static. JSR targets shadow store, four PRG writes retain serial spacing. Preserve abnormal ASL and $7A rather than assume a working routine. No retry absent conflicting evidence.
- R1-tag pass-002 +1 Static. All eight tag positions and vector suffixes match wrapper convention, no selection asserted. No retry absent conflicting evidence.
- R1-stubs pass-002 +40 Static. 4 and 8 aligned jumps include three exact helper starts. Delay counter matches $16CC, bounded by RTS and OAM routine. No follow-through into sprite data. No retry absent conflicting evidence.
- R1-field pass-002 +14 Static. Compared both ±319 copies. In-phase surrounding credits and page boundary, no consistent instruction sequence, consumer or specific format support generic data. No retry absent conflicting evidence.

Residual inclusive physical hex 03F3B–03F3C, 07F3B–07F3C, 18A81–18A81, 18C15–18C15, 1FE9C–1FE9F, 1FEB8–1FEB9, 1FF3B–1FF3C, 20000–20008. $4010 matches BootGame DMC operand but no opcode survives in either copy. $E0EB likewise lacks its comparison opcode. $18A81 and $18C15 would strand 07 after consuming AD B1/B2, leading to SLO and altered register traffic. Retain intact branch-entered loads. Neither disrupted JMP-array gap has a supported instruction boundary or clear data pattern. Trailer starts KIL and mixes possible instruction remnants with isolated zeros before tag. No stronger continuation identified. See [handoff](handoff-disassembly-002.md).

### Round 2 — commentary active
Input pass-002 and [handoff](handoff-disassembly-002.md). Percentage reported. All R1 leads accepted.

### Round 2 — commentary complete

Input and output pass-002 unchanged. ROM classification: 99.99% (262137 / 262160 bytes classified; 23 bytes unknown). All 873 scaffold records reviewed including eight explained unknowns. No lead IDs consumed or produced, no new gameplay. [Handoff](handoff-commentary-002.md), [verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). Final editorial audit pending. [NES-001](toolkit-issues.md) missing alternate starts remains open.

### Round 2 — redirect active
Input pass-002 and [commentary handoff](handoff-commentary-002.md). No incoming ready leads.

### Round 2 redirect r2-a complete
pass-002 unchanged. ROM classification: 99.99% (262137 / 262160 bytes classified; 23 bytes unknown). [Plan](redirect/r2-a/plan.md), [review](redirect/r2-a/review.md), [handoff](handoff-redirect-002.md). Added R2-noise and R2-halt for independent review. Later shared boundary verified with a single duration edit. Terminal serial slot tested separately. No accepted changes. NES-001 still open.

## Round 3 — disassembly active
Input pass-002, R2-noise and R2-halt from [handoff](handoff-redirect-002.md).

## Round 3 disassembly • pass-003 • incomplete

ROM classification: 99.99% (262139 / 262160 bytes classified; 21 bytes unknown).


|Storage|Code|Data incl. text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5692|2500|8192|0|
|PRG 1|2254|5936|8190|2|
|PRG 2|0|8192|8192|0|
|PRG 3|77|8113|8190|2|
|PRG 4|0|8192|8192|0|
|PRG 5|43|8149|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|43|8149|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|43|8149|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|43|8149|8192|0|
|PRG 12|5104|3087|8191|1|
|PRG 13|43|8149|8192|0|
|PRG 14|5994|2198|8192|0|
|PRG 15|403|7773|8176|16|
|CHR 0–31 each|0|4096|4096|0|

[Independent checks](pass3.py) of the [redirect review](redirect/r2-a/review.md) and [saved comparison](redirect/r2-a/observations). [Internal and exported map](../maps/pass-003.json) validated and identical. [Source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json). All 866 regions have evidence. Code 19739 including 8575 Observed and 11164 Static. Data 209576 plus 32824 Text. No prior byte changed structural kind. Known fetch spans cover at least 8577 bytes including two alternate mode bytes. Prior 6810 natural and 1760 additional artificial bytes retained, plus seven newly documented artificial bytes at 18A7B–81. [Scenarios](scenarios.json) and [gameplay](gameplay.md) reused through board victory, distinct challenges and alternate modes. No new play, no boss identified, repeated squares deferred because the same loop offers no new mechanism for damaged code. [NES-001](toolkit-issues.md) missing alternate starts still blocks FX. No new issues. Free 21 GiB, scratch absent.

- R2-noise pass-003 +1 Observed. Command parameters, branch displacements and countdown support the attack path. From play frame 557 neutral four frames with and without RAM $0785=1, [12,13,14,15] each event twice. Edit gives STA/LDA $8A6B/6E then BIT/SLO/DEC. Natural alternate starts NoiseSelectPeriod $8A72 and NoiseWriteTimer $8A75 (pass-002 ID 591) remain in evidence. Common BMI $8A78 tests decrement sign under edit instead of gate. Artificial path only, no correct skip inferred. No retry absent contrary evidence.
- R2-halt pass-003 +1 Static. Fixed [?,?,14,15] after aligned $1F control. JSR $FFDB with A=0 writes 00 00 5F 2F without reset or fifth PRG store. Linear flow persists to $FFF0 exactly 19 bytes after first PRG write as for three adjacent STA sequences ending RTS. First-data alternative entails truncation precisely there and still leaves a terminal KIL under this contract. Accept damaged code for this byte only. No invocation or return inferred. No retry absent contrary evidence.

Inclusive physical residuals 03F3B–03F3C, 07F3B–07F3C, 18C15–18C15, 1FE9C–1FE9F, 1FEB8–1FEB9, 1FF3B–1FF3C, 20001–20008. Displaced operands lack starts, FX would RTI inside the normal load, jump gaps lack clear data patterns or coherent flow and isolated zeros after halt lack an independent boundary. No supported continuation. See [handoff](handoff-disassembly-003.md).

### Round 3 — commentary active
Input pass-003 and [handoff](handoff-disassembly-003.md). Percentage reported. Both R2 leads accepted.

### Round 3 — commentary complete

[Handoff](handoff-commentary-003.md). Pass-003 unchanged, [round two](round-2/commentary/) preserved. All 873 regions reviewed including seven explained gaps. Updated attack overlap, FX and damaged PRG writer. Fresh byte-identical verification and reading copy complete. No new experiments or issues. NES-001 persists. Editorial audit pending.

### Round 3 — redirect active
Input pass-003 and [commentary handoff](handoff-commentary-003.md). No incoming ready leads.

### Round 3 redirect r3-a complete, incomplete classification

Input and output pass-003. ROM classification: 99.99% (262139 / 262160 bytes classified; 21 bytes unknown). No proposed or accepted bytes. [Review](redirect/r3-a/review.md), [complement and direct targets](redirect/r3-a/results), [handoff](handoff-redirect-003.md). Faulty FX BIT supported statically but alternate view would strand an envelope operand under NES-001. Other gaps retain competing code and data interpretations. No actionable continuation found.

### Round 3 — coordinator rejection review and final acceptance

Inspected [R3 decodes and targets](redirect/r3-a/results), [reasoning](redirect/r3-a/review.md), [R2 word, alignment and suffix comparisons](redirect/r2-a/results), [paired experiment](redirect/r2-a/observations), [boot templates](redirect/r1-a/results), the corresponding assembly and NES mapping.rs validation and decode_region. Accept the incomplete stop. At $18C15 the independently targeted envelope LDA spans the faulty RTI endpoint, unlike the shared BMI in music. No full overlapping decode fits the validated model without inventing a post-RTI start. This limits a single annotation. The other 20 bytes remain ambiguous independently. Both DMC pairs and the candidate comparison lack their opcodes under surviving JMPs. The isolated $40 lacks the immediate adjacency that supports the accepted RTIs. The jump interruptions have no stable word alignment relative to known tile records and damaged operands compete with data. The writer halt ends the supported flow but provides no extent evidence for subfields in the eight-byte trailer, even for the internal zeros. Their brevity, mixed opcode possibilities and absence of equivalent fields across other bank ends leave no confident generic run. No independent revised test emerged. Broad progression includes all challenge types and assisted victory. No further lead IDs. Proceed to editorial acceptance on pass-003, classification incomplete.

## Terminal handoff — incomplete classification, round 3

ROM classification: 99.99% (262139 / 262160 bytes classified; 21 bytes unknown).

Final checkpoint [pass-003](../maps/pass-003.json), 19739 Code, 209576 Data and 32824 Text. Seven inclusive physical hex intervals remain unresolved, $03F3B–03F3C, $07F3B–07F3C, $18C15, $1FE9C–1FE9F, $1FEB8–1FEB9, $1FF3B–1FF3C and $20001–20008. [Review](redirect/r3-a/review.md) and coordinator assessment above support stopping. All eleven [leads](leads.json) verified across rounds 2 and 3. No actionable lead remains. One [missing toolkit feature](toolkit-issues.md), NES-001, limits the FX overlap. Reopen that byte if separate physical entry offsets become representable. Revisit other gaps only with discriminating evidence for disrupted instruction or data boundaries.

Both configured store and map validators passed. The internal state, current map, pass-003, frozen state and baseline map match SHA-256 1431ba510340a5f8c602377f62789ff7022f597e7e19d82ed74f2039d8068bf2. Baseline and all three checkpoint reports match their maps and input. [Editorial acceptance](../commentary/editorial-audit.md) passed for 873 records and 1096 units, including explanations for seven gaps. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the byte-identical final [source](../commentary/source/game.asm) and unchanged input. [Reading copy](../commentary/reading-after.asm) matches expansion. [Remaining uncertainties](../commentary/uncertainties.md) are separate from editorial coverage.

[Archive options](../archive-options.json) account for 35 Markdown paths under the selection rules, with 19 explicit additions and six duplicate historical instruction files omitted. US title and year checked in [gameplay research](gameplay.md). All scenario evidence files present. Free space 21 GiB, no scratch directory. No archive, cleanup or publication performed.
