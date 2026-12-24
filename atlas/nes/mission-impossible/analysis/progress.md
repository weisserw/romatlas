# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress

Input is the initialized workspace, no checkpoint or prior leads. Baseline and verification pending.

## R1 disassembly • incomplete

ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Saved [state](state.json), [current](../maps/current.json), [checkpoint](../maps/pass-001.json) and [source](../generated/pass-001/game.asm). All 1,415 regions have evidence. No incoming lead IDs. No editorial review in this pass.

[Routes](scenarios.json) and [guide notes](gameplay.md) cover normal Start and HMPR, four further password states by RAM edit, room 49 hazards, puzzle, opening and [artificial credits](towin.png). RAM trampoline excluded. 4,243 distinct observed ROM instruction starts, 8933 bytes including 6076 controller-only bytes. All other code static. No full reachability claim.

Only $16E4B–16E4D in PRG 11 remains. Review the apparent jump adjacent to $AE38 under pair 10/11. [Investigation](investigation.md) details the evidence. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


|Physical bank|Code|Data incl. image|Unknown|
|---|---:|---:|---:|
|PRG 0|2872|5320|0|
|PRG 1|0|8192|0|
|PRG 2|895|7297|0|
|PRG 3|210|7982|0|
|PRG 4|6294|1898|0|
|PRG 5|1213|6979|0|
|PRG 6|1595|6597|0|
|PRG 7|578|7614|0|
|PRG 8|0|8192|0|
|PRG 9|432|7760|0|
|PRG 10|6918|1274|0|
|PRG 11|6127|2062|3|
|PRG 12|4021|4171|0|
|PRG 13|3584|4608|0|
|PRG 14|2984|5208|0|
|PRG 15|5464|2728|0|
|Header|0|16|0|
|CHR 0–127 each (1 KiB)|0|1024|0|
|Total|43187|218970|3|

## Round 1 — commentary in progress

Input pass-001 verified. No leads consumed or produced in disassembly. Coordinator reported percentage with three unresolved bytes. Review and verification pending.

## Round 1 — commentary complete, classification still incomplete

[Pass-001 handoff](../commentary/progress.md) covers the whole listing and [inventory](../commentary/review.json). [Verification](round1-commentary-verification.json) matched 262,160 bytes and the [reading copy](../commentary/reading-after.asm) is current. No incoming or proposed lead IDs. Redirect question [C1](../commentary/uncertainties.md) concerns $16E4B–16E4D in PRG 11. The branch pair tests the same frame mask result and both paths bypass the gap. Compare the candidate jump with the following routine’s shared motion tail. No new execution claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 22 GiB free and shared scratch 2.5 MiB.

## Round 1 — redirect in progress

Input pass-001 and verified round 1 commentary. C1 pending, no ready leads at entry.

## R1 redirect complete

Verified pass-001 input. [R1-C1](redirect/r1-c1/handoff.md) ready for independent disassembly review, 3 proposed Static bytes, zero changes here. 262157 classified, 3 unknown at $16E4B–4D. [Added encounter](scenarios.json) by artificial room transition. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — disassembly in progress

Input pass-001, [R1-C1](redirect/r1-c1/handoff.md) ready for independent assessment.

## Pass-002

Round 2 disassembly complete. Full current commentary review pending.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[R1-C1](redirect/r1-c1/handoff.md) verified Static, +3 PRG 11 bytes. [Independent decode](pass2.log) and [annotation](pass2.py) under [10,11,14,15] confirm $16E4B–4D ($AE3B) jumps to $AE50 just like the BNE at $AE36. BEQ takes the attack JMP, which ends immediately before this transfer. Two calls anchor $AE3E. The jump skips the timed actor call, preserving actor X and the existing return through the room check at $88CD. Compare the two exits at $A9D6. The full complementary branch pattern is unique in PRG. A tag and pointer interpretation lacks a local reader or record pattern and leaves the exact relative destination agreement unexplained. Both flag outcomes bypass this transfer. No known entry or execution claim. All linked structures already classified. Reopen only on contradictory evidence.

[State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) equal. All 1416 regions contiguous with evidence, previous 1415 unchanged. Internal and exported maps validated. [Rebuild](pass-002-verification.json) byte-identical. Review [new region 1416](../generated/pass-002/game.asm#L14269) and replace old gap note in commentary. Reused [routes](scenarios.json) through later missions, encounter and artificial credits. Earlier loss unresolved. No new runtime tests as mask outcomes cannot distinguish the claim. R1 disassembly sample remains 4243 instruction starts and 8933 fetched bytes. Natural completion unverified. Disk 22 GiB free, scratch 2.5 MiB. [Report](toolkit-issues.md) — no toolkit issues found.

|Physical bank|Code|Data incl. image|Unknown|
|---|---:|---:|---:|
|PRG 0|2872|5320|0|
|PRG 1|0|8192|0|
|PRG 2|895|7297|0|
|PRG 3|210|7982|0|
|PRG 4|6294|1898|0|
|PRG 5|1213|6979|0|
|PRG 6|1595|6597|0|
|PRG 7|578|7614|0|
|PRG 8|0|8192|0|
|PRG 9|432|7760|0|
|PRG 10|6918|1274|0|
|PRG 11|6130|2062|0|
|PRG 12|4021|4171|0|
|PRG 13|3584|4608|0|
|PRG 14|2984|5208|0|
|PRG 15|5464|2728|0|
|Header|0|16|0|
|CHR 0–127 each (1 KiB)|0|1024|0|
|Total|43190|218970|0|


## Round 2 — commentary in progress

Pass-002 byte-identical, R1-C1 accepted Static. Percentage reported. Refresh affected commentary and preserve round 1.

## Round 2 — commentary complete, redirect in progress

[Current review](../commentary/progress.md) on pass-002 incorporated R1-C1, preserved [prior review](round-1/commentary/progress.md) and [verified](round2-commentary-verification.json) the refreshed listing. All 1,416 records and 2,041 units reviewed. No new leads. Redirect input pass-002 with zero unknown bytes.

## Round 2 — redirect complete

[Pass-002 audit](redirect/r2-check/handoff.md) compared saved fetches including the encounter, dispatch tables, direct targets and bank views. No conflict, zero residual bytes and no new or updated [leads](leads.json). R1-C1 remains Static. [Gameplay](scenarios.json) through artificial credits, loss unresolved. [Report](toolkit-issues.md) — no toolkit issues found. Separate final editorial acceptance and verification pending.

## Terminal handoff after round 2

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification complete at [pass-002](pass-002-verification.json). The 1,416 contiguous annotated regions cover 43,190 code bytes and 218,970 other bytes. Both configured store and map validators passed. [Current map](../maps/current.json), checkpoint, store and frozen commentary inputs match digest f272b23d3422796d35d2855c8a0bb2f72b3ddf90d9b7738009237746265377af. R1-C1 verified Static, entry unobserved. [Redirect 2](redirect/r2-check/handoff.md) found no conflicting fetches among 4,300 distinct recorded ROM instruction starts and no further [ready leads](leads.json). [Gameplay](scenarios.json) includes RAM-assisted missions, encounter and credits. Natural completion and loss screen remain unverified.

[Final editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 1,416 regions and 2,045 units. The audited [assembly](../commentary/source/game.asm) matches the [reading copy](../commentary/reading-after.asm) and [verification](../commentary/verification.json) rebuilt all bytes identically. Use the corrected three-byte interaction records in commentary over the original four-field description in region 768. No classification change. See [semantic limits](../commentary/uncertainties.md).

[Archive options](../archive-options.json) checked against the document selection contract and NES profile. Six additional plans, handoffs and findings selected, three duplicated instruction documents omitted. No archive, cleanup or publication performed. Disk 22 GiB free, scratch 2.5 MiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
