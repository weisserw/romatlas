# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no checkpoint or prior leads. Baseline pending.

## Round 1 — pass-001 disassembly handoff

ROM classification: 99.99% (65544 / 65552 bytes classified; 8 bytes unknown).

Incomplete. Internal [state](state.json) has 150 nonoverlapping Static regions,
20,310 code and 45,234 non-code bytes. File offsets include the iNES header.
The raw [baseline](baseline-verification.json) was byte-identical and provided
no classification. The [checkpoint](pass-001-verification.json) validated,
generated and verified byte-identical. [Map](../maps/pass-001.json) matches
current at SHA-256 67f3e535810017f1b2cc8a772e4faadbb4d7f789042794692490f7df084b00d3.
Original SHA-256 f72b151c4003e82b06b879c56bddc5eeca336039394c3592d275e88eb890fba4.

| File start | Section | Code | Data incl. text/image | Classified | Unknown |
|---|---|---:|---:|---:|---:|
|0000|Header|0|16|16|0|
|0010|PRG 0|7556|635|8191|1|
|2010|PRG 1|7681|504|8185|7|
|4010|PRG 2|3695|4497|8192|0|
|6010|PRG 3|1378|6814|8192|0|
|8010|CHR 0|0|8192|8192|0|
|A010|CHR 1|0|8192|8192|0|
|C010|CHR 2|0|8192|8192|0|
|E010|CHR 3|0|8192|8192|0|

[Investigation](investigation.md) documents control flow, evidence and gaps.
[Scenarios](scenarios.json) cover tournament, all Olympics events, results,
assisted running and championship. [Gameplay](gameplay.md) distinguishes manual
hypotheses from tested routes. No incoming leads. Static discovery established
all accepted code, with 3,662 distinct sampled ROM opcodes (7,635 instruction
bytes) corroborated by boot, ordinary and artificial fetches, no additional
unmapped ROM fetches. Reachability of other paths remains open.
[Toolkit report](toolkit-issues.md) has one missing feature NES-01 (mat),
no suspected or confirmed bugs and no structural blocker.
Next phase is full current-source commentary, then redirect review of file
$14B9, $327D–327F, $3513–3516. No editorial completion claimed.

## Round 1 — commentary active

Input pass-001 verified, no lead IDs consumed or produced by disassembly.

## Round 1 — commentary handoff

Input and output checkpoint pass-001, structural map and state unchanged.
[Source review](../commentary/progress.md) complete across all classified
bytes and three explained unknown spans. [Reading copy](../commentary/reading-after.asm)
refreshed and [rebuild](../commentary/verification.json) byte-identical.
[Redirect questions](../commentary/uncertainties.md) retain file $14B9,
$327D–327F and $3513–3516. No lead IDs consumed or produced. No new toolkit
issues. Final editorial audit pending. Return to coordinator for redirect.

## Round 1 — redirect active

Input pass-001. Coordinator checked AccumulateSecondary, hurdle searches and packed pitch transposition in the reading copy. Corrected carry origin, hex limits and hurdle differences confirmed. Review all eight residual bytes.

## Round 1 — redirect handoff

ROM classification: 99.99% (65544 / 65552 bytes classified; 8 bytes unknown).

Input and output pass-001 unchanged. Internal map validated. All counts,
Static provenance, sampled coverage and verification above still apply.
[Attempt r1-tails](redirect/r1-tails/review.md) tested normalized lane logic,
saved-X exits, address formation and adjacent returns. [Leads](leads.json)
added R1-01 and R1-02 ready for independent disassembly review of file
$327D–327F and $3514–3516 respectively. Six bytes proposed, zero accepted
in redirect. R1-03 ($14B9) and R1-04 ($3513) blocked as isolated returns
versus incidental bytes. No new execution scenarios or reachability claims.
[Toolkit report](toolkit-issues.md) unchanged, one missing feature NES-01,
no suspected or confirmed bugs and no structural blocker. Incomplete.

## Round 2 — disassembly active

Input pass-001, independent review of R1-01 and R1-02. Check neighboring pose block end given redirect observations.

## Round 2 — pass-002 disassembly handoff

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown).

Incomplete after rounding. [State](state.json) comprises 152 nonoverlapping
Static regions with evidence, 20,316 code and 45,233 other classified bytes.
[Map](../maps/pass-002.json) matches current. Internal validation passed.
[Checkpoint](pass-002-verification.json) validated, generated and rebuilt
byte-identically with unchanged ROM SHA-256 and map SHA-256
d106db0593227fd3da996d0a6ce5ce747686952faa87110c6a63e8b6941be5da.

| File start | Section | Code | Data incl. text/image | Classified | Unknown |
|---|---|---:|---:|---:|---:|
|0000|Header|0|16|16|0|
|0010|PRG 0|7556|635|8191|1|
|2010|PRG 1|7687|503|8190|2|
|4010|PRG 2|3695|4497|8192|0|
|6010|PRG 3|1378|6814|8192|0|
|8010|CHR 0|0|8192|8192|0|
|A010|CHR 1|0|8192|8192|0|
|C010|CHR 2|0|8192|8192|0|
|E010|CHR 3|0|8192|8192|0|

[Investigation](investigation.md) and [results](r2/results.txt) verify
R1-01 ($327D–327F, 0.97) by lane correspondence and R1-02 ($3514–3516,
0.95) by saved-X stack and matching exits. Both Static, entry unresolved.
R1-03 $14B9 and R1-04 $3513 remain blocked. D2-01 reopens $324C as
unknown beyond the two matched pose arrays. Six added and one withdrawn.
[Scenarios](scenarios.json) reused, 3,662 sampled ROM starts covering
7,635 instruction bytes unchanged. No new selector or useful replay.
[Toolkit report](toolkit-issues.md) unchanged, NES-01 mat feature missing,
no suspected or confirmed bugs. Next phase is full current-source
commentary, including the split at CPU $B23C, then redirect review.

## Round 2 — commentary active

Input verified pass-002. Carry forward valid review and update changed ranges and dependencies.

## Round 2 — commentary handoff

[Current-source readability](../commentary/progress.md) complete for pass-002.
155 spans and 508 units reviewed, no deferred classified ranges. Fresh
[verification](../commentary/verification.json) byte-identical, reading copy
refreshed. [Prior work](round-1/commentary/progress.md) preserved. Three
[unknowns](../commentary/uncertainties.md) remain at file $14B9, $324C and
$3513 for redirect. No new scenarios or toolkit findings. Audit pending.

## Round 2 — redirect active

Input and output commentary pass-002, no lead IDs added. Reviewed updated exits and preserved pitch and tile explanations. Redirect to review D2-01 with R1-03 and R1-04.

## Round 2 — redirect handoff

Pass-002 [verification](pass-002-verification.json) and [current-source review](../commentary/progress.md) unchanged. [Complement and rejection review](redirect/r2-boundaries/review.md) and [evidence](redirect/r2-boundaries/results.txt) compare post-table boundaries, both sides of return pairs and the new restore. The neutral lookup can exceed its table, but no supported selector passes the tournament and lane gates to access $B23C. [Scenarios](scenarios.json) reused, no new execution. [Leads](leads.json) updated R1-03, D2-01 and R1-04, none ready. Zero proposed or accepted. Static code 20,316, other 45,233, unknown 3 at physical $14B9, $324C, $3513. State validated. [Toolkit report](toolkit-issues.md) unchanged, one missing feature NES-01, no suspected or confirmed bugs, no structural blocker. Incomplete pending coordinator review.

## Pass-002 editorial handoff

[Editorial review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json)
passed for the current source, 155 spans and 508 units. Corrected neutral
indexing and standing pose names. Fresh byte-identical verification and
refreshed reading copy. Classification unchanged, three unknown bytes.

## Terminal handoff — round 2, pass-002, classification incomplete

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown).

The percentage rounds up. The [checkpoint](../maps/pass-002.json) retains
20,316 Static code bytes and 45,233 other Static bytes. Counts by bank and
sampled execution remain as in round 2 disassembly. [Leads](leads.json)
R1-01 and R1-02 verified. No ready leads remain.

Coordinator reviewed the [rejections](redirect/r2-boundaries/review.md),
reproduced the [boundary tests](redirect/r2-boundaries/results.txt), and
compared the [earlier reference scan](redirect/r1-tails/results.txt),
[lane and stack controls](r2/results.txt) and [reading copy](../commentary/reading-after.asm).
Each unresolved file offset holds one $60.

* R1-03 $14B9 (CPU $94A9). Three gates and the palette update share the
  preceding exit. Unlike the four paired returns with distinct control
  paths, neither adjacent routine supplies a role for a second exit.
* D2-01 $324C (CPU $B23C). The paired lists end with the same three IDs.
  A further pair breaks the shared or shifted pattern. The standing pose
  overread yields $B9, and the tournament lane uses generated motion.
  Neither the valid pose ID elsewhere nor the post-table location settles
  spare literal versus return.
* R1-04 $3513 (CPU $B503). An extra bare return would consume saved X
  on the restore path. The preceding publish path already returns. The
  matching PLA/TAX/RTS contracts support only the following three bytes.

The tests exclude particular interpretations without requiring live use.
No independent gate, aligned field or repeat pattern distinguishes an
isolated return from incidental data. A forced PC or arbitrary index
would assume the disputed role. No useful revised test remains on present
evidence. Resume redirect if an independent selector, layout or alternate
exit is established. [Gameplay](scenarios.json) covers both terminal routes
with assisted champion play. [NES-01](toolkit-issues.md) remains the only
finding, a missing mat input feature. No structural blocker.

Internal store and portable map validated. Frozen commentary inputs match
current state and pass-002. [Checkpoint verification](pass-002-verification.json)
and [final audit](../commentary/audit.json) passed byte-identically.
[Editorial acceptance](../commentary/editorial-audit.md) covers 155 spans
and 508 units including explicit uncertainty. The coordinator checked the
corrected neutral lookup, carry handling, pose bounds and changed exits.
[Archive selection](../archive-options.json) retains both research plans
and reviews plus prior commentary handoffs. Only duplicate prior phase
instructions are omitted among additional documents. No archive run.

## Round 3 — pass-003 disassembly handoff

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Classification complete under the user's batch exception. Restored and validated
[pass-002](../maps/pass-002.json). Its physical complement including the header
in the offset basis was exactly [[5305,1],[12876,1],[13587,1]], three bytes
within the ten-byte limit. The user authorized generic Data of unknown meaning
only for these bytes despite unresolved code versus data. Applied map.annotate
with Manual provenance and 0 structural confidence. All 152 Static regions
(65,549 bytes) remain unchanged. All 155 regions have evidence entries.

| File offset | Length | PRG | CPU | Lead and prior ambiguity |
|---|---:|---:|---|---|
|5305 ($14B9)|1|0|$94A9|R1-03. Known paths share $94A8. Second return or incidental data.|
|12876 ($324C)|1|1|$B23C|D2-01. Outside paired pose lists. Spare literal or standalone return.|
|13587 ($3513)|1|1|$B503|R1-04. Cannot restore saved X. Separate exit or incidental data.|

[Prior review](redirect/r2-boundaries/review.md) stands. No lead reopened,
no new research or gameplay. [Sampled coverage](scenarios.json) remains
3,662 ROM instruction starts. No new execution or reachability claims.

| Section | Code | All data | Classified | Unknown |
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|7556|636|8192|0|
|PRG 1|7687|505|8192|0|
|PRG 2|3695|4497|8192|0|
|PRG 3|1378|6814|8192|0|
|CHR 0–3 each|0|8192|8192|0|
|Total|20316|45236|65552|0|

Internal and portable validation passed. [State](state.json), [export](../maps/current.json)
and [checkpoint](../maps/pass-003.json) share SHA-256
2acadec600b4f62459bbb42139fac37b11a861e6e59c7d1dd1315eec3b2c20b2.
[Verification](pass-003-verification.json) rebuilt byte-identically with the
original ROM SHA-256. [NES-01](toolkit-issues.md) remains the only finding.
Hand off pass-003 for current-source commentary and editorial verification.

## Round 3 — commentary handoff

Pass-003 [current-source review](../commentary/progress.md) covers all 155 spans
and 508 units. [Round 2](round-2/commentary/) preserved. The three Manual Data
bytes retain explicit ambiguity. Clarified stance writes, hurdle checks and
marker selection. [Verification](../commentary/verification.json) byte-identical,
[reading copy](../commentary/reading-after.asm) refreshed. No deferred ranges,
new leads or toolkit changes. Final editorial acceptance pending.

## Round 3 — pass-003 redirect handoff

Checked the [checkpoint](../maps/pass-003.json) in physical order. All 65,552
bytes are covered without gaps or overlaps. Compared the [changed source](../commentary/source/game.asm)
and [uncertainties](../commentary/uncertainties.md) with round 2. The even stance
writes to pad history or $0190. Neither destination supplies a new frame index
or return target. Marker, radius and depth explanations leave the
[boundary review](redirect/r2-boundaries/review.md) intact. The shared return,
paired list ends and saved X still leave the three $60 roles unresolved.
Their Manual Data status rests solely on the user exception.

[Lead history](leads.json) records no added, updated or ready leads. Redirect
closed without new experiments or changes to classification or reachability.

## Terminal handoff — round 3, pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Complete under the explicit user exception only. The 65,549 Static bytes
from pass-002 remain unchanged. The three Manual Data bytes at decimal
[[5305,1],[12876,1],[13587,1]] still lack structural proof. See
[retained conclusions](investigation.md) for R1-03, D2-01 and R1-04.
No new leads or execution evidence. [Gameplay coverage](scenarios.json)
remains limited by [NES-01](toolkit-issues.md), a missing mat input feature.
No suspected or confirmed toolkit bugs or outstanding workflow blockers.

[Pass-003](pass-003-verification.json) remained the input and output of
commentary, redirect and final review. The coordinator validated the store
and portable map again and checked the [reading copy](../commentary/reading-after.asm)
against the [editorial findings](../commentary/editorial-audit.md).
[Strict audit](../commentary/audit.json) passed all 155 spans and 508 units.
[Final verification](../commentary/verification.json) matched all 65,552 bytes.
[Archive options](../archive-options.json) retain the game profile, exception,
prior phase handoffs and both redirect plans and reviews. Only duplicate
prior instructions are omitted among additional documents. No archive,
publication or cleanup performed.
