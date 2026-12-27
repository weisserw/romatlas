# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no baseline or previous leads. Output checkpoint and verification pending.

## Round 1 disassembly, pass-001, incomplete

ROM classification: 99.99% (131077 / 131088 bytes classified; 11 bytes unknown).

Header 16 bytes of data. Whole ROM 32,211 code and 98,866 data. All 1,437 regions have evidence. The 4,539 distinct instruction starts cover 9,260 code bytes in the sampled runs, including 5,651 from unmodified inputs and 3,609 additional bytes from edited scenarios. Other code is Static. Source commentary and editorial review remain pending.

8K bank | Code | Data | Classified | Unknown | Observed code
---|---:|---:|---:|---:|---:
0 | 815 | 7377 | 8192 | 0 | 588
1 | 149 | 8043 | 8192 | 0 | 48
2 | 83 | 8109 | 8192 | 0 | 45
3 | 0 | 8192 | 8192 | 0 | 0
4 | 58 | 8134 | 8192 | 0 | 27
5 | 231 | 7961 | 8192 | 0 | 107
6 | 52 | 8140 | 8192 | 0 | 52
7 | 0 | 8192 | 8192 | 0 | 0
8 | 100 | 8092 | 8192 | 0 | 49
9 | 234 | 7958 | 8192 | 0 | 0
10 | 6198 | 1993 | 8191 | 1 | 654
11 | 1327 | 6865 | 8192 | 0 | 271
12 | 6735 | 1457 | 8192 | 0 | 1302
13 | 4258 | 3934 | 8192 | 0 | 443
14 | 7010 | 1172 | 8182 | 10 | 2760
15 | 4961 | 3231 | 8192 | 0 | 2914

[Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) byte-identical, internal map.validate OK. Saved [state](state.json), exported [current](../maps/current.json), verified [pass-001 map](../maps/pass-001.json) SHA-256 6e4f210277700c6dd0daecaa404a0fd607af7c89c742cade511f63e2993cc4df. [Generated source](../generated/pass-001/game.asm) reassembled to f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce. No incoming leads or previous classifications. [Toolkit findings](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json) record trace windows, gains, captures and snapshot branches including title world select, play and attack, World 5, World 8 boss, ghost, dialogue alternatives, rescue, sinking island, beach, credits and return. See [gameplay](gameplay.md). First World 8 shortcut left stale art at the top row. Follow with transition 05 to configure the boss. Reuse arena.sav or story.sav. Further broad repetition has little prospect for the four unresolved spans.

Residual physical offsets including header are $1476F ($875F under [10,11,14,15]), $1C011–$1C018 ($C001–$C008), $1C0EC ($C0DC) and $1C656 ($C646), last three fixed [*,*,14,15]. Investigate caller or embedded table structure before interpreting these. Do not infer a return from opcode alone. See [investigation](investigation.md).

## Round 1 commentary active

Input pass-001, no lead IDs consumed or produced in disassembly. Current-source verification pending.

## Round 1 commentary handoff, pass-001

Input and output classification unchanged at 99.99% (131077 / 131088 bytes classified, 11 unknown). No lead IDs consumed or issued. All 1,441 source regions reviewed, including the four gap notes. [Commentary scope](../commentary/progress.md), [assembly](../commentary/source/game.asm), [inventory](../commentary/review.json), [reading copy](../commentary/reading-after.asm) and [fresh byte-identical verification](../commentary/verification.json) for f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce. No remaining current-source ranges or new toolkit issues. [Redirect questions](../commentary/uncertainties.md) cover $1476F, $1C011–$1C018, $1C0EC and $1C656. Natural selector coverage, some graphics and sequence boundaries and exact power effects remain uncertain. Next phase redirect. Final editorial audit deferred.

## Round 1 redirect active

Input pass-001 with reviewed current source, no incoming leads. Investigate the four spans in commentary/uncertainties.md.

## Round 1 redirect handoff, pass-001

ROM classification: 99.99% (131077 / 131088 bytes classified, 11 unknown). Unchanged 32,211 code and 98,866 data. No incoming IDs. [R1-PAIR](leads.json) ready for independent disassembly review, eight proposed Static data bytes at $1C011–$1C018, none accepted in redirect. Shifted the record origin past the fetched hook and compared two independently copied sprite pairs. [Attempt, exact ledger and comparison](redirect/r1-pairs/review.md) document the remaining $1476F, $1C0EC and $1C656 single-byte ambiguities, branch and stacked-target review, selector bounds and prior gameplay coverage. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No classification, source, gameplay or toolkit changes.

## Round 2 disassembly active

Input pass-001, R1-PAIR awaiting independent review. Preserve pass-001 commentary for carry-forward.

## Round 2 disassembly, pass-002, incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Rounding conceals three gaps. The [internal map](state.json) has 32,211 code bytes and 98,874 data bytes including the 16-byte header. All 1,438 regions have evidence. Checked unique byte membership and exact equality of all prior regions against [pass-001](../maps/pass-001.json). Sampled execution unchanged at 4,539 instruction starts covering 9,260 bytes, including 5,651 from unmodified routes and 3,609 additional from edited scenarios.

8K bank | Code | Data | Classified | Unknown | Observed code
---|---:|---:|---:|---:|---:
0 | 815 | 7377 | 8192 | 0 | 588
1 | 149 | 8043 | 8192 | 0 | 48
2 | 83 | 8109 | 8192 | 0 | 45
3 | 0 | 8192 | 8192 | 0 | 0
4 | 58 | 8134 | 8192 | 0 | 27
5 | 231 | 7961 | 8192 | 0 | 107
6 | 52 | 8140 | 8192 | 0 | 52
7 | 0 | 8192 | 8192 | 0 | 0
8 | 100 | 8092 | 8192 | 0 | 49
9 | 234 | 7958 | 8192 | 0 | 0
10 | 6198 | 1993 | 8191 | 1 | 654
11 | 1327 | 6865 | 8192 | 0 | 271
12 | 6735 | 1457 | 8192 | 0 | 1302
13 | 4258 | 3934 | 8192 | 0 | 443
14 | 7010 | 1180 | 8190 | 2 | 2760
15 | 4961 | 3231 | 8192 | 0 | 2914

[R1-PAIR](leads.json) verified. [Independent review](r2/accept.py) added only region 1438, PlayerSpritePair, Static Data at physical $1C011–$1C018, CPU $C001–$C008 [*,*,14,15]. Reproduced the [redirect check](redirect/r1-pairs/check.py) exactly against [saved results](redirect/r1-pairs/results.txt). Verified both indexed copy loops from the ROM. $D17D uses X=8..1 from $D188+X to $03FF+X. $DAE6 uses Y=0..31 from $DBF6+Y to $0400+Y. The first two records of each therefore occupy the same sprite slots. The proposed pair has the same pose tiles as $C6F7, matching flags, equal row and X step 8. The second X accounts for $68 without an unexplained PLA before the self-initializing $C009. The [start trace](r1/start.obs) fetched the preceding RTS twice. [Arena](r1/arena.obs) and [late initialization](r1/lateinit.obs) each show two $D17D and sixteen $D17F fetches under [12,13,14,15] in edited runs. No known reader or reachability claim for the new pair. Reopen only for contrary entry evidence or new usage information.

Reused [gameplay](gameplay.md) and [scenarios](scenarios.json) including later worlds, corrected boss transition, ghost, both choices, rescue, credits and restart. No new gameplay or edits. The [three separate $60 cases](redirect/r1-pairs/review.md) have no supported alternate entry or repeated non-code pattern. At $1476F ($875F [10,11,14,15]) the opposite motion branches share the helper exit. At $1C0EC ($C0DC [*,*,14,15]) landing already returns or transfers onward. At $1C656 ($C646 [*,*,14,15]) the loss return immediately precedes a second possible return and tile changes enter at $C647. The accepted sprite pair demonstrates a data $60 beside RTS while sound slot 6 demonstrates a code $60 beside RTS. Neither adjacency suffices. Replaying movement or forcing an RTS does not distinguish a stub from a separator. No ready leads left. Carry the new pair into commentary and review remaining gaps in redirect if independent evidence for a return or alignment convention emerges.

map.validate passed, saved state and [current map](../maps/current.json) identical to [pass-002](../maps/pass-002.json), SHA-256 bd07e1feedbf961485f04068b7f7fb7f7d20095c9d71c3d10678656ac18238b6. [Generated assembly](../generated/pass-002/game.asm) passed [byte-identical verification](pass-002-verification.json) against f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary remains at pass-001 for the next phase.

## Round 2 commentary active

Input pass-002 after R1-PAIR. Preserve round 1, reconcile current source and review, then reverify.

## Round 2 commentary handoff, pass-002

ROM classification: 100.00% (131085 / 131088 bytes classified, 3 bytes unknown).

Rounding conceals $1476F, $1C0EC and $1C656. Maps unchanged, 32,211 code and 98,874 data. R1-PAIR already accepted in disassembly, incorporated in [source](../commentary/source/game.asm#L15397). No new lead IDs. Preserved [round 1](round-1/commentary/), reconciled all 1,441 regions and 1,648 unit records, corrected shared field aliases and branch explanations. [Scope](../commentary/progress.md), [inventory](../commentary/review.json), [byte-identical verification](../commentary/verification.json) against f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce and [refreshed reading copy](../commentary/reading-after.asm). No remaining readability ranges. [Redirect questions](../commentary/uncertainties.md) retain the three return or separator ambiguities. No new gameplay. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial audit deferred.

## Round 2 redirect active

Input pass-002, R1-PAIR verified and incorporated into commentary. No ready leads outstanding. Review residual three bytes under evidence policy.

## Round 2 redirect handoff, pass-002, incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified, 3 bytes unknown).

Rounded percentage. [Input checkpoint](../maps/pass-002.json), per-bank counts, 1,438 evidence-backed regions and 9,260 sampled execution bytes unchanged from round 2 disassembly. 32,211 code, 98,874 data. [Layout and rejection review](redirect/r2-layout/review.md) checks all one-byte islands and compares opposing movement tails and stack consumers. $1476F, $1C0EC and $1C656 each remain ambiguous between a return and separation. [Lead history](leads.json) unchanged except for this empty pass, zero bytes proposed or accepted. No new gameplay, classification or source edits. [Current source verification](../commentary/verification.json) retained. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Coordinator rejection review and final acceptance in progress

Pass-002 unchanged. Inspected [layout measurements](redirect/r2-layout/results.txt), [comparison script](redirect/r2-layout/check.py), [entry tests](redirect/r1-pairs/results.txt), [rejection review](redirect/r2-layout/review.md) and the actual source at all three gaps. At $875F the second boss limits restart patrol while first boss limits target a shared exit after both legs. The first boss exit pattern does not identify the extra byte between legs. At $C0DC the landing jump inherits the outer return and has no paired call/return template to establish a residual epilogue. At $C646 the timer path already returned and the pose transfer selects the following STA. The independently indexed sound return and the sprite Y coordinate following PlayerTaskHook show why adjacency cannot decide the double return. All three one-byte islands match RTS, yet even together their values and exit placement fit both a spare return and a separator. Neither an independent routine contract nor a data pattern distinguishes the alternatives. No live entry requirement imposed. No new discriminating test or ready lead remains. Accept terminal incomplete classification, subject to final editorial and verification checks.

## Terminal handoff — round 2, pass-002, classification incomplete

ROM classification: 100.00% (131085 / 131088 bytes classified; 3 bytes unknown).

Percentage rounded. 32,211 code and 98,874 data bytes including header. All 1,438 mapped regions have evidence. Sampled execution accounts for 9,260 bytes including edited routes. [Scenarios](scenarios.json) distinguish the ordinary inputs from assisted progression. See the round 2 disassembly table for bank totals. No ready IDs after [R1-PAIR](leads.json) and [rejection review](redirect/r2-layout/review.md). Retain $1476F, $1C0EC and $1C656 as unknown pending new evidence.

Internal and portable map validation passed. [Checkpoint verification](pass-002-verification.json) and [current assembly verification](../commentary/verification.json) are byte-identical. [Final editorial audit](../commentary/audit.json) passed with 1,441 regions and 1,648 units. [Review handoff](../commentary/progress.md), [reading copy](../commentary/reading-after.asm) and [open questions](../commentary/uncertainties.md) reflect the final source. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) retain both redirect plans and reviews and earlier handoffs. Only duplicate prior instruction files are omitted. No archive, cleanup or publication performed.

## Round 3 disassembly handoff, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Complete under the user-authorized batch exception. The [saved state](state.json) and [current map](../maps/current.json) initially matched [pass-002](../maps/pass-002.json) exactly. Physical byte accounting in each found only `[[83823,1],[114924,1],[116310,1]]` (decimal offset and length including header). The user waived structural proof for those three bytes only. Each received an unlabeled generic Data region via map.annotate with Manual provenance and zero confidence in its role. Meaning unknown. The [prior review](redirect/r2-layout/review.md) could not distinguish spare RTS instructions from separators.

Region | Physical inclusive | CPU and effective banks | Prior ambiguity
---|---|---|---
1439 | $1476F–$1476F | $875F [10,11,14,15] | Opposing movement paths already share a helper exit.
1440 | $1C0EC–$1C0EC | $C0DC [*,*,14,15] | Landing already transfers control or returns.
1441 | $1C656–$1C656 | $C646 [*,*,14,15] | Loss path already returns and tile changes enter at $C647.

All 1,438 prior regions remain identical, covering 131,085 structurally supported bytes (32,211 code and 98,874 data). Three Manual fallback bytes bring data to 98,877 including header, images and text. All 1,441 regions have evidence or an explicit exception rationale. Each physical byte belongs to exactly one region. The fallback column is included in data.

8 KiB bank | Code | Data | Manual fallback | Classified | Unknown
---|---:|---:|---:|---:|---:
Header | 0 | 16 | 0 | 16 | 0
0 | 815 | 7377 | 0 | 8192 | 0
1 | 149 | 8043 | 0 | 8192 | 0
2 | 83 | 8109 | 0 | 8192 | 0
3 | 0 | 8192 | 0 | 8192 | 0
4 | 58 | 8134 | 0 | 8192 | 0
5 | 231 | 7961 | 0 | 8192 | 0
6 | 52 | 8140 | 0 | 8192 | 0
7 | 0 | 8192 | 0 | 8192 | 0
8 | 100 | 8092 | 0 | 8192 | 0
9 | 234 | 7958 | 0 | 8192 | 0
10 | 6198 | 1994 | 1 | 8192 | 0
11 | 1327 | 6865 | 0 | 8192 | 0
12 | 6735 | 1457 | 0 | 8192 | 0
13 | 4258 | 3934 | 0 | 8192 | 0
14 | 7010 | 1182 | 2 | 8192 | 0
15 | 4961 | 3231 | 0 | 8192 | 0

No new research, gameplay or lead attempts. [R1-PAIR](leads.json) remains verified, with no ready IDs. [Sampled execution](scenarios.json) remains 4,539 starts and 9,260 bytes including 3,609 additional assisted bytes. No execution or reachability inferred from the exception.

Internal and portable map validation passed. State, export and [pass-003](../maps/pass-003.json) match exactly. [Fresh rebuild](pass-003-verification.json) returned ok=true and byte_identical=true for unchanged ROM SHA-256 `f74dc7470d4090b40707dc40d353a89f5162c0001e4342694ad5d194bd836fce`. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers. Next phase is commentary for pass-003, retaining the uncertainty at each fallback.

## Round 3 commentary handoff, pass-003

[Reconciliation and editorial review](../commentary/progress.md) complete for 1,441 regions and 1,648 units, with no deferred ranges. Preserved [pass-002 commentary](round-2/commentary/) and all valid review credit. Only $1476F, $1C0EC and $1C656 gained updated boundary notes for the user-authorized Manual Data exception. [Their meanings remain unknown](../commentary/uncertainties.md). No new research or leads.

[Fresh verification](../commentary/verification.json) matched all 131,088 bytes. [Reading copy](../commentary/reading-after.asm) refreshed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers. Coordinator to run strict audit after redirect closure.

## Round 3 redirect closure, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified, 0 bytes unknown).

[Pass-003](../maps/pass-003.json), current map and saved state match exactly. Confirmed contiguous coverage without overlap and all 1,438 prior regions unchanged. Only the user-authorized Manual Data bytes at $1476F, $1C0EC and $1C656 close the prior gaps. Their meanings remain unknown. The [layout measurements](redirect/r2-layout/results.txt#L289) and [rejection review](redirect/r2-layout/review.md) still allow either spare returns or separators after completed paths. The exception establishes no execution or reachability.

Confirmed the [commentary handoff](../commentary/progress.md) covers 1,441 regions and 1,648 units. Current ROM and source hashes match the [byte-identical verification](../commentary/verification.json). [R1-PAIR](leads.json) remains verified. No added, updated or ready leads, no experiments and zero bytes proposed or accepted in redirect. [Toolkit report](toolkit-issues.md) — no toolkit issues found. No blockers. Ready for coordinator strict audit.

## Terminal handoff — round 3, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Complete under the user-authorized exception. Structural evidence covers 32,211 code and 98,874 data bytes. The remaining three bytes at decimal physical ranges `[[83823,1],[114924,1],[116310,1]]` are Manual Data only by authorization. The spare return versus separator question remains open for each. See [retained conclusions](investigation.md) and [boundary notes](../commentary/uncertainties.md). Sampled execution remains 9,260 bytes. No ready [leads](leads.json) or blockers.

The configured binary validated both [state](state.json) and [portable map](../maps/current.json). Both match [pass-003](../maps/pass-003.json), SHA-256 `4a1cb2291b1ea7ceff7b553e5e66ea11720f3b93abe1036ac0b80c6317e1f079`. [Generated checkpoint](pass-003-verification.json) and [commented assembly](../commentary/verification.json) rebuilt byte-identically against the original. The [strict editorial audit](../commentary/audit.json) passed for 1,441 regions and 1,648 units. Independently matched the inventory and evidence to the frozen map, continuous code coverage to reviewed units and [reading copy](../commentary/reading-after.asm) to the current source. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the exception, game profile and nine additional final documents. Checked all 24 Markdown files against scripts/archive.py. Only six identical copies of instructions from prior rounds are marked for omission. The [US cartridge record](https://nescartdb.com/profile/view/1090/rainbow-islands), [US manual](https://www.world-of-nintendo.com/manuals/nes/rainbow_islands.shtml) and [gameplay notes](gameplay.md) support the profile. Ready for archive. No archive, cleanup or publication performed.
