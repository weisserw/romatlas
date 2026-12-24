# Disassembly progress

Two rounds completed. See the [terminal handoff](#terminal-handoff) for current status.

## Round 1 — disassembly active

Input is the initialized workspace, no checkpoint or prior leads. Baseline pending.

## Round 1 disassembly handoff

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Input initialized empty store. [Baseline](baseline-verification.json) verified once. Output [state](state.json), [current](../maps/current.json), [pass-001 map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm) and [verification](pass-001-verification.json). Internal and portable validation passed. Byte-identical SHA-256 dcc8291ca56dd96af06440acab7309e40014b87900dac47fffbc2106116e648e. Checkpoint map SHA-256 1fd975f4dee8a3b62952dd8e8101da4fc095848e854dbb44b7fffb24eddde2aa.

| Physical half-open hex | Code | Data including padding/image | Unknown |
|---|---:|---:|---:|
| Header 0000..0010 | 0 | 16 | 0 |
| PRG 0 0010..2010 | 6347 | 1845 | 0 |
| PRG 1 2010..4010 | 6004 | 2188 (395 padding) | 0 |
| CHR 4010..6010 | 0 | 8192 | 0 |

62 Static regions with evidence, 58 labeled. 6080 instructions including DFFF spanning banks. No IDs consumed or produced. [Investigation](investigation.md) details command dispatch, sound table correction and uncertain reachability. [Routes](scenarios.json) cover both modes, shooting, special pattern, wrap and Game Over. Sampled natural A and B windows gave 294 and 1680 distinct starts separately. Edited B windows alone covered 4547 instruction bytes, no general execution coverage claim. No remaining gaps. Structural phase complete, overall incomplete pending full current-source commentary, redirect and acceptance. Prioritize EED9 dispatch, CEF2 wave setup, sound branches and optional entries in review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 commentary active

Input pass-001, no lead IDs. Coordinator checked contiguous evidence-bearing intervals and checkpoint identity. Current-source readability pending.

## Round 1 commentary handoff

Input pass-001. Reviewed all 62 regions, 254 units, 6080 instructions and data including CHR. No deferred physical ranges or outstanding lead IDs. [Progress](../commentary/progress.md), [review](../commentary/review.json), [limitations](../commentary/uncertainties.md), [fresh verification](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) are current. Byte-identical SHA-256 dcc8291ca56dd96af06440acab7309e40014b87900dac47fffbc2106116e648e. Classification remains 24592 / 24592 bytes, zero unknown. Redirect and editorial acceptance remain separate.

## Round 1 redirect active

Input pass-001 and verified round 1 commentary. Zero outstanding IDs. Check dispatch, optional paths, video capacity and audio overlaps.

## Round 1 redirect handoff

Pass-001 unchanged. [Verified commentary](../commentary/verification.json), [redirect](redirect/r1-a/handoff.md), [leads](leads.json) and [scenarios](scenarios.json). Classified 24592 / 24592, 0 unknown, 0 proposed or newly accepted bytes. No IDs consumed, added or updated. Direct flow and timed tune simulation found no structural conflict. Two-player capacity samples remained below threshold. Optional callers and overflow reachability unproven. Carry tune extents into editorial acceptance. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 post-redirect commentary

[Targeted review](../commentary/editorial-audit.md) complete, 274 units in 62 regions. Byte-identical rebuild and reading refresh passed. Final audit held for pass-002 decay label and evidence correction. No review ranges remain pending.

## Round 1 redirect amendment

Pass-001 unchanged. Coordinator identified stale arithmetic in map metadata. [Comparison](redirect/r1-b/handoff.md) confirms that conflict and finds the ResetSound caller description needs correction. [audio-map-01](leads.json) added and ready for pass-002. No IDs consumed. 24592 / 24592 classified, zero unknown, no new bytes proposed or accepted. Preserve [commentary verification](../commentary/verification.json) and reconcile to new checkpoint. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly active

Input pass-001, ready lead audio-map-01 from r1-b. Preserve classification boundaries and correct inaccurate audio evidence.

## Round 2 disassembly handoff

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Restored pass-001. Verified [audio-map-01](leads.json) and corrected four Static annotations at confidence 0.95. [Evidence](investigation.md#round-2-disassembly-pass-002) covers session exit, five versus four shifts and uninterrupted music bounds. No new IDs, bytes or pending leads. All 62 regions retain evidence and 58 carry labels. Header, PRG0, PRG1 and CHR code/data/unknown counts including padding remain 0/16/0, 6347/1845/0, 6004/2188/0 and 0/8192/0. Existing [gameplay](scenarios.json) and discovery evidence reused. No new execution claims or established caller for $F9FC.

[State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) SHA-256 93c9f564f04ab454f517318684b1105e4e111415f7dd2aa94e5020d6d5a3ec37. Internal and portable validation passed. [Generated assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) to dcc8291ca56dd96af06440acab7309e40014b87900dac47fffbc2106116e648e. Structural classification complete. Reconcile existing commentary to the new checkpoint before redirect and editorial acceptance. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 commentary handoff

Pass-002 and audio-map-01 reconciled. [Previous commentary](round-1/commentary/) preserved. [Current review](../commentary/review.json) covers all 62 regions and 274 units. No deferred ranges or new IDs. Classification unchanged at 24592 / 24592, zero unknown. [Handoff](../commentary/progress.md), [limitations](../commentary/uncertainties.md), [byte-identical verification](../commentary/verification.json) and [refreshed reading copy](../commentary/reading-after.asm). No toolkit issues found. Ready for redirect, final audit pending.

## Round 2 redirect handoff

Pass-002 remains 24592 / 24592 with no unknown ranges, proposed or newly accepted bytes, or ready leads. [Handoff](redirect/r2-a/handoff.md) confirms revised audio evidence and identifies the unshifted pulse reload at FDC6 for editorial review. [Pass recorded](leads.json). No toolkit issues. Editorial audit and verification pending.

## Round 2 final commentary acceptance

[Pass-002 editorial review](../commentary/editorial-audit.md) includes audio-map-01 and the cross-envelope reload. [Audit](../commentary/audit.json) passed for all 62 regions and 274 units with a byte-identical rebuild and refreshed reading copy. No deferred ranges or new leads.

## Terminal handoff

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Whole-ROM classification and editorial acceptance complete at [pass-002](pass-002-verification.json). The configured release binary validated the [store](state.json) and [portable map](../maps/current.json). Both match the frozen commentary inputs and checkpoint. The coordinator checked contiguous physical coverage of 12,351 code, 3,654 data, 395 padding and 8,192 image bytes. All 62 regions have evidence. All 274 [review units](../commentary/review.json) match source locations and cover those regions. The [audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the current [source](../commentary/source/game.asm) and original ROM. The [reading copy](../commentary/reading-after.asm) matches the source.

[Redirect](redirect/r2-a/handoff.md) closed with no ready [leads](leads.json). Audio-map-01 verified. [Editorial conclusions](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) distinguish inferred behavior from observed play. Optional callers, overflow reachability and some actor identities remain unresolved. [Scenarios](scenarios.json) include assisted progression through the wave loop and Game Over. No separate finale was identified. Execution coverage is partial. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

[Archive options](../archive-options.json) preserve the redirect plans and outcomes and prior commentary findings. Only three duplicate round 1 instruction files were selected for omission. All 12 additional Markdown paths accounted for under the document contract. The public description uses the [gameplay references](gameplay.md). No archive, cleanup or publication performed.
