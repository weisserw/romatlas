# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active
Input initialized workspace 38c3d949…ca24, no prior checkpoint, no incoming leads. Baseline pending.

## Round 1 · pass-001 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural pass complete. Commentary and editorial review pending. No incoming redirect leads and no failed leads to reopen. The union of ordered nonoverlapping internal regions spans [0,262160). All 496 carry structural evidence, 172 have labels. 23,168 code bytes (10,426 instructions), 238,992 non-code bytes including the header and CHR. 7,310 distinct sampled opcode starts cover 16,362 code bytes including operands. Of those bytes, 14,511 have natural observations and 1,851 were observed only after RAM edits. The remaining 6,806 code bytes are static. No raw fallback counted.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical against 38c3d949c70b20f1d24ab6e7e1e5775e64a12aa6c1a8efe23acad5414aa5ca24. Internal validate, save and export succeeded, followed by stock validate, generate and verify. [Checkpoint map](../maps/pass-001.json) SHA-256 c48552e1f706306488a2befb7cdbd1a197a53eb07f7381cd1c68f461999d565e. [Source](../generated/pass-001/game.asm) has no generation diagnostics. [Scenarios](scenarios.json) and [game notes](gameplay.md) record natural driving and edited progression through midgame, the last rally, weapon use, summary, victory and game over. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|Physical 8 KiB unit|Code|Non-code|Classified|Unknown|Sampled code bytes|
|---|---:|---:|---:|---:|---:|
|iNES|0|16|16|0|0|
|PRG 0|0|8192|8192|0|0|
|PRG 1|1217|6975|8192|0|327|
|PRG 2|0|8192|8192|0|0|
|PRG 3|1779|6413|8192|0|1779|
|PRG 4|0|8192|8192|0|0|
|PRG 5|0|8192|8192|0|0|
|PRG 6|92|8100|8192|0|0|
|PRG 7|0|8192|8192|0|0|
|PRG 8|2560|5632|8192|0|1490|
|PRG 9|0|8192|8192|0|0|
|PRG 10|0|8192|8192|0|0|
|PRG 11|621|7571|8192|0|432|
|PRG 12|1490|6702|8192|0|1055|
|PRG 13|6769|1423|8192|0|6763|
|PRG 14|3917|4275|8192|0|2524|
|PRG 15|4723|3469|8192|0|1992|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|

See [investigation evidence](investigation.md) for the dispatch sites, data checks and sample routine caveat. The latter physically switches out its own pair, so through-call execution is unresolved. Proceed to full commentary. No unknown ranges remain for a structural redirect.

## Round 1 · commentary active
Input pass-001 verified, no incoming lead IDs. No structural gaps reported. Full readability pending.

## Round 1 · commentary handoff

Pass-001 baseline unchanged. [Commentary progress](../commentary/progress.md) records 496/496 reviewed regions and 375 units across all 262,160 bytes. [Verification](../commentary/verification.json) was byte-identical and the [reading copy](../commentary/reading-after.asm) was refreshed. Source distinguishes collision tests in pair six from projection in fixed ROM and documents the actual menu and alternate nametable uses. Remaining [questions](../commentary/uncertainties.md) concern sample-bank continuity, artwork, late selectors and register use. No new structural lead or pending source range. Ready for redirect review. Editorial audit reserved for acceptance.

## Round 1 · redirect active
Input pass-001 with verified round 1 commentary. No incoming lead IDs. Check structural consistency and outstanding questions.

Round 1 redirect concluded on unchanged pass-001. [r01-contracts](redirect/r01-contracts/handoff.md) checked the full complement, dispatch targets and table bounds. Produced r01-events, r01-screens, r01-sprites and r01-DAC for independent review.

## Round 2 · disassembly active
Input pass-001, reviewed commentary preserved. Consume all four r01-contracts leads together. No baseline rerun.

## Round 2 · pass-002 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural pass complete. Input pass-001. Four [redirect leads](leads.json) verified as Static refinements to established data. No new bytes, code changes or reachability claims. Checked [redirect results](redirect/r01-contracts/handoff.md) against the instruction consumers and repeated [structure checks](redirect/r01-contracts/check.py). [Independent checks and annotation script](r2map.py) applies once on pass-001. Pair p denotes [2p,2p+1,14,15].

* **r01-events** Reading forward through two zero records from each base gives 23, 18 and 13 streams for pairs 1, 2 and 5. Each ends at the next start or pool boundary. Command 15 advances twice by five via $F53D and $F327. EventBanks now spans [128407,128461), ending at the first of 22 rows of 13 bytes selected via $F6DB/$F6F1. Slots 51–53 have no matching road entries. RouteChoices triple 50 is all $FF followed by a zero triple.
* **r01-screens** $FCDA selects pair 0 for four pages from $9010 to PPU $2000. The $CF56 path through $BDCC copies four from $9C40 to $2400. Mark [4128,5152) and [7248,8272) Image. The four $BDC0 words exclude [7232,7248), retained as palette-like Data.
* **r01-sprites** In pair 4 the two pose loads set frame and shape set. All 96 pairs select non-null slots 0–3 of sets 16–27. Twenty directories with size lists and 338 terminated piece lists exactly partition [72404,81563). Null slots 4–8 in sets 16–27 and 9–18 in set 29 have no corresponding extra sizes. ExpandSprite indexes sizes directly by frame.
* **r01-DAC** Pair 3 [49260,49410) split into counts, apparent selectors, sources and delays at 49310, 49335 and 49385. Simulating DEC/BPL for all 25 counts gives exactly the word count. Adjusted source spacing minus count is 1 in 22 cases, -5999 at 16 and +6001 at 17. Pair switches replace the post-call bytes at $8005/$805B with offsets 81941 and 107. Reader of the apparent selectors and actual playback backing remain unresolved.

Restored, annotated, validated, saved and exported the internal map. Stock validate, generation and [verification](pass-002-verification.json) passed. [Checkpoint](../maps/pass-002.json), state and current all hash to 487bb2e546afab6c24c7c7d79448d7737d65d1ba71a5b7d000ab71b4183ae7b9. [Assembly](../generated/pass-002/game.asm) rebuilt byte-identically against the original 38c3d949…ca24. All 500 sorted regions abut from 0 to 262160 with evidence, 176 labels, 23168 code and 238992 non-code bytes. No raw gaps. [Prior scenarios](scenarios.json) cover driving, weapons, middle and final rallies, victory and game over. No distinct boss or credits path established. No replay or new patches needed for these structural questions. Sampled coverage unchanged at 7310 starts spanning 16362 bytes, including 1851 bytes seen only after edits. New selector or consumer evidence would be needed to extend the use claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Scratch 496 KiB with 21 GiB free.

|Physical 8 KiB unit|Code|Non-code|Classified|Unknown|Sampled code bytes|
|---|---:|---:|---:|---:|---:|
|iNES|0|16|16|0|0|
|PRG 0|0|8192|8192|0|0|
|PRG 1|1217|6975|8192|0|327|
|PRG 2|0|8192|8192|0|0|
|PRG 3|1779|6413|8192|0|1779|
|PRG 4|0|8192|8192|0|0|
|PRG 5|0|8192|8192|0|0|
|PRG 6|92|8100|8192|0|0|
|PRG 7|0|8192|8192|0|0|
|PRG 8|2560|5632|8192|0|1490|
|PRG 9|0|8192|8192|0|0|
|PRG 10|0|8192|8192|0|0|
|PRG 11|621|7571|8192|0|432|
|PRG 12|1490|6702|8192|0|1055|
|PRG 13|6769|1423|8192|0|6763|
|PRG 14|3917|4275|8192|0|2524|
|PRG 15|4723|3469|8192|0|1992|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|

Next phase is full commentary review on pass-002, including the four revised layouts. The prior commentary remains intact. Editorial audit pending.

## Round 2 · commentary active
Input pass-002, four accepted r01 leads. Preserve pass-001 commentary under analysis/round-1 and reconcile affected reviews.

## Round 2 · commentary complete

[Handoff](../commentary/progress.md) on pass-002, [prior tree](round-1/commentary/), [current source](../commentary/source/game.asm) SHA-256 6df0677590f00e360ecc29b8bf8b1df82164f44c95350b2e3811bcba71442be1. Reconciled all four accepted leads, ranking and fade paths, and checked all 500 regions with 455 reviewed units. No deferred ranges or new structural leads. [Uncertainties](../commentary/uncertainties.md) include DAC backing and extra event selection. [Verification](../commentary/verification.json) byte-identical, reading copy refreshed and checked. No changes to state, scenarios or classification. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Ready for redirect. Editorial audit remains pending.

## Round 2 · redirect active
Input pass-002 verified with 500 current reviews. Check revised interpretations, no remaining ready leads from round 1.

## Round 2 · redirect complete

[Attempt r02-readers](redirect/r02-readers/handoff.md) on pass-002 487bb2e5. Matched 500 reviews and 262160 bytes, zero unknown, zero newly proposed or accepted. All four prior leads remain verified. No ready lead. Compared dense dimensions with measured piece bounds, checked timed scripts and projection inputs, traced four late pointers into fade code, tested audio masks and sample crossing limits. New details for editorial review in the handoff. [Scenarios](scenarios.json) cover the ending. No new toolkit issue. Final editorial audit and verification pending.

## Round 2 · final acceptance active
Input pass-002 with r02-readers editorial findings. No new structural leads.

## Round 2 · editorial acceptance complete

[Findings](../commentary/editorial-audit.md) and [official audit](../commentary/audit.json) on pass-002. Source SHA-256 a87cb8af8764bfea60dbfca282a44fe475faa5ea816a55c7379da8db0dcc0118. All 500 regions and 722 records reviewed, 480 distinct units. Named animation and projection subdivisions, qualified raw sprite dimensions and audio limits, corrected ending cue cursor interpretation. Rebuild byte-identical. Refreshed and checked reading copy and every unit link. No pending ranges. State and map match frozen inputs. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Terminal handoff · round 2 · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural and editorial acceptance complete. Independently checked contiguous, evidence-bearing regions against the review scaffold, 23,168 code and 238,992 non-code bytes. Observed coverage remains 16,362 code bytes including 1,851 seen only with RAM edits. [Scenarios](scenarios.json) include 11 visits and the documented absence of a separate boss or credits route. [Lead history](leads.json) closes r01-events, r01-screens, r01-sprites and r01-DAC as verified. [Final redirect](redirect/r02-readers/handoff.md) left no ready lead. See [uncertainties](../commentary/uncertainties.md) for sample backing, event selection and other interpretation limits.

Both configured store and map validators returned ok. [Checkpoint](pass-002-verification.json), current map, internal state and both frozen commentary inputs agree on map SHA-256 487bb2e546afab6c24c7c7d79448d7737d65d1ba71a5b7d000ab71b4183ae7b9. [Final audit](../commentary/audit.json) and [verification](../commentary/verification.json) confirm the byte-identical rebuild. [Reading copy](../commentary/reading-after.asm) and all 722 unit links checked. No toolkit issues found. [Archive options](../archive-options.json) account for all 19 Markdown files, retaining both redirect plans and handoffs plus prior commentary conclusions. Only three superseded instruction copies are explicitly omitted. No archive or publication performed.
