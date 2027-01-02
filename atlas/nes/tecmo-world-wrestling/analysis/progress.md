# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is initialized state, no baseline or prior leads. Separate worker assigned prompts/disassembly.txt.

## D1 disassembly • incomplete

Baseline verified once, initial map empty. No incoming leads. See [D1 investigation](investigation.md) for structural evidence, gameplay, uncertainty and D1-Q1..Q4. Seven residual intervals [1E91,1E95), [2D1C,2D1D), [519F,51A0), [549D,549E), [5659,565C), [1617C,1617D), [16207,16208). No commentary audit yet. Input replay reached both modes, training, attacks and grapple. RAM-assisted later opponents, loss and Blue King victory narration. [Routes](scenarios.json).

ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

Rounded percentage, incomplete. Physical 8 KiB PRG and CHR counts. Last column counts bytes of instructions with observed starts, including artificial execution. All 950 regions contain evidence, 85 labels. Static confidence 0.97, observed 1.0.

```
Bank Code Noncode Unknown ObservedCode
header 0 16 0 0
P00 7663 525 4 2154
P01 6280 1911 1 851
P02 5117 3070 5 1558
P03 3863 4329 0 80
P04 0 8192 0 0
P05 25 8167 0 0
P06 0 8192 0 0
P07 25 8167 0 0
P08 5598 2594 0 2783
P09 25 8167 0 0
P10 7660 532 0 979
P11 385 7805 2 105
P12 3528 4664 0 590
P13 25 8167 0 0
P14 2537 5655 0 1342
P15 25 8167 0 22
CHR each 00–15 0 8192 0 0
All 42756 219392 12 10464
```

RPC validation, save and export passed. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical, original SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. [Checkpoint map](../maps/pass-001.json) SHA-256 f74cdcea8b53ea07671d132e93007995f3f084c6a6638fd91348ad89cc95de73. [Toolkit issues](toolkit-issues.md) has one confirmed NES-01 input issue, worked around using buttons arrays, no blockers.


## Round 1 — commentary active

Input pass-001 as verified above. D1-Q1 through D1-Q4 preserved for redirect. Percentage reported before phase start.

## Round 1 — commentary accepted, redirect active

Same pass-001 map. [Commentary](../commentary/progress.md) reviewed 957 entries, [exact verification](../commentary/verification.json). Coordinator checked contact, icon coordinates, picture row packing, voice stack, signed dive and score bands in reading copy. No remaining backlog identified. C1 supports D1-Q2 via reversed HUD reads, D1-Q1 possible selector. Redirect to evaluate D1-Q1 through Q4 and current uncertainties. NES-01 worked around, no new issues.

## Round 1 redirect handoff

Pass-001 and C1 unchanged. [R1 investigation and rejection review](redirect/r1/handoff.md) records the exact complement, indexed HUD loop, paired dive contracts and mirrored terminal checks. [Leads](leads.json) R1-Q1 and R1-Q2 ready, seven bytes proposed and none accepted here. R1-Q3a, Q3b, Q4 blocked on five singleton roles. [Progression](scenarios.json) now includes RAM-assisted staff roll and final TECMO wait. No new toolkit issues found. [NES-01](toolkit-issues.md) workaround used, no blocker.

ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

Rounded percentage, incomplete. Physical counts and execution coverage unchanged from D1.

## Round 2 — disassembly active

Resume pass-001 with R1-Q1 and R1-Q2, preserve C1 and reuse D1/R1 progression and rejection evidence.

## D2

Pass-002 incomplete. [Independent checks](d2.py), [R1 evidence](redirect/r1/handoff.md), [source](../generated/pass-002/game.asm). Resumed pass-001, all 950 original regions identical. Two verified [leads](leads.json), both Static at 0.97. Close both unless contrary evidence emerges.

- R1-Q1, Code 951 SelectDiveByScroll [1E91,1E95), MMC1 [0,1,null,null]. $9E66/6F/7C and their following jumps already choose the same two targets. $9E81 LDX ScrollX retains signed separation in A, BPL to $9ED5 or fall through to $9E85. Both reload X and compare action to $14. Earlier actions preserve A via TAX/TXA across the ±48 origin change, later ones adjust A by eight. SEC/CLC precede those adjustments. Even the held-pose quartet ADC #4 consumes carry cleared by the local CPX. Fixed pair through the signed shift at $9F4A. Matching ring $D3B6 test preserves a computed boundary. Operand semantics and both exact destinations argue against accidental data. Preceding JMP skips this block, entry and natural execution unresolved.
- R1-Q2, Data 952 ReverseHudTileIds [5659,565C), [0,1,2,3]. $D61F sets PPU address $227C. X=3 then LDA $D648,X / STA $2007 / DEX / BNE writes 82,99,40 from $D64B down through $D649. Zero exits to scroll restore. Neither RTS base nor $D64C queue touched. [Pair roots](../traces/d1-pair.json) in this view give two setups, six loads/stores, two exits, zero aggregate drops. Excluded same CPU aliases in [0,1,14,15]. Counts support execution of consumer only.
- Connected paths and constants already classified. Reused [progression](scenarios.json) through gym, versus, grapple, later opponents, loss, victory and assisted staff roll/final wait. No new runs or edits to emulation. No selector in these paths implicates the five singleton gaps. Preserve [R1 rejection review](redirect/r1/handoff.md) for R1-Q3a (519F,549D), Q3b (1617C,16207) and Q4 (2D1C). Matched endings do not distinguish redundant RTS from separators, EA can prefix the dispatcher or provide spacing. Reopen on distinct entry or independent layout evidence. Next commentary should replace both C1 uncertainty notes and retain the unresolved dive entry.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Rounded, incomplete. Physical 8 KiB banks. Observed code includes artificial scenarios. 952 evidence records, 87 labels.

```
Bank Code Noncode Unknown ObservedCode
header 0 16 0 0
P00 7667 525 0 2154
P01 6280 1911 1 851
P02 5117 3073 2 1558
P03 3863 4329 0 80
P04 0 8192 0 0
P05 25 8167 0 0
P06 0 8192 0 0
P07 25 8167 0 0
P08 5598 2594 0 2783
P09 25 8167 0 0
P10 7660 532 0 979
P11 385 7805 2 105
P12 3528 4664 0 590
P13 25 8167 0 0
P14 2537 5655 0 1342
P15 25 8167 0 22
CHR00 0 8192 0 0
CHR01 0 8192 0 0
CHR02 0 8192 0 0
CHR03 0 8192 0 0
CHR04 0 8192 0 0
CHR05 0 8192 0 0
CHR06 0 8192 0 0
CHR07 0 8192 0 0
CHR08 0 8192 0 0
CHR09 0 8192 0 0
CHR10 0 8192 0 0
CHR11 0 8192 0 0
CHR12 0 8192 0 0
CHR13 0 8192 0 0
CHR14 0 8192 0 0
CHR15 0 8192 0 0
All 42760 219395 5 10464
```

RPC validation, save and export passed. [Pass-002 verification](pass-002-verification.json) byte-identical to original SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. [Checkpoint](../maps/pass-002.json), current map and state SHA-256 944e04b1e2f12dfd5ef4e2784a3ddcb460e89ebfb520dfb936e0ad60fb835e9c. [Toolkit issues](toolkit-issues.md) unchanged, one confirmed NES-01 input bug with buttons-array workaround, no blocker or new findings.

## Round 2 — commentary active

Pass-002, R1-Q1 and R1-Q2 accepted. Percentage reported before phase. Preserve C1 before rebasing.

## Round 2 — commentary accepted, redirect active

Pass-002 unchanged. C1 preserved in round-1/commentary. [C2](../commentary/progress.md) and [verification](../commentary/verification.json) cover 957 regions and 1378 units. Coordinator followed dive direction with A preserved, HUD base minus one through rendering restore and note command paths in reading copy. No new backlog or structural leads. Reassess R1-Q3a, Q3b and Q4 on current evidence. NES-01 unchanged.

## Round 2 redirect handoff

Pass-002 / C2, unchanged state 944e04b1e2f12dfd5ef4e2784a3ddcb460e89ebfb520dfb936e0ad60fb835e9c. [Exact ledger and rejection review](redirect/r2/handoff.md) checks the two D2 additions and reset-prefix data comparison against R1. No new proposals or classifications. [Leads](leads.json) R1-Q3a, Q3b and Q4 still blocked on code versus spacing. No ready lead or justified retry. [Progression](scenarios.json) through assisted final wait reused. [NES-01](toolkit-issues.md) one confirmed bug, workaround available, no blockers or new issues. Recommend incomplete stop pending coordinator review.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Rounded percentage, incomplete. C2 verified, final editorial audit pending.

## Terminal handoff — round 2, incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Rounding hides five individual bytes. Code 42,760, including 10,464 bytes with observed instruction starts across natural and assisted scenarios. Non-code 219,395. Use the D2 bank breakdown above. [Pass-002](../maps/pass-002.json) matches current, state and C2 frozen inputs at 944e04b1e2f12dfd5ef4e2784a3ddcb460e89ebfb520dfb936e0ad60fb835e9c. Both configured store and map validators passed again. [Final commentary](../commentary/progress.md), [reading](../commentary/reading-after.asm), [editorial assessment](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [checkpoint verification](pass-002-verification.json) cover all 957 review entries and 1,378 units with byte-identical rebuild. Original hash 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034.

Coordinator accepts the [R2 rejection review](redirect/r2/handoff.md) after checking [R1 scan](redirect/r1/scan.txt), [method](redirect/r1/scan.py), [R2 comparison](redirect/r2/check.txt), original bytes, mapped operands and C2 paths. Physical hex offsets include header.

- R1-Q3a at 519F and 549D. The pose setters at BC1C and BC21 return to the existing terminal RTS. Both matching walk bodies already return. A second RTS could be independent protective code or spacing copied with the bodies. The repeated placement discriminates neither. The apparent D48D pointer is part of STA $07D4 in another bank.
- R1-Q3b at 1617C and 16207. ReadNestedByte balances its saved value around the bank restore. The following outer return suffices in each body. The high-nibble index starts at E1F8, so cannot read E1F7. Even alignment fails at the E16D start. Unlike the fixed pre-vector slots these positions have no independent layout rule. Other adjacent returns with dispatch words establish a possible role only.
- R1-Q4 at 2D1C. AD0C and AD0B word hits at 181BD and 1821A cross instructions. The actual veneer jumps to AD0D. A prefix NOP would leave exactly the same dispatcher state as skipping the byte. Unlike the accepted dive branch there is no distinct operation tying the byte to its neighbors.

None is a clear non-code run. Artificial entry could demonstrate decoding without distinguishing the competing roles. [Leads](leads.json) has no ready follow-up. Reopen only with a discriminating transfer, access, layout constraint or corrected inference. [Scenarios](scenarios.json) include assisted credits and final wait. Natural completion unverified. [Toolkit issues](toolkit-issues.md) records one confirmed input bug NES-01 with a working buttons-array alternative, no blocker. Workflow ends incomplete on evidence, with no remaining phase work. Archive options prepared locally. No archive, cleanup or publication performed.

## Round 3 disassembly — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Map coverage under the explicit user exception. Evidence supports 262,155 bytes (42,760 code and 219,395 non-code). The user explicitly authorized generic Data of unknown meaning for the following five one-byte ranges only, waiving structural proof. They exactly matched the pass-002 complement before annotation. Physical decimal [offset, length] includes the header.

| Range | Hex offset | 8 KiB PRG | Prior unresolved alternatives |
|---|---|---|---|
| [11548, 1] | 2D1C | 01 | R1-Q4 prefix NOP or spacing before the dispatcher |
| [20895, 1] | 519F | 02 | R1-Q3a separate RTS or spacing after a walk body |
| [21661, 1] | 549D | 02 | R1-Q3a separate RTS or spacing after a walk body |
| [90492, 1] | 1617C | 11 | R1-Q3b separate RTS or spacing after the outer return |
| [90631, 1] | 16207 | 11 | R1-Q3b separate RTS or spacing after the outer return |

Applied map.annotate with Manual provenance and zero structural confidence, IDs 953–957 in offset order. [R2 reasoning](redirect/r2/handoff.md) and [lead outcomes](leads.json) stand. No new research, execution or reachability claim. Observed code remains 10,464 bytes including assisted scenarios. All 952 prior regions unchanged.

Each PRG and CHR bank now has 8,192 mapped bytes and zero gaps. The header has 16 mapped bytes and zero gaps. Relative to the D2 bank table above, P01 now has 6,280 code and 1,912 non-code including one manual byte, P02 has 5,117 and 3,075 including two manual bytes, P11 has 385 and 7,807 including two manual bytes. All other rows unchanged. Total mapped non-code 219,400.

Validation, save and export succeeded. State, current and [pass-003](../maps/pass-003.json) match SHA-256 f8ef05ed30b330af3e7d182a6af85ee9e68e05479051e377190b5e9c15462ce9. Checked continuous coverage with no overlaps. [Rebuild](pass-003-verification.json) byte-identical to unchanged input SHA-256 19381b0f5b368082d47cedddc10ba91987d2ce76a55b45112e899247d7213034. [NES-01](toolkit-issues.md) remains nonblocking with buttons-array workaround. No new toolkit findings. Hand off pass-003 for commentary with the five exceptions preserved.

## Round 3 commentary active

Pass-003 percentage reported. Preserve C2 and reconcile IDs 953–957. No new leads.

## Round 3 commentary accepted, redirect closure active

[C3](../commentary/progress.md) on pass-003 covers 957 entries and 1,378 units. [Verification](../commentary/verification.json) byte-identical. Coordinator checked both the new boundary notes and the group selector through energy, side, fighter and direction lookup, plus packed picture, icon, HUD and voice paths. No new lead or readability backlog. [C2 snapshot](round-2/commentary/) preserved. Reconcile R2 with the Manual exceptions only.

## Round 3 redirect closed

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[R3 reconciliation](redirect/r3/handoff.md) confirms pass-003 and C3 preserve the R2 evidence. Five user-authorized Manual Data bytes of unknown meaning complete coverage. Structural evidence covers 262,155 bytes. [Lead history](leads.json) retains three blocked structural questions and no ready leads. No new experiments or proposals. Return to coordinator for final audit.

## Round 3 terminal handoff under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json) remains current. The 262,155 evidence-backed bytes and five user-authorized Manual bytes are distinct. The D3 table above records each exception. Structural proof remains unresolved for R1-Q4, R1-Q3a and R1-Q3b. [R3](redirect/r3/handoff.md) retains the R2 rejection review on unchanged evidence. No ready [leads](leads.json) or further research under this exception.

The configured store and map validators passed. Current map, state, checkpoint and both frozen C3 inputs match. The [checkpoint rebuild](pass-003-verification.json) and [fresh commentary rebuild](../commentary/verification.json) match the original input byte for byte. The [strict audit](../commentary/audit.json) passed all 957 regions and 1,378 units after [editorial review](../commentary/editorial-audit.md). [Reading copy](../commentary/reading-after.asm) refreshed. [NES-01](toolkit-issues.md) remains the only confirmed bug, with a workaround and no workflow blocker.

[Archive options](../archive-options.json) retain the fallback and [game profile evidence](gameplay.md). Checked scripts/archive.py selection against all 26 Markdown files, including ten additional retained documents and six superseded instruction copies omitted from selection. Prior results remain local. Ready for archive. No archive, cleanup or publication performed.
