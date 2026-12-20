# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly, in progress
Inspected mapper 2, verified byte-identical [baseline](../generated/baseline) (map SHA256 23a848109b46c0a1057a7f0533203b550d69b920f0fe99f98420ef6151083ebe). Initial state empty. Investigating stage select in Ikari Warriors.

## Round 1 disassembly handoff, incomplete

ROM classification: 99.99% (131077 / 131088 bytes classified; 11 bytes unknown).

|Physical 8 KiB bank|Code|Data including images and text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|62|8130|0|
|5|0|8192|0|
|6|0|8192|0|
|7|0|8192|0|
|8|7808|384|0|
|9|7679|504|9|
|10|0|8192|0|
|11|0|8192|0|
|12|440|7752|0|
|13|0|8192|0|
|14|6035|2156|1|
|15|6916|1275|1|
|Total|28940|102137|11|

[pass-001 verification](pass-001-verification.json) passed internal validation, portable validation and byte-identical assembly rebuild. [Checkpoint](../maps/pass-001.json) SHA256 fb8b2010596ae292d41d07a11c05366a7719fc13d30508c741652a88579efabc, [assembly](../generated/pass-001/game.asm). [Internal state](state.json) and [current map](../maps/current.json) saved. All 492 annotations have evidence. Commentary and full editorial review pending. [Toolkit report](toolkit-issues.md), no toolkit issues found.

[Reproducible scenarios](scenarios.json) and [gameplay notes](gameplay.md) document unedited Area 1, artificial Areas 2 to 4, fortress, bonus and ending nametable. Accepted aggregate coverage spans 3103 ROM instructions (6342 bytes), including 2144 (4413 bytes) on the unmodified combat route. Repeated routes overlap. Static code adds 22598 bytes. [Context and control-flow analysis](p1/cfg.py), [region evidence](p1/build.py), [validation and residuals](p1/build.log). No incoming leads in leads.json.

Physical unknowns, hex inclusive, are 1284C, 128CE, 12A7B, 12EC7, 1353D, 13632–13635, 1C8D8 and 1ECB4. Investigate recurring jumps with trailing RTS and possible shared or redundant return sites in redirect. No claim of dead code. Further stage repetition unlikely to resolve these isolated boundaries.

## Round 1 commentary in progress

Input pass-001, no incoming leads. Review all classified source and preserve the eleven unknown bytes.

## Round 1 commentary handoff

All 500 scaffold entries reviewed for current-source readability. [Commentary progress](../commentary/progress.md), [local reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [redirect questions](../commentary/uncertainties.md). Fresh byte-identical rebuild and refreshed reading copy passed. The 11 unknown bytes listed above remain unchanged, with no classification changes. Editorial audit pending. No toolkit issues found.

## Round 1 redirect in progress

Input pass-001 with reviewed commentary, no pending lead IDs. Assess eight residual intervals.

## Round 1 redirect handoff

[Attempt r1-tail](redirect/r1-tail/handoff.md) on pass-001, no map changes. Structural comparison with anchored exits yielded [ready leads](leads.json) init-tail, arc-jump and arc-return for independent disassembly review (4 + 3 + 2 proposed, zero accepted). Fixed C8C8 and ECA4 remain ambiguous. All 11 original unknowns remain in state. Per-bank counts and verification unchanged. [Gameplay checklist](scenarios.json) expanded with artificial vehicle and ending display visits. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 disassembly in progress

Input pass-001, review init-tail, arc-jump, arc-return from r1-tail.

## Round 2 disassembly handoff, incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

|Physical 8 KiB bank|Code|Data including images and text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|0|0|8192|0|
|1|0|8192|0|
|2|0|8192|0|
|3|0|8192|0|
|4|62|8130|0|
|5|0|8192|0|
|6|0|8192|0|
|7|0|8192|0|
|8|7808|384|0|
|9|7688|504|0|
|10|0|8192|0|
|11|0|8192|0|
|12|440|7752|0|
|13|0|8192|0|
|14|6035|2156|1|
|15|6916|1275|1|
|Total|28949|102137|2|

[Independent check](p2/check.py), [decoded paths](p2/check.log), [annotations](p2/apply.py), [validation and counts](p2/apply.log). All three [leads](leads.json) verified as Static code in PRG 9 [8,9,14,15]. Physical hex inclusive. init-tail adds four RTS at 1284C, 128CE, 12A7B and 12EC7 matching the fort exit. arc-jump adds the retirement JMP at 13632–13634 matching 1353A. arc-return adds two RTS at 1353D and 13635 matching three intervening or adjacent projectile exit layouts. No entry assumed. Retry only on contrary evidence.

[State](state.json) preserves all 492 previous annotations. All 499 regions have evidence. [Current export](../maps/current.json) matches [pass-002](../maps/pass-002.json), SHA256 df74e86af822d5339346e92fe5edb29db5dc9f1696e944113ee6aa2881bc6fdc. Internal and portable validation succeeded and [assembly](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md), no toolkit issues found.

Reused [scenarios](scenarios.json) including Area 1 combat, edited later areas, fortress, tank and ending. No new executions. Map retains 6342 Observed bytes, 22607 Static code bytes. Replaying these routes would not resolve the two fixed singleton gaps 1C8D8 and 1ECB4. Refresh commentary for pass-002, including former raw gap comments, then assess fixed bytes in redirect. Editorial review pending.

## Round 2 commentary in progress

Input pass-002, carry pass-001 review and assess nine added bytes and dependencies.

## Round 2 commentary handoff

Pass-002, [review and carry](../commentary/progress.md), [verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. All 501 entries covered including seven new Static exits. No new executions or map edits. [Residuals](../commentary/uncertainties.md) 1C8D8 and 1ECB4 remain unknown for redirect. Editorial audit pending. No toolkit issues found, see [report](toolkit-issues.md).

## Round 2 redirect in progress

Input pass-002 with refreshed commentary, all prior leads verified. Review the remaining fixed-bank sites.

## Round 2 redirect handoff

Pass-002 [r2-fixed](redirect/r2-fixed/handoff.md) compared fixed table transitions, branch exits, split constants and stack producers. Prior nine bytes accepted. No new proposals. Only 1C8D8 and 1ECB4 remain ambiguous. [Lead pass](leads.json) recorded, no ready IDs. Incomplete pending coordinator rejection review.

## Round 2 coordinator rejection review and editorial acceptance pending

I accept the [fixed-bank review](redirect/r2-fixed/handoff.md) after checking the [instruction and boundary scan](redirect/r2-fixed/check.log), [literal search](redirect/r1-tail/test.log), [working branch targets](p2/check.log) and pass-002 commentary. At C8C8 the index reaches at most 15, and both muzzle offset layouts at F851 and F8EE end directly at code after their arrays. The return before each array is already accounted for. At ECA4 the BEQ lands one byte earlier, just as F236 alone takes the corresponding audio branch. The adjacent base reads start one byte later. Neither comparison explains an additional exit like the linked bank 9 layouts. The two standalone 60 values are on opposite sides of different data structures, with no common filler run or discriminating consumer. Excluding those particular indexed reads does not prove code. No positive evidence distinguishes spare data from retained returns, and no revised test with a concrete discriminator remains. No ready leads. Proceed to editorial acceptance of pass-002 with two explained unknowns.

## Terminal handoff, round 2, incomplete ROM classification

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Rounding hides the unresolved physical bytes 0x1C8D8 and 0x1ECB4. The [rejection review](redirect/r2-fixed/handoff.md) and coordinator decision above conclude this workflow. All three [leads](leads.json) were verified, none remain ready. Reopen only with a discriminating comparison, address producer or other new evidence or corrected premise. The [gameplay record](gameplay.md) distinguishes edited runs, including the visible ending, from unmodified play.

[Pass-002](../maps/pass-002.json) is final. 28,949 code bytes include 6,342 Observed and 22,607 Static. Data totals 102,137. Internal and portable validation passed again. [Checkpoint verification](pass-002-verification.json) and the [editorially reviewed source](../commentary/source/game.asm) both rebuilt byte-identically. [Final audit](../commentary/audit.json) and [editorial findings](../commentary/editorial-audit.md) cover all 501 entries and 822 unit pieces. Verified contiguous review coverage, source hash, refreshed [reading copy](../commentary/reading-after.asm), frozen map and state against current files. [Verification](../commentary/verification.json) matches the input hash. [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) retain the [release notes](release.md), both redirect plans and handoffs, and prior commentary progress and uncertainties. The only explicit omissions are three identical copies of generated instructions. The seven additions and three omissions cover all extra Markdown under the toolkit selection rules. No archive, publication or cleanup performed.

## Round 3 disassembly handoff, pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes two user-authorized exceptions. Independent structural evidence still covers 131086 bytes. Before editing, [pass-002](../maps/pass-002.json), state and current export matched exactly. Independent interval checks found only [[116952,1],[126132,1]] unknown including the header in physical addressing. Solely by explicit user batch authorization, map.annotate assigned unlabeled generic Data with Manual provenance and confidence 0 to 0x1C8D8 (ID 500, CPU $C8C8) and 0x1ECB4 (ID 501, CPU $ECA4), fixed [null,null,14,15]. Meaning unknown. [Prior rejection](redirect/r2-fixed/handoff.md) stands. The pairs end at $C8C7 and the map row loop exit at $ECA3 precedes words at $ECA5. Neither gap distinguishes spare data from a retained RTS. No new execution or reachability inference. Reused [gameplay](scenarios.json) and all three verified [leads](leads.json), none ready.

28,949 code (6,342 Observed and 22,607 Static), 102,139 data including the 16-byte header and two Manual exceptions. Zero unknown in every bank. PRG code/data counts are 0/8192 each in 0–3, 5–7, 10–11 and 13, 62/8130 in 4, 7808/384 in 8, 7688/504 in 9, 440/7752 in 12, 6035/2157 in 14 and 6916/1276 in 15.

All 499 earlier regions preserved. Internal and portable validation passed. [State](state.json), [export](../maps/current.json) and [pass-003](../maps/pass-003.json) share SHA256 fdd403a13af302c5db1769775ffd1f91d02aa778dd103a9ace3e71de667aa771. [Checkpoint rebuild](pass-003-verification.json) byte-identical to unchanged input. Refresh commentary and editorial review for the two exceptions. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 3 commentary handoff

[Readability and editorial review](../commentary/editorial-audit.md) complete across all 501 regions and 822 unit pieces. [Round 2](round-2/commentary/) preserved. Updated only the two Manual boundary notes in source. Both roles remain unresolved. No deferred ranges or new leads. [Fresh rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Strict audit reserved for coordinator after redirect closure.

## Round 3 redirect closure

[Pass-003 closure](redirect/r3-closure/handoff.md) verified contiguous coverage of 131088 bytes. Two user-authorized Manual Data exceptions at 0x1C8D8 and 0x1ECB4 remain structurally ambiguous. Reused the accepted round 2 review and prior gameplay. [Empty pass](leads.json) recorded with three verified leads and none ready. Coordinator audit pending.

## Round 3 terminal handoff under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [pass-003 map](../maps/current.json) includes 131086 bytes supported by structural evidence and two [Manual Data exceptions](manual-fallback.md) at decimal [[116952,1],[126132,1]]. Both meanings remain unknown. User authorization resolves how to represent the bytes. The [prior rejection](redirect/r2-fixed/handoff.md) still applies to the code versus data question. The [final redirect](redirect/r3-closure/handoff.md) left pass-003 unchanged. No new or pending [leads](leads.json).

The configured binary validated the [internal state](state.json) and portable export. Both the [checkpoint](pass-003-verification.json) and the [reviewed assembly](../commentary/source/game.asm) rebuilt byte-identically to input SHA256 927888561317230c2fc0d92ada8fa0409ce0c050c4aba4346ed7b0ea4cb9812e. The [strict audit](../commentary/audit.json) passed after redirect. Independently checked the map against the frozen inputs and all 501 reviewed regions, with 822 contiguous unit pieces covering the complete file. [Editorial review](../commentary/editorial-audit.md), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [remaining uncertainties](../commentary/uncertainties.md) are current. [Toolkit report](toolkit-issues.md), no toolkit issues found.

Checked scripts/archive.py selection rules. [Archive options](../archive-options.json) retain the fallback, closure, earlier handoffs, reviews and [release notes](release.md). All 18 additional Markdown files are accounted for. Twelve are selected and the six omitted instruction copies match their current counterparts byte for byte. Preserved the NES game profile. No archive, publication or cleanup performed.
