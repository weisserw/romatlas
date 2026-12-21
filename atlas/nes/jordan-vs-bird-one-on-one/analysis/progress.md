# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized empty state, no baseline or prior leads. Worker to record checkpoint, coverage and verification here.

## Round 1 disassembly handoff, incomplete

ROM classification: 99.99% (131079 / 131088 bytes classified; 9 bytes unknown).

Header 16/0. Physical 8 KiB bank classified/unknown counts 8192/0 each in 0, 2–8, 10–14, 8188/4 in 1, 8190/2 in 9, 8189/3 in 15. Code 35115 (12719 Observed including artificial runs, 22396 Static). Non-code 95964 (74667 Data including header, 20408 Image, 653 Text, 236 Padding). Unknown inclusive $3995–98, $1313B, $1318F, $1E64A–4B, $1E908.

No lead IDs supplied. See [investigation](investigation.md) for structural rationale, exact unresolved questions and [scenarios](scenarios.json) for 6090 unique instruction starts across startup, match, dunk/selection, three-point and artificial period/turn routes. Internal state saved, current exported. Baseline and pass-001 validated, generated and verified byte-identical per [baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json). Map SHA256 ba02918d00b55d2110affbb2dbd9dec1a5f27a7dce88565cbac0b7108a22ebd7. Next phase commentary on generated/pass-001 then redirect to resolve isolated fragments. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 commentary active

Input pass-001. No lead IDs produced or consumed in disassembly.

### Round 1 commentary handoff

All current-source readability work complete on unchanged pass-001. [Review](../commentary/review.json) covers 1,124 regions and 591 named units split across boundaries. [Source notes](../commentary/progress.md), [fresh byte-identical verification](../commentary/verification.json), [refreshed reading copy](../commentary/reading-after.asm). No final editorial audit. No change to classification or execution evidence. Redirect should inspect [five residual questions](../commentary/uncertainties.md) including paired AI return sites, the facing-word hypothesis and two fixed-window gaps. No lead IDs consumed or assigned. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 redirect active

Input pass-001 and verified round 1 commentary. No incoming leads.

### Round 1 redirect handoff

ROM classification: 99.99% (131079 / 131088 bytes classified; 9 bytes unknown).

Unchanged pass-001 with [byte-identical verification](../commentary/verification.json). 35115 code, 95964 noncode. [Handoff and rejection review](redirect/r1/handoff.md), [ledger and tests](redirect/r1/evidence.log), [leads](leads.json). No incoming leads. New R1-FACE and R1-AI propose 4 generic data and 2 static code bytes via ownership and mirrored control-flow checks. Zero accepted during redirect. Pending independent disassembly review, 3995–98, 1313B, 1318F, 1E64A–4B and 1E908 remain unknown. Last two groups lack a discriminating instruction or data pattern. [Scenarios](scenarios.json) now include artificial game over and menu return via Start. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 disassembly active

Input pass-001, R1-FACE and R1-AI per [redirect handoff](redirect/r1/handoff.md).

### Round 2 disassembly handoff

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Incomplete. R1-FACE verified +4 generic data, R1-AI verified +2 code, all Static. Only $1E64A–4B and $1E908 in fixed bank 15 remain unresolved. [Evidence and decisions](investigation.md#round-2-disassembly-pass-002-incomplete) • [ledger](leads.json) • [scenarios](scenarios.json). No new execution. Existing traces including artificial GAME OVER and menu return span 6785 starts and 14343 bytes. Annotation provenance remains 12719 Observed code and 22398 Static code. [Audit](audit2.py) confirms 1122 annotated regions, original entries intact.

|Physical bank|Code|Data including non-code types|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|596|7596|0|
|1|1601|6591|0|
|2|855|7337|0|
|3|1706|6486|0|
|4|1762|6430|0|
|5|1659|6533|0|
|6|430|7762|0|
|7|200|7992|0|
|8|1542|6650|0|
|9|1107|7085|0|
|10|1471|6721|0|
|11|2932|5260|0|
|12|1528|6664|0|
|13|3631|4561|0|
|14|8004|188|0|
|15|6093|2096|3|
|Total|35117|95968|3|

Internal map validated and saved. Current export identical to [pass-002](../maps/pass-002.json), SHA256 b799ee488864511f9470acb2afdef9067346d8e76bae95996254c1b08686e3f8. [Generated rebuild](pass-002-verification.json) verified byte-identical. Next commentary should reconcile three former unknown notes with the new static classifications and review the current source. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary active

Input pass-002 after R1-FACE and R1-AI. Preserve pass-001 commentary before preparing.

### Round 2 commentary handoff

Pass-002 [readability complete](../commentary/progress.md#round-2-handoff-on-pass-002), no classified ranges deferred. All 1124 entries reviewed. [Fresh byte-identical verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) refreshed. [Prior tree](round-2/commentary/) preserved. Classification remains 131085 / 131088. [Unresolved](../commentary/uncertainties.md) fixed bank 15 $1E64A–4B and $1E908, no new discriminator. Final audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 redirect active

Input pass-002 and verified commentary, R1-FACE and R1-AI accepted, no open IDs.

### Round 2 redirect handoff

[Pass-002 rejection review](redirect/r2/handoff.md) and [primary comparisons](redirect/r2/evidence.log). The last 21 small values match two known move arrays of 10 and 11 bytes. The following $60 remains ambiguous. Paired renderers align after the skipped pair and supply no zero-load contract. No proposals, no map changes. Exact residuals $1E64A–4B and $1E908. [Leads](leads.json) updated, no ready IDs. Incomplete pending coordinator review.

### Coordinator rejection decision and final editorial acceptance in progress

I checked [r2 comparisons](redirect/r2/evidence.log), the [rejection reasoning](redirect/r2/handoff.md), [r1 controls](redirect/r1/evidence.log), raw bytes and the filter and sequence source on pass-002. The fixed BPL and JMP bypass both bytes at $1E64A. The paired renderer starts at the following LDX and LDA, replacing both flags and A. Unlike R1-AI there is no second skipped boundary with the same role. Unlike R1-FACE there is neither a second corresponding field word nor a conflict on instruction fallthrough. At $1E908 three exact copies of the preceding direction values agree through the last zero and diverge immediately. The match establishes a left boundary only. The shifted index cannot reach the byte. The separate $BD49 return has branch support absent here. Neither an isolated RTS nor an unrelated literal has enough independent support. These conclusions do not require runtime entry or a precise data schema. No remaining concrete discriminating test identified. Accept terminal incomplete at pass-002 pending editorial checks. No new lead IDs.

### Final editorial acceptance on pass-002

[Editorial report](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) complete. All 1124 regions and 1243 unit records reviewed. Fresh byte-identical rebuild and reading copy. Structural classification unchanged and incomplete at 131085 / 131088, fixed bank 15 $1E64A–4B and $1E908 unknown. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff — round 2, pass-002, classification incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

The percentage rounds up. Bank 15 still contains $1E64A–4B and $1E908 unknown. See [rejection review](redirect/r2/handoff.md) and the coordinator decision above. [Both leads](leads.json) verified, none ready. Reopen only on a discriminating comparison, entry contract or other changed evidence. Internal store and portable map validate. [Checkpoint](pass-002-verification.json) and [editorial verification](../commentary/verification.json) both match the input. [Editorial audit](../commentary/editorial-audit.md) passed after updating the table boundaries and palette stub commentary. [Reading copy](../commentary/reading-after.asm) SHA256 bb0cece06d76100e3d62b7de3560f139d71d23b612eb6be1522ad89faf37624f.

Across [scenario evidence](scenarios.json), 6785 distinct physical ROM instruction starts including artificial routes all fall within mapped code. Of those, 6090 were annotated from observations and another 695 match static code following later game-over and menu testing. No new natural reachability claim. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive selection](../archive-options.json) includes both redirect plans and conclusions and the prior commentary handoff and uncertainties. Only superseded instruction copies explicitly omitted. No archive created or published.

## Round 3 disassembly active

Verified pass-002 internal complement [[124490,2],[125192,1]] against explicit user authorization for manual generic Data on these three bytes only. Prior structural uncertainty stands.

### Round 3 disassembly handoff on pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Complete under the explicit user exception only. 131085 bytes retain structural evidence. [Manual fallback](manual-fallback.md) covers exactly [[124490,2],[125192,1]] in physical offset/length pairs. Fixed bank 15 $1E64A–4B could be a skipped load or literals and $1E908 a return or literal. Both remain ambiguous. Generic Data of unknown meaning, Manual confidence 0.0. [Round 2 review](redirect/r2/handoff.md) stands. R1-FACE and R1-AI remain verified, no ready leads. No new research or gameplay. [Prior execution](scenarios.json) includes artificial runs, 6785 starts spanning 14343 bytes, 12719 bytes marked Observed.

|Physical bank|Code|Data including non-code types|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|596|7596|0|
|1|1601|6591|0|
|2|855|7337|0|
|3|1706|6486|0|
|4|1762|6430|0|
|5|1659|6533|0|
|6|430|7762|0|
|7|200|7992|0|
|8|1542|6650|0|
|9|1107|7085|0|
|10|1471|6721|0|
|11|2932|5260|0|
|12|1528|6664|0|
|13|3631|4561|0|
|14|8004|188|0|
|15|6093|2099|0|
|Total|35117|95971|0|

[Pass-003](../maps/pass-003.json), internal state and current export match SHA256 74ea2b316e09215037dedbc058b3dbd763d512e4048e69d8d1e4233d33424042. All 1124 regions have evidence fields including two manual rationales. All prior regions unchanged. Internal and exported maps validated, [rebuild byte-identical](pass-003-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next commentary should reconcile the two manual entries with prior uncertainty notes and refresh verification and review.

### Round 3 commentary handoff on pass-003

[Complete current-source review](../commentary/progress.md) covers 1124 regions and 1243 unit records. No deferred ranges. Both Manual Data entries retain [unresolved meanings](../commentary/uncertainties.md). No new redirect leads. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial audit pending after redirect.

### Round 3 redirect closure on pass-003

[Handoff](redirect/r3/handoff.md) confirms zero uncovered bytes. The [round 2 review](redirect/r2/handoff.md) stands for all three structurally ambiguous Manual Data bytes. No new experiments, proposals or [ready leads](leads.json). Final editorial audit and verification remain with the coordinator.

## Terminal handoff for round 3 on pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user-authorized [Manual Data exception](manual-fallback.md) accounts for three bytes at [[124490,2],[125192,1]]. Structural evidence covers 131085 bytes. The [rejection review](redirect/r2/handoff.md) and [closure](redirect/r3/handoff.md) still apply. I checked the bypass and array endpoints against the comparison log and assembly. Neither a word match without a reader nor agreement ending before the isolated byte distinguishes the alternatives. No new reachability evidence or lead IDs. No further cycle.

Both state and current map passed validation and match [pass-003](../maps/pass-003.json). The [checkpoint](pass-003-verification.json) and [final commented source](../commentary/verification.json) rebuilt byte-identically. [Strict audit](../commentary/audit.json) passed for 1124 regions and 1243 unit records. [Editorial conclusions](../commentary/editorial-audit.md) and [reading copy](../commentary/reading-after.asm) are current. Reading SHA256 07acfdb48de1d3bccee1a0e2f480d15e53c73af0039221e44b3e3c7bf18bda70. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the manual record, redirect handoffs and prior review conclusions. Only superseded instruction copies are explicitly omitted. The existing game metadata agrees with the [manual and release references](gameplay.md). No archive, cleanup or publication performed.
