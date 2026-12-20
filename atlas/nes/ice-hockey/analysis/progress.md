# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no input checkpoint or incoming leads. Baseline pending.

## Round 1 disassembly • pass-001

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Whole physical map, offsets in hex including header. Data column includes Text and Image.

|Physical|Code|Data|Unknown|
|---|---:|---:|---:|
|0000 header|0|16|0|
|0010 PRG 0|7301|891|0|
|2010 PRG 1|7536|656|0|
|4010 PRG 2|3191|5001|0|
|6010 PRG 3|1921|6271|0|
|8010 CHR|0|8192|0|
|Total|19949|21027|0|

219 regions with structural evidence, all Static. Baseline and pass-001 map validation and byte-identical verification succeeded, see [baseline](baseline-verification.json), [checkpoint](pass-001-verification.json), [map](../maps/pass-001.json), [source](../generated/pass-001/). Internal map.validate succeeded before save/export. No incoming leads. No toolkit issues found ([report](toolkit-issues.md)). Structural pass complete. Commentary and editorial review remain separate.

Fixed NROM slots 0,1,2,3 throughout. CPU PRG minus $7FF0 gives file offset. Header inspect and CHR geometry confirmed by frame output. Reset/IRQ $8000 establishes stack, waits for PPU, enables NMI. $805A saves context and returns via RTI. Vector discovery exposed 1162 candidates and indirect jump at $836E. $80D6 dispatches via $8390 indexed by $08, $837D selects parallel $83A6 table then $09. Adjacent tables bounded by first handler, intervening independent routines or next table. scan1.py lists roots and lengths. Other word lookups use $8618, $A49E, $B611, $B9CB and $ED1C with the same dispatcher. $BB62 masks to even offsets 0..14, $D217 uses one-based $0483. All resolve to coherent handler sets with calls, state writes, branches and compatible RTS. Selector reachability not asserted. Also $B2C2 clears the same indexed skater array as $BA5C reads, with self-contained eight-step loop and return. $FF04 rotates a saved bit into the low-three-bit audio lookup at $FF0A. Both latter callers unresolved.

Bounded discovery 10000 instructions in pages of 512, 9828 candidates, no budget exhaustion. [Candidate gaps](round1/gaps), [operand bases](round1/refs), [lengths](round1/ins) are BEFORE correction. check1.py decoded aligned paths, found NOPs at secret entry and spurious ISC/KIL at $FFDE/$FFE1. LDX #8 forces BNE at $FFDC, excludes fallthrough. Removed both candidates before annotation. No other unofficial instructions or overlaps. Generic data based on repeated indexed patterns and constants bounded by coherent code, exact physical evidence in state.json. Large clusters include $C183 pointer and packed sprite arrays ($C0F5 onward), $D407 repeated coordinate and action values ($D659 onward), $D9FD five $80-byte speed blocks copied at $8B80, $DCF4 tile streams via $8213 and $824A, selection patterns and $F000 music. Internal subdivisions and exact field meanings uncertain. No raw fallback counted.

[Scenarios](scenarios.json) and [step outputs](round1/out) cover menu through goal and artificial branches for intermission, winner, penalty shots, overtime and secret. Output rows show frame, first 32 RAM bytes and cumulative sampled unique PCs since clear. Natural title through goal 2935 PCs (5806 instruction bytes). Union including artificial 3661 PCs (7284 bytes). All sampled PCs in accepted starts, classifier checked before save. Each r1-*.json records physical PC offsets and summary. Trace ring drops expected at capacity 256, aggregate dropped zero throughout. Initial calibration 180 traced frames at 6 s timed out, 80 frames at 2M operations exhausted budget. Neither used. Generic button/pressed parameters gave no input, NES buttons array worked. Replayed from reset with final budgets and sampled trace windows. No complete event timeline claimed.

Next review routine labels and behavior throughout, especially dispatch contracts, per-skater actions and audio entry boundaries. No residual structural leads. Scripts are historical batch records for empty initial state. Do not apply over later maps.

## Round 1 — commentary active

Input pass-001. No structural leads produced or consumed in disassembly. Full classification percentage reported to user.

## Round 1 commentary handoff

Reviewed all 219 scaffold regions and 575 units in [source](../commentary/source/game.asm), including 425 code entries. No deferred physical ranges, map changes or new structural leads. Rebuild [matched](../commentary/verification.json) all 40976 bytes and [reading copy](../commentary/reading-after.asm) refreshed. See [review](../commentary/review.json), [scope](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md). Opponent actions share a data region with pursuit profiles. Formation and route data formerly called SelectionGraphics now have consumer-based labels. Redirect next. Acceptance audit pending.

## Round 1 — redirect active

Pass-001 commentary accepted for redirect. Check overbroad dispatch evidence, in particular region 171.

## Round 1 redirect handoff • pass-001

[Static review](redirect/r1-contracts/results.md) compared accepted boundaries with dispatch writers, RLE stops, team and route selectors and independent code callers. [Four ready leads](leads.json) for one disassembly review of regions 171, 183–184, 167, 137 and 212. Preserve existing classifications and correct evidence scope if confirmed. No new bytes proposed or accepted. State matches checkpoint, 19949 Code and 21027 other classified, 0 unknown. Reused [scenarios](scenarios.json), no new execution claims. Goal tail relation and evasion caveat available for commentary. No toolkit issues found ([report](toolkit-issues.md)).

## Round 2 — disassembly active

Input pass-001. Round 1 produced r1-opponent, r1-support, r1-score, r1-prefixes. Review together.


## Round 2 disassembly • pass-002b

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

[Internal state](state.json) and [checkpoint](../maps/pass-002b.json) match. All 219 regions Static, confidence unchanged. Header 0/16/0, PRG 0 7301/891/0, PRG 1 7536/656/0, PRG 2 3191/5001/0, PRG 3 1921/6271/0, CHR 0/8192/0 in code/data/unknown bytes. Total 19949/21027/0. NROM slots 0,1,2,3. CPU minus $7FF0 gives physical PRG offset.

Independent [check](round2/check.py) and [results](round2/check.txt) with pass-001 commentary and [redirect](redirect/r1-contracts/results.md) support [updates](round2/update.py) in place. All four [leads](leads.json) verified, no additional classified bytes.
- r1-opponent • Stages 1..4 at $D76F/$D869/$D8C9/$D695 and doubled bias prove four handler words. Six team profiles and six delay groups follow. $D31D starts pursuit code.
- r1-support • Recomputed all four zero stops and output lengths, 58 FF bytes, seven plan bytes, twelve array addresses and sixteen scripts terminated by $80 before $8F. Region 184 renamed SupportFormations.
- r1-score • Nine slots. Selector 3 skips the lone zero at $D03E to read position at $D03F. Selection of slot 2 unknown.
- r1-prefixes • Localized unresolved entries to $B2C2 and $FF04. Independent calls confirm $B2CC, $FF0A, $FF15 and $FF24. $B611 dispatches via $B650.

Also confirmed $CD22-$CD71 goal arrays from masked sprite operands and exact fivefold scaling between the next two 64-byte sequences. Tail role unresolved beyond data. Reused [scenarios](scenarios.json) through goal and artificial late-game branches including overtime and congratulations. No new reachability claim. Sampled 5806 natural instruction bytes, 7284 including edits. More gameplay would not discriminate these boundaries.

Internal and exported validation passed. [Intermediate verification](pass-002-verification.json) retained. [Refinement](round2/refine.py) corrected region 137 wording after distinguishing dispatch call from table. Use [pass-002b verification](pass-002b-verification.json) and [generated source](../generated/pass-002b/) for commentary. Byte-identical. Structural pass complete. Preserve prior commentary and reconcile SupportFormations, DecodeLineupArt, IndexAnimationStreams, message slot, delay domain, goal tail and evasion uncertainty during full review. Editorial acceptance pending. [Report](toolkit-issues.md) records no toolkit issues found.

## Round 2 — commentary active

Input pass-002b. Percentage reported. All four leads verified, none outstanding.

## Round 2 commentary • pass-002b

[Prior copy](round-1/commentary/) preserved. [Review](../commentary/review.json) covers 219 regions, 579 units, all 40976 bytes. No deferred ranges or new structural leads. Reconciled all seven changed records, split formation and route arrays, screen padding and scaled goal sequences, corrected WaitingY and branch names. [Scope](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md) cover remaining interpretations. [Rebuild](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) current. Redirect next. Acceptance audit pending.

## Round 2 — redirect active

Input pass-002b with refreshed commentary. Check for remaining actionable findings.

## Round 2 redirect • pass-002b

[Music and residual review](redirect/r2-audio/results.md) resolved 19 music offsets including the overlapping stop entry and validated all 15 playable stream boundaries for editorial use. No new structural proposals or accepted bytes. [Leads](leads.json) empty ready set. Unknown complement empty, 19949 Code and 21027 other classified bytes. [Scenarios](scenarios.json) reused unchanged. No toolkit issues found ([report](toolkit-issues.md)). Final editorial audit and verification pending.

## Round 2 — final editorial acceptance active

Input pass-002b, redirect closed with no new leads. Integrate music evidence and run final acceptance checks.

## Round 2 final editorial acceptance • pass-002b

[Review](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed for 219 regions and 643 units covering 40976 bytes. Incorporated music records and voice boundaries. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. No deferred ranges or new leads. [Interpretations](../commentary/uncertainties.md) remain qualified. No map changes or toolkit issues.

## Round 2 terminal handoff • whole-ROM complete

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

[Pass-002b](pass-002b-verification.json) is final. Coordinator revalidated store and portable map with the configured binary. The frozen commentary inputs match the current state and map. Verified unchanged input digest, contiguous evidence for 19949 code and 21027 other bytes, and [643 reviewed units](../commentary/review.json) covering exactly the same image. The [final audit](../commentary/audit.json) and [verification](../commentary/verification.json) match [source](../commentary/source/game.asm) and the [reading copy](../commentary/reading-after.asm). All four [leads](leads.json) verified. Round 2 redirect produced none. No deferred editorial ranges.

[Sampled execution](scenarios.json) covers 5806 code bytes naturally and 7284 including RAM edits. [Uncertain meanings](../commentary/uncertainties.md) and untested routes remain. [No toolkit issues found](toolkit-issues.md). [Archive options](../archive-options.json) preserve both redirect plans and results, the pass-001 report and prior commentary handoffs. Only superseded instruction copies are omitted. No archive, cleanup or publication performed.
