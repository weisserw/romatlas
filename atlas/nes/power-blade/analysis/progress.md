# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is the initialized workspace, no baseline checkpoint or incoming leads.

## Round 1 · pass-001 incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Code 33641 (7797 Observed including artificial scenarios, 25844 Static), Data 97427, Text 16, Image 131072. Baseline and pass-001 validated and rebuilt byte-identically. See [verification](pass-001-verification.json), [routes](scenarios.json) and [investigation](investigation.md). Normal sector 6, assisted final gate, checkpoint, boss object and closing scene. No incoming leads. Resolve ambiguous single 60 bytes at 18D1, 1C4CD, 1CE88 and 1E9B2. No editorial completion claim. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

8 KiB physical bank counts (classified/unknown)

Header 16/0  
PRG0 8191/1  
PRG1 8192/0  
PRG2 8192/0  
PRG3 8192/0  
PRG4 8192/0  
PRG5 8192/0  
PRG6 8192/0  
PRG7 8192/0  
PRG8 8192/0  
PRG9 8192/0  
PRG10 8192/0  
PRG11 8192/0  
PRG12 8192/0  
PRG13 8192/0  
PRG14 8190/2  
PRG15 8191/1  
CHR0 8192/0  
CHR1 8192/0  
CHR2 8192/0  
CHR3 8192/0  
CHR4 8192/0  
CHR5 8192/0  
CHR6 8192/0  
CHR7 8192/0  
CHR8 8192/0  
CHR9 8192/0  
CHR10 8192/0  
CHR11 8192/0  
CHR12 8192/0  
CHR13 8192/0  
CHR14 8192/0  
CHR15 8192/0  

## Round 1 · commentary in progress

Input pass-001 verified. No lead IDs produced. Coordinator reported the rounded percentage with four unresolved bytes.

The checkpoint map and current export both hash to a8b264a231c0e2846725bf1b7058a88662028976c5f705ee08471f40f1eca146. For redirect, distinguish mode 8 monitor/disarm text from confirmed credits. Review the later transition and try a supported shortcut if practical. Check the corrected table fallthrough at 1D603 and the four isolated returns. 

The English title screen and [Nintendo Life's North American release listing](https://www.nintendolife.com/games/nes/power_blade) support the Power Blade README profile, including 1991 and the ID card mechanic. [MobyGames](https://www.mobygames.com/game/12333/power-blade/) also describes the US version's key cards. These sources do not establish local execution.

## Round 1 · commentary handoff

Pass-001 retained. Current-source readability reviewed across all 803 regions, including explanations of four unknown bytes. [Handoff](../commentary/progress.md), [redirect questions](../commentary/uncertainties.md), [fresh byte-identical rebuild](../commentary/verification.json), [refreshed reading copy](../commentary/reading-after.asm). No assigned lead IDs consumed or created. Editorial audit reserved. No structural changes.

## Round 1 · commentary verified, redirect in progress

[Commentary handoff](../commentary/progress.md) covers 803 regions with 1,431 review units. [Verification](../commentary/verification.json) matched the input, reading copy refreshed. Input and output pass-001 unchanged. No lead IDs consumed or created. Redirect begins with [remaining questions](../commentary/uncertainties.md).

## Round 1 · redirect r1 ready

Input verified pass-001 and completed commentary unchanged. [Plan](redirect/r1/plan.md), [rejection review and exact complement](redirect/r1/review.md), [leads](leads.json), [scenarios](scenarios.json). Added ground-attack ready, isolated-60 blocked, postfight verified. Grounded B after level initialization exposed four instruction starts inside two arrays. Independently review five Data bytes at [1D603,1D605) and [1D60E,1D611) for Observed Code, retaining both indexed roles. Zero accepted here. Still 262156/262160, four singletons at 18D1,1C4CD,1CE88,1E9B2. No other supported discrepancies after dispatch, stack, boundary and consumer review. Corrected replay timing to original map frame 776. Assisted final form exits to mode 7 GAME OVER and THANK YOU, no separate credits roll confirmed. Follow disassembly with current-source commentary and redirect. Reuse rejection review on unchanged premises.

## Round 2 · disassembly in progress

Input pass-001. Independently check ground-attack and preserve both uses.
## Round 2 · pass-002 incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Restored verified pass-001. [Independent check and edit](pass2.py) verified ground-attack in [leads](leads.json). Reused [scenarios](scenarios.json) and [ordinary replay](redirect/r1/verified.py) through frame 944, B for 3 at 920 then release for 6 + 15 traced. [Ground aggregates](redirect/r1/ground.json) give two hits each at D5F1, D5F3, D5FE, D5FF and D600 in [0,1,14,15], physical bank 14. Detail capacity zero, 134849 detail drops, zero aggregate drops. This establishes starts, not chronological counts of attacks. LDA #1 clears N/Z, STA preserves both, BEQ falls through and BPL +9 reaches SEC three times then existing RTS D601. Reclassified physical [1D603,1D605) and [1D60E,1D611) as Observed Code. CMP D5F3,Y and LDA D5FA,Y share the angle with seven attack frames and delays, retaining AttackLimits and RecoveryPoses as two seven-byte arrays across the slices. Static Data remains [1D605,1D60E). Connected gravity and pose paths already classified. No claim of deliberate overlap.

Retained postfight verified and isolated-60 blocked per [review](redirect/r1/review.md). No replay needed after ordinary sector 6 and assisted final encounter through mode 7 terminal screen. No changed premise for hex 60 at 18D1, 1C4CD, 1CE88, 1E9B2. Spare return and separator remain plausible at each. Reopen only with a discriminating entry or layout contract. Commentary unchanged for next worker to refresh the attack explanation and labels, then redirect.

[Verified rebuild](pass-002-verification.json) byte-identical, [map](../maps/pass-002.json) identical to internal state and current export. All 802 regions have evidence. All previous regions except split ID 584 preserved. Code 33646 including 7802 Observed (includes assisted paths) and 25844 Static. Data 97422, Text 16, Image 131072. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

| Physical bank | Code | Data incl. text/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|16|0|
| PRG 0 |5528|2663|8191|1|
| PRG 1 |724|7468|8192|0|
| PRG 2 |6|8186|8192|0|
| PRG 3, 6 each |280|7912|8192|0|
| PRG 4, 5, 7, 8, 9, 13 each |0|8192|8192|0|
| PRG 10 |7168|1024|8192|0|
| PRG 11 |7062|1130|8192|0|
| PRG 12 |2020|6172|8192|0|
| PRG 14 |5634|2556|8190|2|
| PRG 15 |4944|3247|8191|1|
| CHR 0–15 each |0|8192|8192|0|

## Round 2 · commentary in progress

Input pass-002, ground-attack accepted. Rounded percentage and exact residual reported. Carry forward prior review and repair remaining routine introductions.

## Round 2 · commentary verified, redirect in progress

Input and output pass-002. Ground-attack incorporated with both indexed roles, no additional leads. [Current source review](../commentary/progress.md) covers 806 regions and 1,434 units. [Verification](../commentary/verification.json) and refreshed reading copy confirmed. Reuse r1 rejection reasoning where premises are unchanged.

## Round 2 · redirect reviewed, incomplete

[Pass-002 delta and rejection review](redirect/r2/review.md) checked new execution against earlier access and control tests. No new proposals or acceptances, four unresolved singleton bytes at 18D1, 1C4CD, 1CE88, 1E9B2 hex. Assisted terminal route confirmed from saved evidence. [Leads](leads.json) updated, none ready. Coordinator review pending.

## Terminal handoff · round 2 · pass-002 incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

The percentage rounds up. Code totals 33,646 bytes including 7,802 annotated Observed, some from assisted scenarios. The other 228,510 classified bytes are data, text and image storage. The per-bank breakdown above applies unchanged. [Current map](../maps/current.json), internal state, pass-002 and frozen commentary inputs share SHA-256 ad0ccd0eea9c16f8caa08877e4479bcc737e0be48cdc8abdfadbb3701bf98d86. Store and map validation passed. Both the [checkpoint](pass-002-verification.json) and [current commentary](../commentary/verification.json) rebuilt byte-identically. The [editorial audit](../commentary/audit.json) passed across 806 regions and 1,434 units. See [reading copy](../commentary/reading-after.asm), [uncertainties](../commentary/uncertainties.md), [routes](scenarios.json) and [lead history](leads.json). No toolkit issues found in [the report](toolkit-issues.md).

I checked the [second rejection review](redirect/r2/review.md) and [first review](redirect/r1/review.md) against the map delta, raw bytes, access scan, branch exceptions and current source. Ground-attack is verified. Its five new code bytes branch within the same arrays and return without creating another entry. Postfight is verified for the assisted mode 7 terminal scene. The mode 8 disarm screen alone did not demonstrate that result. No separate credits roll established.

Isolated-60 remains unresolved. Physical 0x18D1 is skipped by the intro jump and lies beyond the progress-code index domains. At 0x1C4CD the preceding routine has already returned and the apparent address match combines the opcode and first operand byte of BD C4 07. At 0x1CE88 the bounded grid copies start one byte later or at the alternate grid. At 0x1E9B2 the loop jumps away and the unsigned spawn index starts one byte later. These constraints exclude specific consumers. They cannot distinguish a spare RTS from a non-code separator in any of the four positions. Other adjacent returns have separate dispatch or branch evidence. Neither decoding a single opcode nor forcing execution there would resolve the distinction. A supported alternate entry or independent layout constraint could reopen the affected byte. No such method remains actionable on current evidence.

The coordinator accepts terminal incomplete with zero ready leads. The archive selection retains both redirect plans and reviews and the prior commentary handoff and limitations. Only duplicate historical instructions are marked for omission. Historical line references in r1 describe the preserved round-1 listing. No archive or publication was performed.

## Round 3 · pass-003 disassembly verified under explicit user override

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

262,156 bytes retain structural evidence. The remaining 4 bytes are user-authorized exceptions only. Before editing, the loaded state matched verified pass-002 and current export. The entire physical complement including header in the offset origin was exactly `[[6353,1],[115917,1],[118408,1],[125362,1]]` in decimal [offset,length] pairs, within the ten-byte limit. Applied map.annotate only there as unlabeled Manual Data of unknown meaning. Each $60 at 0x18D1, 0x1C4CD, 0x1CE88 and 0x1E9B2 could still be a spare RTS or a separator. The [prior review](redirect/r2/review.md) remains valid. The [isolated-60 lead](leads.json) remains blocked on structural evidence. Ground-attack and postfight remain verified. No research, execution or reachability change.

| Physical bank | Code | Evidence-backed data incl. text/image | Manual Data | Unknown |
|---|---:|---:|---:|---:|
| Header |0|16|0|0|
| PRG 0 |5528|2663|1|0|
| PRG 1 |724|7468|0|0|
| PRG 2 |6|8186|0|0|
| PRG 3, 6 each |280|7912|0|0|
| PRG 4, 5, 7, 8, 9, 13 each |0|8192|0|0|
| PRG 10 |7168|1024|0|0|
| PRG 11 |7062|1130|0|0|
| PRG 12 |2020|6172|0|0|
| PRG 14 |5634|2556|2|0|
| PRG 15 |4944|3247|1|0|
| CHR 0–15 each |0|8192|0|0|

Code 33,646 includes 25,844 Static and 7,802 Observed including assisted scenarios. Static Data 97,422, Text 16 and Image 131,072. All 802 prior regions preserved exactly. All 806 regions carry evidence or the explicit exception. Validation passed. Internal state, current export and [pass-003](../maps/pass-003.json) match SHA-256 ef6b8717ad706f7dfa96bd504d5a3eaebd7f0d6486ff927d098aab2590a11453. [Verified byte-identical rebuild](pass-003-verification.json), unchanged ROM and [no toolkit issues found](toolkit-issues.md). Handoff for current-source commentary on pass-003.

## Round 3 · pass-003 commentary complete

[Handoff](../commentary/progress.md) and [final editorial audit](../commentary/audit.json) cover 806 regions and 1,434 reviewed units. Fresh rebuild matched the ROM and reading copy was refreshed. The four Manual Data exceptions remain [semantically unresolved](../commentary/uncertainties.md). No readability work pending.

## Round 3 · terminal redirect handoff

[Delta review](redirect/r3/review.md) confirms only the four authorized Manual Data entries and corresponding source headings changed. All 262,160 bytes are classified, including four unresolved $60 exceptions. The [prior rejection review](redirect/r2/review.md) still applies. Zero ready leads and no new research or execution claims.

## Round 3 · coordinator acceptance under the batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Accepted [pass-003](pass-003-verification.json) unchanged through commentary and redirect. The [current map](../maps/current.json), saved state, checkpoint map and both frozen commentary inputs match. Sorting by physical offset confirmed exact coverage and agreement with every reviewed interval. The [strict audit](../commentary/audit.json) passed again and rebuilt the [commented source](../commentary/source/game.asm) byte-identically. See the [reading copy](../commentary/reading-after.asm) and [lead history](leads.json).

The [access checks](redirect/r1/audit.txt) and adjacent source still exclude only the specific paths reviewed in round 2. The four Manual bytes above close the map by explicit user authorization. Structural evidence covers 262,156 bytes. No new lead or gameplay claim follows. The [archive options](../archive-options.json) preserve the exception and select the prior commentary conclusions and redirect reviews. All 26 Markdown files under analysis and commentary are accounted for, with only duplicate historical instructions marked for omission. No archive, cleanup or publication performed.
