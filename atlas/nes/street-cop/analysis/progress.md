# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress
Input initialized workspace, no checkpoint or incoming leads. Coordinator confirmed no previous baseline or phase handoff.

Inspection and sole baseline completed. Mapper 1, no trainer, 16 × 8 KiB PRG + 128 KiB CHR. Verified maps/baseline.json (SHA256 c23f8c88c3a5a382003d6c72d354179a7dc782fb595f59a4842840c5b9747db8) generated/baseline byte-identical. No annotations yet. Title Street Cop, zero-based stage $99 via $E1E1/$E2AA, clear bit $98.3 via $E246. See d1/ for selected frames and trace aggregates. Static review running.


### D1 structural checkpoint pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Internal](state.json), [export](../maps/current.json), [verified map](../maps/pass-001.json), [report](pass-001-verification.json), [source](../generated/pass-001/game.asm). Internal validation and stock map validation OK. Generated assembly rebuilt byte-identical. SHA256 of map 486215ac82e7eefe7bf1076d5919edb568d62ea1d671296c4166720c27d27a23. Input and rebuilt ROM SHA256 48ef2f7e9aff594ac51467251381fd8a6c6aa182c06a56f6d0556fd79865575e. No incoming leads, none attempted. Structural classification complete for this pass, subject to independent review. Commentary and editorial gates remain.

|8 KiB physical bank|Code|Other classified|Observed within code|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|2000|6192|1084|0|
|PRG 1|8|8184|0|0|
|PRG 2|27|8165|6|0|
|PRG 3|2733|5459|468|0|
|PRG 4|9|8183|0|0|
|PRG 5|134|8058|0|0|
|PRG 6|9|8183|0|0|
|PRG 7|266|7926|0|0|
|PRG 8|9|8183|0|0|
|PRG 9|189|8003|0|0|
|PRG 10|9|8183|0|0|
|PRG 11|272|7920|0|0|
|PRG 12|0|8192|0|0|
|PRG 13|1617|6575|241|0|
|PRG 14|7749|443|902|0|
|PRG 15|6939|1253|3054|0|
|CHR 0|0|8192|0|0|
|CHR 1|0|8192|0|0|
|CHR 2|0|8192|0|0|
|CHR 3|0|8192|0|0|
|CHR 4|0|8192|0|0|
|CHR 5|0|8192|0|0|
|CHR 6|0|8192|0|0|
|CHR 7|0|8192|0|0|
|CHR 8|0|8192|0|0|
|CHR 9|0|8192|0|0|
|CHR 10|0|8192|0|0|
|CHR 11|0|8192|0|0|
|CHR 12|0|8192|0|0|
|CHR 13|0|8192|0|0|
|CHR 14|0|8192|0|0|
|CHR 15|0|8192|0|0|
|Total|21970|240190|5755|0|

710 of 710 regions have structural evidence. 77 initial labels. 2754 distinct physical instruction starts, 5755 bytes fetched including operands in selected windows. Remaining 16215 code bytes Static. Other classified includes iNES header, PRG constants and padding, and CHR. No gaps. [Scenarios](scenarios.json) contain exact routes, edits, captured frame links and incremental coverage. [Gameplay](gameplay.md) records version and controls. [Toolkit report](toolkit-issues.md) NES-001 missing Power Pad support, no bugs or blockers. See [investigation](investigation.md) for structural review and uncertainty.

D1 handoff to commentary. Street Cop reached Stage 1 by controller, Stages 4 and 6 via $99, game over and final arrest via $98, parade and SEE YOU AGAIN with restart. Static closure relied on fixed slots, independent bank-entry contracts, task and audio dispatch, stream and tile patterns and verified footer checksums. [Detailed rationale](investigation.md#d1-decision-record). Review the copied reset templates, static helper boundaries and indexed data while covering all source. No structural residual or pending gameplay lead.

## Round 1 — commentary in progress
Input pass-001. Coordinator confirmed coverage by union of evidenced regions, verified report and map equality. Percentage reported before commentary. No incoming redirect leads.

C1 complete against unchanged pass-001. [Handoff](../commentary/progress.md), [verification](../commentary/verification.json). Source digests match the byte-identical report. No leads consumed or proposed. Coordinator traced stacked sound targets and duration branches, serial mat remap and packed video runs through fill, stepping and pointer carry. Checked corrected steering and default type flags in reading-after.asm. All 710 regions covered, no deferred ranges. Final audit pending.

## Round 1 — redirect in progress
Input pass-001 and C1. Zero unknown bytes, no prior redirect attempts. Review classification and connected questions against evidence before acceptance.

### R1 redirect handoff

[Review](redirect/r1/review.md), [checks](redirect/r1/results.txt), [lead ledger](leads.json). Input pass-001 and C1, map SHA256 486215ac82e7eefe7bf1076d5919edb568d62ea1d671296c4166720c27d27a23. Internal evidence partition unchanged at 262160/262160, 710 regions, unknown complement [], 5755 observed and 16215 static code bytes. D1 bank counts and verified source references above unchanged. No incoming, added, updated or ready leads. Zero proposed and zero newly accepted bytes. Static flow, templates, sound boundary, stage layouts and ending records support current structure. [Scenarios](scenarios.json) include terminal routes. Natural mat controls remain unverified. [Toolkit report](toolkit-issues.md) retains one missing feature NES-001, no bugs or structural blocker. No new findings about toolkit behavior. Return to coordinator for editorial audit and final verification.

## Round 1 terminal handoff — whole-ROM classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](../maps/pass-001.json). Configured store and map validation both passed again. Internal, exported, checkpoint and frozen map/state SHA256 all match the D1 digest. [R1](redirect/r1/review.md) found no structural corrections and [no ready leads](leads.json). No additional round indicated. No terminal-incomplete decision needed.

[Commentary](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [editorial findings](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [fresh verification](../commentary/verification.json) complete. 710 reviewed regions, 1339 unit entries, 1131 distinct unit intervals. Source rebuilt byte-identically. Execution evidence remains 5755 of 21970 code bytes. See [scenarios](scenarios.json) for patched visits, [uncertainties](../commentary/uncertainties.md) and [NES-001](toolkit-issues.md) for limits. One missing feature, no bugs or blockers. No natural Power Pad playthrough claimed.

[Archive options](../archive-options.json) preserve both R1 documents alongside standard selections. No additional disposable Markdown. Game profile sources recorded in [gameplay](gameplay.md). No archive, publication, toolkit changes or cleanup performed.
