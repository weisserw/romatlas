# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly
Initialized workspace, no input checkpoint or prior leads. Inspect and baseline pending. Disk 22 GiB free, scratch absent.

### Round 1 disassembly result • incomplete
ROM classification: 100.00% (262147 / 262160 bytes classified; 13 bytes unknown).

42,600 code (10,309 Observed, including edits), 88,413 Data including header, 62 Text and 131,072 Image. Classified/unknown per physical 8 KiB PRG bank in decimal index order 0–15
```
8192/0 8191/1 8190/2 8192/0 8187/5 8192/0 8189/3 8192/0
8191/1 8192/0 8192/0 8192/0 8192/0 8191/1 8192/0 8192/0
```
Header 16/0. CHR banks 0–15 each 8192/0. Physical unknowns inclusive $2025, $53CB–CC, $80FD–FF, $93CB–CC, $CC8F–91, $10B9A and $1BF51.
No input leads. Title, jungle, pause naturally, then stage transitions, dugout, final approach, victory film and loss via edits recorded in scenarios.json and traces/*-coverage.json. Vector discovery and control-flow analysis in traces/vector-discovery.json and cfg1.py, evidence and next tests in investigation.md. Confidence is structural. Execution and source readability are separate.
Baseline and pass-001 byte-identical to workspace SHA256, map.validate OK, analysis/state.json saved, maps/current.json exported. See baseline-verification.json and pass-001-verification.json (map SHA256 2d394d15c1319e20612005103a1743b958b8c3e2301811e91a44537abf339ef5). Next commentary should load state, never rerun first-pass builder over changes. 22 GiB free, no scratch directory. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 commentary
Input pass-001, verified current map hash and exact complement. No lead IDs. Readability pending.

#### Round 1 commentary handoff • pass-001
Readability covered all 1,286 scaffold entries including the 927 code ranges, 334 data, two text and 16 CHR ranges and seven explained unknowns. No deferred classified scope. See [progress](../commentary/progress.md), [source](../commentary/source/game.asm), [reading](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [limits](../commentary/uncertainties.md). Fresh verify byte-identical to workspace SHA-256 and read refreshed. Final editorial audit pending. Structural complement unchanged at 13 bytes. Semantic limits include precise object roles, mixed-table boundaries, CHR identities and live use of copied routines.

Redirect should retain the seven gap checks in investigation.md. In [2,3,14,15] the ten-tile keys at file $4268–$4285 are comparison strings. CPU $8224, $8235 and $8246 compare all ten bytes before branching to music test ($827F for KOMADA) or film ($8276 for SUZUKIKUN or HIROKUN), padded on the right with spaces. Correct the display-string rationale if revising map evidence. For a bounded replay branch from the loss route, ensure the score beats one of the five ranks and test the padded name in $20–$29 at comparison time, distinguishing edits from natural play. Track selector wraps over nine entries. No new classification claimed.

### Round 1 redirect
Input pass-001, verified commentary, no outstanding lead IDs. Seven gaps and name tests per preceding handoffs.

#### Round 1 redirect handoff
Pass-001 unchanged, 262147/262160 classified. [Ledger](redirect/r1/audit.txt) and [review](redirect/r1/review.md). Proposed 12 Static bytes, accepted zero in redirect. Ready film-tail, intro-tail, frame-jump, night-restart, shot-pair and name-keys evidence correction in leads.json. Blocked meter-return $10B9A. Use comparison and route evidence directly for independent review. Name, music and shelter artificial visits added 855 physical instruction starts (5995 total), no aggregate loss. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 22 GiB free, scratch absent.

### Round 2 disassembly
Input pass-001. Review film-tail, intro-tail, frame-jump, night-restart, shot-pair and name-keys. Retain meter-return rejection scope. Current commentary frozen against pass-001.

### Round 2 disassembly result • pass-002 incomplete
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Internal unique byte count by kind includes 42,606 Code, 88,419 Data, 62 Text and 131,072 Image. Classified/unknown header 16/0, PRG banks 0–7 and 9–15 each 8192/0, PRG 8 alone 8191/1, CHR banks 0–15 each 8192/0 (decimal indices). Only file $10B9A CPU $8B8A [8,9,14,15] remains unknown.

Verified film-tail and intro-tail as clipped operand Data, shot-pair as generic Data in both copies, frame-jump and night-restart as Code. Corrected name-keys Text rationale. All Static. [Checks and edits](map2.py), [bank contexts](leads.json), [comparison ledger](redirect/r1/audit.txt), [experiments](redirect/r1/check.txt), [rationale](redirect/r1/review.md). Reused [scenarios](scenarios.json) through edited ending, shelter fight, ranking and music. Confirmed 5,995 physical starts including edits, none in gaps. No unchanged reruns needed. Meter-return blocked pending evidence beyond a standalone RTS following a tail jump.

Loaded pass-001 state, map.validate OK, saved state.json and exported maps/current.json. [Pass-002 verification](pass-002-verification.json) byte-identical to workspace SHA256. Commentary still on pass-001, refresh six gap stretches and review name label. 22 GiB free, scratch absent. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 commentary
Input pass-002 verified against current map and store. Carry forward pass-001 review after preservation. Six accepted leads as above.

#### Round 2 commentary handoff • pass-002
Readability complete for all 1,286 regions and 1,882 unit records. No classified ranges deferred. [Prior commentary](round-1/commentary/progress.md) preserved. [Progress](../commentary/progress.md), [source](../commentary/source/game.asm), [verification](../commentary/verification.json), [reading](../commentary/reading-after.asm) and [limits](../commentary/uncertainties.md). Fresh verify byte-identical, reading refreshed, final audit pending. Six gaps and name-keys incorporated, including tested music IDs and film comparisons. Corrected tunnel meter and equipment split and expanded scene helper notes. Mixed tables, exact object identities and live use of copied routines remain uncertain.

Only meter-return at file $10B9A remains unknown. See game.asm lines 16655, 17208–17224 and [prior rejection](redirect/r1/review.md). No new entry or consumer emerged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 22 GiB free.

### Round 2 redirect
Input pass-002, commentary source hash b22ee9fc6acdeb5d95472b5fd3a6df647fd8d138145dee5e8d1b3c8d4507030e verified. Remaining lead meter-return. Check structural analogues and sufficiency of prior rejection.

#### Round 2 redirect handoff • incomplete
Pass-002 unchanged. [Rejection review](redirect/r2/review.md) and [physical ledger](redirect/r2/result.txt). Only $10B9A CPU $8B8A [8,9,14,15] remains unknown. No ready leads, zero proposed or accepted. Call/tail variants, return address production and indexed data consumers did not distinguish RTS from residue. No new execution. Prior 5995 starts include edits. Coordinator review required. 22 GiB free, scratch absent. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 coordinator rejection review and editorial acceptance
Inspected r1 audit.txt and check.txt, r2 review.md, test.py and result.txt, physical $10B90 and both apparent pointer hits, and the calling, row queue and meter source. Accepted the narrow rejection of meter-return on pass-002. The actual callers resume after JSR $8B81 via QueueMeter's own RTS following the adjusted inline pointer. The next routine has its own jump entry. Both literal address hits are consecutive tile numbers. The jungle jumps lack a trailing return and all 16 mapped post-jump returns have other branch inputs. These constrain ordinary flow and defeat automatic epilogue inference, without disproving an independent return. Unlike a clipped operand there is no matching donor sequence, and unlike the overwritten shot mask a one-byte RTS has a plausible standalone function. Neither generic Data nor Code is established. No corrected inference or useful outstanding route found. Terminal classification incomplete, no actionable leads. Final editorial audit and archive options pending.

### Round 2 final handoff • terminal incomplete
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

[Decision](handoff.md) and [review](redirect/r2/review.md) stand on pass-002. No ready leads remain. [Lead history](leads.json) records six verified and one unresolved. Final [editorial audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed for source SHA-256 4499d020d838a4b995b98a407387430f3f8a942f05fa2c544a8af402184e7f38. Source additions shifted the second review's line references by three lines. The refreshed [reading copy](../commentary/reading-after.asm) contains the audited source. Checked all 1,286 region and 1,882 unit records with the audit, including the explained gap. Store and portable map validation both returned OK. Current store, map, pass-002 map and frozen comparison files match. Baseline, pass-001, pass-002 and commentary byte-identical reports match the input hash.

[Archive options](../archive-options.json) account for ten additional Markdown files under the archive selection contract. Seven retained findings, handoffs and plans, three duplicate old instruction files omitted. Release sources in [gameplay](gameplay.md). No archive, cleanup or publication performed. 22 GiB free and scratch absent. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 3 disassembly handoff • pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Verified input hash and pass-002 state, current and checkpoint map equality. The physical complement including header was exactly [[68506,1]], within the ten-byte limit. By explicit user authorization for this batch only, map.annotate assigned file [$10B9A,$10B9B) CPU $8B8A [8,9,14,15] to generic Data of unknown meaning, Manual confidence 0. This exception to structural proof accounts for one byte. [Meter-return review](redirect/r2/review.md) stands. QueueMeter already returns to the caller, but $60 could be an independent RTS or residue. No new research or gameplay. Prior 5,995 physical starts include artificial scenarios. No new reachability claim.

All 1,285 prior annotations preserved. All 1,286 current regions carry evidence notes. Code 42,606, Data 88,420, Text 62, Image 131,072. Header 16 Data. PRG and CHR banks 0–15 each 8192 classified and 0 unknown, CHR entirely Image. PRG Code/Data/Text in bank order from 0 through 15 follows.

    2147/6045/0  687/7505/0  6846/1316/30  709/7483/0
    6983/1209/0  709/7483/0  2975/5217/0   465/7727/0
    3317/4875/0  465/7727/0  7183/977/32   998/7194/0
    5663/2529/0  179/8013/0  3066/5126/0   214/7978/0

Internal validation passed before and after. Saved state, exported current map and [checkpoint map](../maps/pass-003.json) match. Portable validation passed and [rebuild](pass-003-verification.json) matched input byte for byte. Commentary should refresh the prior gap, retain the ambiguity and verify the current source. Editorial review pending. 22 GiB free, scratch absent. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 3 commentary and editorial handoff • pass-003

[Pass-002 commentary](round-2/commentary/progress.md) preserved. [Inventory and review](../commentary/progress.md) complete for 1,286 regions and 1,882 units, none deferred. [Final audit](../commentary/audit.json) passed, [rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Source SHA-256 592ab8a8a0717d08754a5b3140e5c467da3f727e5ced5e1cb774f98abbad15c1. File $10B9A is Manual generic Data by request with [meaning unresolved](../commentary/uncertainties.md). No new lead, research or toolkit issue. 22 GiB free.

### Round 3 redirect handoff • terminal, pass-003

[Checkpoint](../maps/pass-003.json) intervals cover all 262,160 bytes without gaps or overlap. Residual []. Audited source hash matches the commentary handoff. [Lead history](leads.json) has six verified and only meter-return historically blocked. No actionable leads remain. The accepted [review](redirect/r2/review.md) still applies. QueueMeter returns directly to the caller, leaving a detached RTS and residue indistinguishable at file $10B9A. User-authorized Manual Data [[68506,1]] closes that gap without resolving role or reachability. No new experiments. 22 GiB free, scratch absent. No new toolkit issue.

### Round 3 coordinator acceptance • terminal pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Final decision](handoff.md) separates 262,159 evidence-backed bytes from one user-authorized Manual Data exception at [[68506,1]]. The prior meter-return rejection stands. No leads produced or promoted. No new execution. The final map preserves each pass-002 region verbatim. Store and portable validation passed again. The pass-003 map matches the store, current map and both frozen inputs. Checked all inventory IDs, kinds, offsets and lengths against the map and confirmed that the reading copy contains the audited assembly. Both rebuild reports match the unchanged input hash. No pending review.

Checked scripts/archive.py selection rules and all analysis and commentary Markdown paths. [Archive options](../archive-options.json) retain nine additional documents and omit six superseded instruction copies. The game profile agrees with the US cartridge record and release list linked in [gameplay](gameplay.md). Ready for archive. No archive, cleanup or publication performed. 22 GiB free, scratch absent. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
