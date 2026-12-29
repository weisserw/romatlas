# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized mapper 3 workspace, no prior checkpoint or leads. Baseline pending.

The baseline [map](../maps/baseline.json) rebuilt byte-identically, SHA-256 as in workspace.json. Initialization state had zero regions. Vector starts $8003/$80E0/$80A2 verified against NMI, reset and RTI contracts. Fixed PRG slots 0/1/2/3. Initial 2990 static candidates remain proposals until inline fields are excluded. Natural title, play and wave samples are in r1/{title,alpha,fire,late}.json. No edits to the ROM.

### Round 1 disassembly result, pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Storage and physical start|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header 0000|0|16|0|
|PRG 0 0010|7326|866|0|
|PRG 1 2010|6767|1425|0|
|PRG 2 4010|125|8067|0|
|PRG 3 6010|869|7323|0|
|CHR 0 8010|0|8192|0|
|CHR 1 A010|0|8192|0|
|CHR 2 C010|0|8192|0|
|CHR 3 E010|0|8192|0|
|Total|15087|50465|0|

All 429 [internal regions](state.json) carry Static structural evidence at 0.98 confidence. CNROM CPU $8000-$FFFF maps to physical offset CPU minus $7FF0 in slots [0,1,2,3]. Other includes 32768 CHR image bytes. No input leads, no unknown complement. No claim of complete editorial work or exhaustive execution. [Scenarios](scenarios.json) report 1305 unique naturally sampled starts (2550 instruction bytes) and 1671 combined starts (3298 instruction bytes including edited branches), out of 7391 mapped instructions. Initial 90-frame traced probe timed out at 20 s and was discarded. Fresh replay sampled one frame per milestone, zero detail retention by design, no aggregate drops. The ending, boss and Game Over evidence uses edited RAM.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. map.validate, save, export, checkpoint validation and regeneration succeeded. [Checkpoint map](../maps/pass-001.json) SHA-256 878f853d14263ba5621faeb7935fca406aab2ab1d50adf130acb82b23aa4f6c6. [Generated source](../generated/pass-001) rebuilt SHA-256 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Disassembly handoff](r1/summary.md). No leads produced. Coordinator checked continuous physical coverage and verification report. Round 1 commentary active on pass-001.

### Round 1 commentary on pass-001

[Handoff and reading checks](../commentary/progress.md), [review](../commentary/review.json), [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [byte-identical verification](../commentary/verification.json). Static review covered 429 regions and 887 units with no deferred source ranges. Prior scenario evidence unchanged. The $96E2 digit record is addressed by the $96CC bonus code, resolving its earlier semantic uncertainty. No lead IDs consumed or produced. Editorial audit pending final acceptance. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Round 1 commentary follow-up corrected [motion dispatch](../commentary/source/game.asm#L10520), preserving frozen evidence and superseding the original doubled-opcode inference in [investigation](investigation.md). No structural boundary changes. Verified byte-identical and refreshed the reading copy.

Coordinator inspected terrain tags, row patch bounds, callback exchange, motion duration borrow, note pitch and timer handling in the reading copy. Returned DispatchMotion for repair and checked corrected ASL/TAX explanation. Readability accepted. Round 1 redirect active on pass-001, including stale handler evidence.

Round 1 [redirect](redirect/round1-static/handoff.md) on unchanged pass-001 audited successors, stream formats, CHR writes and Cleopatra event gate. No input leads. Produced motion-offset, seed-suffix, center-addend, wave-overlap, terrain-extents, sound-streams, chr-pages. Round 2 disassembly active for independent review of these seven evidence corrections.

### Round 2 disassembly result, pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Storage and physical start|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header 0000|0|16|0|
|PRG 0 0010|7326|866|0|
|PRG 1 2010|6767|1425|0|
|PRG 2 4010|125|8067|0|
|PRG 3 6010|869|7323|0|
|CHR 0 8010|0|8192|0|
|CHR 1 A010|0|8192|0|
|CHR 2 C010|0|8192|0|
|CHR 3 E010|0|8192|0|
|Total|15087|50465|0|


[State](state.json) and [validated checkpoint](../maps/pass-002.json) SHA-256 3d1c7f612060fe2ad61aa062fe87d2e21c17e5b4bd163b042c0b275d028ff889. [Generated source](../generated/pass-002) [rebuilt byte-identically](pass-002-verification.json) to 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e. Restored pass-001 via map.load and updated 11 existing annotations via [map.annotate](r2/apply.py), adding three labels. All 429 regions retain evidence, Static provenance, 0.98 confidence, boundaries and views. Mapper 3 fixed slots [0,1,2,3], CPU minus $7FF0 for physical PRG. Exact unknown complement [].

[Verified leads](leads.json) against the [prior review](redirect/round1-static/handoff.md), ROM bytes, decoded consumers and [replayed checks](r2/results.txt). No new leads or unresolved structural conflicts.
* motion-offset — ASL $00 leaves A intact for TAX. Even byte offsets select eight biased handler words. No natural selection inferred.
* seed-suffix — $9156 contains the negative destination. $B732 selects $9158 and seven reads populate the projectile context, ending at $915E.
* center-addend — $96CC supplies $96E2 via $6B/$6C. $B974 adds 0,0,8 then stops at $FF.
* wave-overlap — 299 nonzero words select 96 starts. $E381 and $E389 share byte 8 with the next count. $E6F1-$E714 duplicates $B2BA-$B2DD.
* terrain-extents — 32 modeled inputs fit. $1A reuses its first row. Two nominal 320-byte direct sections end before $DD10. $DFA3 rotation supplies the type 9 neighbor at index $A4.
* sound-streams — 19 lists end by $F601. 53 roots cover $F602-$FD2E in the balanced traversal. The prior $FD69 reference is a typo for $FD67 ($FA). No suffix use inferred.
* chr-pages — The three known writes use Y=0,1,0. Physical $C010-$1000F is entirely $FF.

[Scenario history](scenarios.json) reused without new play or edits. [Audit](r2/verify.py) confirmed 7,391 mapped instructions, 1,305 unique natural sampled starts (2,550 bytes) and 1,811 combined starts (3,607 bytes) including artificial boss, late, ending, Infinity, Game Over and both Cleopatra samples. The earlier long natural route returned to Alpha. Probing further collisions offers little structural gain. Prior Cleopatra event probe establishes display only. No claim of a natural trigger or actual score. Next is full commentary review on pass-002 and editorial verification. [Handoff](r2/handoff.md). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 2 commentary started on pass-002

Map and state both changed from 878f853d to 3d1c7f61. Preserve prior work in analysis/round-1/commentary and compare physical regions and dependencies before carrying review.

Round 2 [commentary handoff](../commentary/progress.md) reviewed 429 regions and 892 units on pass-002, preserving [round 1](round-1/commentary). [Verified](../commentary/verification.json) byte-identical and refreshed [reading copy](../commentary/reading-after.asm). All seven evidence updates reconciled. Redirect should correct the [two-column lookup](../commentary/uncertainties.md) in region 412. No classification change, unknown ranges or new execution samples. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Coordinator accepted round 2 readability on pass-002 after inspecting the column increments, variant selection, wave windows and stream limits. No commentary leads consumed or produced independently. Round 2 redirect active.

### Redirect 002 on pass-002

Map and state remain 3d1c7f61, 65,552 classified bytes, unknown []. [New inspection](redirect/round2-probe/handoff.md) traced both terrain increments, score addends, family attribute limits and three isolated loop fragments. [Results](redirect/round2-probe/results.txt) update terrain-extents and sound-streams in [leads](leads.json) for independent evidence review. Zero proposed new bytes or new execution samples. Progression history retained. No toolkit issues.

### Round 3 disassembly started on pass-002

Independent verification of terrain-extents and sound-streams from [redirect 002](redirect/round2-probe/handoff.md).

### Round 3 disassembly result, pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

|Storage and physical start|Code|Other classified|Unknown|
|---|---:|---:|---:|
|Header 0000|0|16|0|
|PRG 0 0010|7326|866|0|
|PRG 1 2010|6767|1425|0|
|PRG 2 4010|125|8067|0|
|PRG 3 6010|869|7323|0|
|CHR 0 8010|0|8192|0|
|CHR 1 A010|0|8192|0|
|CHR 2 C010|0|8192|0|
|CHR 3 E010|0|8192|0|
|Total|15087|50465|0|

Restored pass-002 via map.load. [Updated five annotations](r3/apply.py) and added three labels. All 429 contiguous regions have evidence, Static provenance and 0.98 confidence. No changes to classification or execution views. Exact unknown complement []. Mapper 3 fixed PRG [0,1,2,3], physical offset CPU minus $7FF0. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) SHA-256 1b1f9799a13438fac54ab90599b765b914a1328e6b08030eb94d293b8254664b. map.validate and checkpoint validation passed. [Generated assembly](../generated/pass-003) [rebuilt byte-identically](pass-003-verification.json) to 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e.

[Both leads verified](leads.json) from [replay](r3/results.txt), ROM and [independent checks](r3/checks.txt). No new leads.
* terrain-extents — Two increments select column 20 and source 10. Including families $4F/$50/$54 still yields one type 9 in slot zero and maximum four registrations per row. Nominal awards 100 and 1000000. Maximum family lookup $EF54.
* sound-streams — Independent counted-body products give 60, 240 then 32, and 4 notes for the isolated loops. Stack peak six bytes. No playback or added cue root inferred.

Reused [scenarios](scenarios.json) including ordinary firing and movement and artificial late encounter, clear, ending, Infinity, Game Over and Cleopatra display. No further representative milestone missing or new edits. Natural sample 1,305 starts (2,550 bytes), combined 1,811 (3,607 bytes), 7,391 mapped instructions. No natural Cleopatra timing or payout established. [Handoff](r3/handoff.md) for full commentary and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found. 20 GiB free, no scratch directory.

### Round 3 commentary started on pass-003

Both snapshots changed from 3d1c7f61 to 1b1f9799. Preserve pass-002 and compare physical ranges and dependencies before carrying review.

[Round 3 commentary handoff](../commentary/progress.md) on pass-003. All 429 regions and 894 units reviewed, no pending ranges. Reconciled five evidence edits and consumers. [Verified](../commentary/verification.json) identical SHA-256 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e and refreshed reading copy. No classification, scenario or execution changes. [Limitations](../commentary/uncertainties.md) add no structural leads. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Coordinator accepted round 3 reading copy on pass-003 after checking two-column shot matching, hit counter, event bits, score-before-replacement, threshold branch and isolated sound loops. No further commentary leads. Round 3 redirect active.

### Round 3 redirect on pass-003

[Writer and row review](redirect/round3-writers/handoff.md) checked the final award word against ordinary producers and slot indexing. No explicit selector ten, no boundary conflict. Reused unchanged control, sound and representative gameplay evidence. [Results](redirect/round3-writers/results.txt) confirm 65,552 accepted bytes, exact unknown complement [], unchanged views. [Redirect 003](leads.json) adds and updates no IDs. No proposed bytes or actionable leads. Editorial audit and final verification remain. 20 GiB free, no scratch directory. [Report](toolkit-issues.md), no toolkit issues found.

### Final editorial acceptance started on unchanged pass-003

Reviewing redirect 003 row and award dependencies and final inventory.

[Editorial audit](../commentary/editorial-audit.md) completed on pass-003. Reconciled redirect 003, identified two explosion descriptors within existing data, standardized field and CPU aliases, corrected source-relative review paths. [Toolkit audit](../commentary/audit.json) passed with 429 regions and 896 units. [Verified](../commentary/verification.json) SHA-256 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e and refreshed reading copy. No changes to classification or execution. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff — round 3, pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Whole-ROM classification and current-source editorial acceptance complete. All 429 regions have static evidence. Totals remain 15,087 code and 50,465 other bytes. The [current map](../maps/current.json), [state](state.json), [checkpoint](../maps/pass-003.json) and frozen commentary inputs agree at SHA-256 1b1f9799a13438fac54ab90599b765b914a1328e6b08030eb94d293b8254664b. Configured release binary map validation passed. [Checkpoint verification](pass-003-verification.json) and [final source audit](../commentary/audit.json) both rebuilt the original SHA-256 25658bb31bcb41ca5d4472f7d5443bca135596b8b74347253f13f5c06367522e.

[Editorial checks](../commentary/editorial-audit.md) finished the [source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm), including the row-14 alias and explosion records. Coordinator rechecked those explanations and the [acceptance script](r3/acceptance.py) verified that all 896 reviewed units partition the file exactly. No pending reviews. [Final redirect](redirect/round3-writers/handoff.md) left no ready leads. All seven [lead IDs](leads.json) verified. [Scenarios](scenarios.json) sampled 1,305 natural instruction starts, 1,811 including edited states, of 7,391. [Limits](../commentary/uncertainties.md) include natural bonus timing and unconfirmed sound fragment playback. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the game profile and 13 additional handoffs, plans and uncertainty records. Six historical instruction copies omitted from selection match the current instructions byte-for-byte. Local evidence remains intact. No archive, cleanup or publication performed.
