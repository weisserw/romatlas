# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no prior checkpoint or lead. Inspect and baseline pending.

## Round 1 disassembly — pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Internal union is continuous from $00000 to $20010 exclusive. 22,881 code bytes in 11,451 instructions and 108,207 non-code bytes including the header. All 630 regions carry evidence. Aggregate fetch coverage spans 3,307 instruction starts (6,480 bytes, including artificial observations). Full commentary and editorial review pending. No incoming lead IDs.

| Physical 8 KiB PRG | Code | Other classified | Unknown | Fetched bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 638 | 7554 | 0 | 426 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 3273 | 4919 | 0 | 1760 |
| 11 | 5979 | 2213 | 0 | 1241 |
| 12 | 5156 | 3036 | 0 | 1097 |
| 13 | 1138 | 7054 | 0 | 355 |
| 14 | 5845 | 2347 | 0 | 914 |
| 15 | 852 | 7340 | 0 | 687 |

[Verified baseline](baseline-verification.json) and [pass-001 rebuild](pass-001-verification.json) both byte-identical to input SHA-256 72faa25c81e9535b39b5e2b2242e930bc55ff0d1131f9baf1920930d43692ce8. map.validate succeeded. Saved [internal state](state.json), [current export](../maps/current.json), [checkpoint](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm). Pass map SHA-256 bcf70bdbdde7973fb457901b6086a042c666306487ff3d1d08655b29d2716bca.

Evidence in [scenarios](scenarios.json), [bank-aware listing](d1/listing), [gap inspection](d1/review), [traversal](d1/walk.py) and [annotation definitions](d1/annotate.py). Title, jump, field and menu by normal input. Artificial transitions reached the overhead world, mountain, dialogue, boss, opening doors and terminal message. No claim of unaided completion. No unresolved physical gaps. Next review static-only entries, inline dispatch boundaries and readable behavior across the generated source. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Disassembly output pass-001 verified identical, no lead IDs consumed or produced. Coordinator checked contiguous evidence-bearing coverage and current map digest. Input to commentary is pass-001. Full review pending.

## Round 1 — commentary handoff

Input and output map checkpoint pass-001, unchanged. ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). All 630 scaffold entries and 423 distinct routine or data units reviewed, including all 22,881 code bytes and 108,207 other bytes. No pending readability ranges or lead IDs. Named all direct branches, control tables and RAM operands. Corrected the sprite directory and room-axis descriptions in commentary. [Scope and examples](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [review](../commentary/review.json), [limitations](../commentary/uncertainties.md), [fresh byte-identical verification](c1/verification.json). Unresolved natural entry paths for two helpers, precise item and actor identities and unused selectors have mechanical explanations. No structural leads raised. Editorial audit pending coordinator acceptance.

## Round 1 — redirect active

Input pass-001 and verified commentary. Check static routines, dispatch bounds and discrepancies in frozen map evidence.

## Round 1 redirect handoff

Pass-001 unchanged, 131088 classified and zero unknown. [Redirect evidence](redirect/r1-a/handoff.md) and [leads](leads.json) propose R1-sprites, R1-axis and R1-spawn for independent review. Two one-byte data boundary corrections and coordinate naming, no new bytes. No toolkit issues found. Next disassembly should verify all three together and refresh map, rebuild and commentary.

## Round 2 — disassembly active

Input pass-001. Review R1-sprites, R1-axis and R1-spawn from r1-a together.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

All 634 regions carry evidence. Only prior IDs 10, 11, 414, 415, 525 and 526 changed, with four new Static data splits. Sort by offset for traversal. Code, views and fetch evidence are unchanged. 22,881 code bytes and 108,207 other bytes. Saved [scenarios](scenarios.json) document 3,307 fetched starts covering 6,480 bytes including artificial routes. Normal menu and field, patched overhead, mountain, NPC, boss attack, doors and final text already cover representative milestones. No separate credits path identified after $A711 clears the task. Further replay would not distinguish these data boundaries. No new state edits or execution claims.

* R1-sprites verified. [6,7,14,15] $806F/$8074 and $80BF–D7 select directories at $8139 and $8674. Forward parsing matched every distinct pointer to 71 player and 164 actor records. $993B needs six tuples including Y at file $D963 before fill at $D964.
* R1-axis verified. [12,13,14,15] $855A–74 loads $8716 with X=1 and $86CA for X=0. $919F/$91AA route $17/$16 to $10/$11. $C117 resets the latch before horizontal then vertical $2005 writes. $16 wraps at 240. Swapped names on the original 76-byte columns.
* R1-spawn verified. [12,13,14,15] $AB22–AB97 handles delay, packed repeat and cap, repeat delay, variant and position. Simulating cursor progress yielded 11 lists from 12 pointers. Eight records from $AD20 require restart zero at file $1AD58. Fill begins $1AD59. [10,11,14,15] area 02 key 01 selects 11 at $9AE1–E3 and task 8 selects bank 6 $AB0F. Static case only.

[Independent checks](d2/verify.py), [listing](d1/listing), [map edits](d2/apply.py), [lead history](leads.json). No retries warranted without contradictory evidence. New splits separate directories and records. No change to natural selector or standalone helper uncertainty.

| Physical 8 KiB PRG | Code | Other classified | Unknown | Fetched bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 638 | 7554 | 0 | 426 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 3273 | 4919 | 0 | 1760 |
| 11 | 5979 | 2213 | 0 | 1241 |
| 12 | 5156 | 3036 | 0 | 1097 |
| 13 | 1138 | 7054 | 0 | 355 |
| 14 | 5845 | 2347 | 0 | 914 |
| 15 | 852 | 7340 | 0 | 687 |

map.validate succeeded. [State](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA-256 5a29f8ce1f5e4f60d95f7a7d97fc24f938d64702485b81bbac769eef80531f22. [Assembly](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json) to 72faa25c81e9535b39b5e2b2242e930bc55ff0d1131f9baf1920930d43692ce8. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Full current-source commentary and editorial audit pending.

## Round 2 — commentary active

Input verified pass-002. R1-sprites, R1-axis and R1-spawn accepted. Preserve round 1 and refresh affected source and review.
## Round 2 — commentary handoff and redirect active

Pass-002 unchanged. [Commentary handoff](commentary-2/handoff.md) reports all 634 regions and 431 distinct units reviewed. [Verification](commentary-2/verification.json) matches current source, byte-identical rebuild and refreshed reading copy. R1-sprites, R1-axis and R1-spawn carried into commentary, no new lead IDs. Round 1 preserved. Redirect input pass-002 and current commentary.

## Round 2 — redirect handoff

[r2-a](redirect/r2-a/handoff.md) checked the ten changed regions against pass-002, simulated 3,840 area and page inputs and examined the exit and dialogue arrays. No boundary conflict, no unknown interval and no new lead. All three round 1 leads verified. No map change. Natural selection remains separate from the static domain. Final editorial review follows.

## Round 2 — terminal whole-ROM handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) is final. All 634 regions have evidence. Internal store, current map, checkpoint and frozen commentary inputs match SHA-256 5a29f8ce1f5e4f60d95f7a7d97fc24f938d64702485b81bbac769eef80531f22. Configured store validate and map validate both returned ok. Code totals 22,881 bytes and other classifications total 108,207 bytes. Sampled execution covers 6,480 bytes including artificial scenarios. The [scenario record](scenarios.json) distinguishes ending shortcuts from an unaided victory. Two static helpers still lack known callers.

[Editorial findings](../commentary/editorial-audit.md), [audit](../commentary/audit.json), [verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) are current. The 777 review fragments tile the entire image. A separate local ca65 and ld65 build in generated/final-review compared identical with input/game.nes by cmp and SHA-256. [Leads](leads.json) all verified. [Final redirect](redirect/r2-a/handoff.md) has no further proposals. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain eight additional documents and omit only three superseded copies of worker instructions. All 21 Markdown paths accounted for. The NES description uses the [gameplay sources](gameplay.md). No archive, publication or workspace cleanup performed.
