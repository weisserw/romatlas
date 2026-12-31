# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized input, no prior checkpoint or leads. Baseline pending.

## Pass 001 · verified, incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounding hides one unknown byte, file $2A35 at CPU $AA25. [Investigation](investigation.md) records the isolated RTS question, exact context, dispatcher contracts and gameplay evidence. No initial leads. Confirmed 6,443 static instructions (13,143 bytes) and 52,408 non-code bytes. All 190 regions carry structural evidence, all code has explicit fixed views [0,1,2,3]. Commentary and editorial review pending.

|Physical area|Code|Non-code|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7566|626|8192|0|
|PRG 1|5577|2614|8191|1|
|PRG 2|0|8192|8192|0|
|PRG 3|0|8192|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|

[Scenarios](scenarios.json) cover title, stage 1 combat and scoring naturally, then both bosses, stage 4 warp, stage 16 and ending via RAM shortcuts. Selected traced windows total 1,389 natural and 2,271 artificial unique PCs, 2,555 combined, spanning 5,100 instruction bytes. No sampled fetch contradicted static classification. Repeating shared stages offers little prospect for $AA25.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical to input SHA-256 6fd48101b3aa4b5968922a9638eb4d77fd461c5e172fa74aac0b0de48ab57ff4. map.validate and checkpoint validation passed. [State](state.json), [current map](../maps/current.json), [checkpoint map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Map SHA-256 36719556decfe6c782f524f380f4a1ed14bea58065e0eb9369a7c492356af7ee. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary active

Input pass-001. No lead IDs consumed or produced in disassembly. Review the whole current source while preserving the isolated unknown.

Round 1 commentary verified against pass-001. [Handoff](../commentary/progress.md) and [verification](../commentary/verification.json) cover 191 entries including the gap, 304 units. Coordinator reviewed [reading copy](../commentary/reading-after.asm) wave checkpoints, rank and slot barrier (4065 onward), quadrant mask and packet emission (6430), row width and reread logic (7398), and stacked music dispatch (9304). Inline names and explanations trace inputs to effects. Source digest matches verification. No address-derived label suffixes found. D1-Return carried into C1-return.

## Round 1 · redirect active

Input pass-001 and verified commentary. Investigate C1-return and review any proposed exhaustion.

## Round 1 · redirect investigated, incomplete

Pass-001 map unchanged, verified commentary input. [R1-return review](redirect/r1-return/handoff.md) and [lead history](leads.json) cover the full residual $2A35, CPU $AA25 PRG 1 [0,1,2,3]. Zero proposed and zero accepted additions, 65,551/65,552 classified. Compared JMP/RTS sites and C1's untargeted transfer, checked stack producers and indexed consumers. [Focused patched trace](redirect/r1-return/focus.log) followed explosion return through $AAC7 to $A032 and field game over to title. [Scenarios](scenarios.json) updated. No decisive RTS contract or positive non-code pattern. No ready leads or remaining actionable test identified. Coordinator rejection review pending. No toolkit issues found.

## Round 1 · terminal handoff, ROM classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json), unchanged per-bank counts above. D1-Return and C1-return investigated as [R1-return](leads.json), no ready proposals. I accept the [rejection review](redirect/r1-return/handoff.md) after inspecting the source, [comparison](redirect/r1-return/check.log), [implementation](redirect/r1-return/check.py) and [focused trace](redirect/r1-return/focus.log). Reproduced the scan. The final sprite RTS at $AAC7 restores SP from $83 to $85 and returns to $A032. This excludes a local continuation at $AA25 for the tested explosion, without excluding static code. All five comparable JMP/RTS pairs have independent return targets. The redundant $9AAA transfer has a matching destination and shot-state contract. Neither that pattern nor a synthesized return independently explains the isolated $60. Its exact one-byte bounds provide no positive data pattern either. No corrected inference or useful distinct experiment remains. Retain file $2A35, PRG 1, CPU $AA25 unknown. New discriminating evidence can reopen this question.

[Commentary](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [editorial audit](../commentary/audit.json) and [verification](../commentary/verification.json) current. Internal store and portable map validated and matched frozen inputs. Independent ld65 link of the audited object also compared identical. [Scenarios](scenarios.json) distinguish assisted visits. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) preserve redirect plan and conclusions in addition to standard records. No archive or publication performed.

## Round 2 · pass-002 disassembly handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof for the exact physical complement [[10805,1]] (offset, length). Verified against [saved pass-001 state](pass-001-state.json) and [checkpoint](../maps/pass-001.json) before annotation. File $2A35 alone, PRG 1 CPU $AA25 in [0,1,2,3], received unlabeled generic Data via map.annotate, Manual provenance and confidence 0. Meaning unknown. [R1-return](redirect/r1-return/handoff.md) remains exhausted and structurally unresolved. The isolated $60 could be RTS, but neither a return contract nor a data pattern was established. No additional scenarios, research or reachability claims.

65,551 evidence-backed Static bytes (13,143 code and 52,408 non-code) plus 1 Manual exception give 52,409 mapped non-code bytes and full coverage under the exception. Header 16/0 classified/unknown. PRG 0, 1, 2, 3 and CHR 0, 1, 2, 3 each 8,192/0. Only PRG 1 changed, now 5,577 code, 2,614 Static non-code and 1 Manual Data. All prior regions unchanged.

Validated restored state, annotated map and reloaded export. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) match. [Checkpoint verification](pass-002-verification.json) confirms a byte-identical [rebuild](../generated/pass-002/game.asm). Commentary input is now pass-002. Prior review covers pass-001. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · pass-002 commentary handoff

[Pass-001 backup](round-1/commentary/) preserved. [Pass-002 commentary](../commentary/progress.md) and [editorial audit](../commentary/audit.json) complete for 191 regions, 304 units, 65,552 bytes. [Fresh verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. [File $2A35](../commentary/source/game.asm#L7674) remains a Manual Data exception only, possible RTS unresolved. R1-return exhausted C1-return. No new leads, deferred review or toolkit issues.

## Round 2 · terminal redirect handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Input and final checkpoint [pass-002](../maps/pass-002.json). Unknown complement `[]`. The current and checkpoint map hashes match [pass verification](pass-002-verification.json). [Commentary](../commentary/progress.md) passed [audit](../commentary/audit.json), and the source digest matches [commentary verification](../commentary/verification.json). Both rebuilds were byte-identical.

[Lead history](leads.json) reviewed D1-Return → C1-return → R1-return. Added, updated and ready IDs are all empty. The [prior rejection](redirect/r1-return/handoff.md) stands. The [assisted trace](redirect/r1-return/focus.log) shows $AAC7 returning to $A032 on the tested path. Neither a separate RTS contract nor a data use was established for $60. Only file $2A35 (PRG 1, CPU $AA25, banks [0,1,2,3]) counts as unlabeled Manual Data under the user's [[10805,1]] exception. Its role and reachability remain unresolved. The other 65,551 bytes retain Static provenance. No new experiments, actionable leads or pending readability work. Complete under the exception.

### Coordinator acceptance · pass-002

The three sequential workers completed disassembly, commentary and terminal redirect. The prior rejection stands on unchanged evidence. The five independently targeted returns in the comparison and the tested sprite return to $A032 leave the separate $60 ambiguous. I verified the exact change from pass-001, validated the store and portable map and matched the frozen commentary inputs to pass-002. All code spans are covered by reviewed units. I checked the [reading copy](../commentary/reading-after.asm) for wave rank and barriers, quadrant masking, row expansion, the sprite handoff and music stack dispatch. The strict audit passed again. Independent links of both generated and commented objects compared byte-for-byte with the unchanged input. No backlog or ready lead remains.

[Archive options](../archive-options.json) record the exception. Under the toolkit document rules the two redirect records and three earlier commentary reports are retained alongside the standard conclusions. Only three duplicate instruction files from the previous commentary are omitted. Checked the existing game profile against [gameplay research](gameplay.md), the [release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=12) and [boss description](https://www.nintendolife.com/reviews/3ds-eshop/star_soldier_nes). No archive, publication or cleanup performed. At handoff 20 GiB free, scratch 4.4 MiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
