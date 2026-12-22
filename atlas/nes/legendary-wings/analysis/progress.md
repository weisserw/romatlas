# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace without a baseline, checkpoint or incoming leads. Verification pending.

## Round 1 disassembly • pass-001 • incomplete

ROM classification: 87.77% (115055 / 131088 bytes classified; 16033 bytes unknown).

Code 16531, other classified 98524. Header 16/0. PRG physical 8 KiB banks classified/unknown in order, decimal counts.

0=8192/0 1=8192/0 2=8192/0 3=8192/0 4=8192/0 5=8192/0 6=7898/294 7=7396/796 8=8192/0 9=8192/0 10=7610/582 11=8192/0 12=3284/4908 13=3637/4555 14=6668/1524 15=4818/3374

[Exact unknown gaps](gaps1.json) use half-open decimal file offsets. [Scenarios](scenarios.json) and [research](gameplay.md) document routes. No incoming leads. Verified raw baseline once, then map.validate OK, state saved and current exported. [Checkpoint verification](pass-001-verification.json) byte-identical SHA256 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857, map SHA256 750edb6b36786fc827adf2600414967056ab8326c324fc70c048b1040dd787eb. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

High confidence accepted opcode contexts in named JSON aggregates, zero aggregate drops. Detail capacity zero by design. Initial 200-frame traced trial timed out at 30s, discarded and restarted. Natural title/start and movement traced selectively, then alternate input and artificial visits (stage 5, dragon, Danger/Lucky horizontal, high score and victory). Cumulative distinct opcode starts used by class1.py rose from 1011 normal to 1103 with Select, 1548 with stage 5, 1694 with Danger, 2192 with dragon, 3074 in horizontal play and 3245 including ending. No new starts in matching Lucky slices. No inference of natural reachability from edits. Use r1.py, natural.py, branches.py, extend.py, finish.py, ending.py, roll.py in order for exact timing. E(n) means neutral 3+n, right B 4, up A B 90. All durations frames, hex patch pairs, buttons fully reasserted each step, 100M tick/30s per step. Saved branches in evidence1/ can substitute for scratch paths. First and title effective slots [12,13,14,15], later switches in context JSON and evidence1 logs.

Static review in class1.py and map1.py. Vector discovery (3000 budget, static only, 51 candidates) plus physical decoder traversal from validated fetches, explicit bank calls, five stage loaders, player-state words and 24 identical JSR/JMP trampolines. Fixed slots 14/15 only assumed for fixed static paths. Switchable roots use UxROM pairs, C34C updates latch, C379 saves/restores it, C26x selects pair 10/11 for audio, C81E region calls pair 12/13 and sprite wrappers pair 6/7. Return-consuming C40E, bank 3 $84B8 and bank 5 $9556 are barriers after overlap/illegal-opcode checks. $8EEE BNE loops within HUD coordinate update before data at $8EF0. No remaining decode overlaps in accepted set. Structural inference only outside fetches. Generic data checked against code and neighboring consumer references, repeated layouts, opcode motifs and uniform tails. Strongest evidence includes PPUDATA page copy and tile regularity, stage grid and audio repetitions, palette stride, paired periodic arrays and ending script. Subformats and individual use remain partial.

Redirect next inspect untraced bank 6 player and enemy dispatch tables, bank 3 horizontal control gaps and fixed bank mixed records. Validate index domains and stack contracts around inline tables before expanding. In particular $915D onward player transitions and $9556 sound dispatch require discriminating table words from routine starts. Avoid retrying direct $10 writes alone for ending, since $C800 bypasses $C80F. Continue with commentary on generated/pass-001.

## Round 1 — commentary active

Input pass-001. No lead IDs exchanged. Full current-source review and verification pending.

## Round 1 — commentary complete • pass-001

[Scope and redirect questions](../commentary/progress.md) • [review](../commentary/review.json) • [verification](../commentary/verification.json) • [refreshed reading](../commentary/reading-after.asm). All classified source reviewed, 76 unknown ranges explained, byte-identical rebuild. Whole-ROM classification remains incomplete. No incoming lead IDs. Check pair 6 spawn data and masked dispatch at $9154, then sound dispatch in pair 5. No toolkit issues found.

### Coordinator cross-check of pass-001
ROM classification: 87.77% (115055 / 131088 bytes classified; 16033 bytes unknown).
Physical 8 KiB PRG banks in order, code/data/unknown (header separately has 16 data bytes)
0/8192/0 0/8192/0 0/8192/0 0/8192/0 0/8192/0 0/8192/0 1361/6537/294 2882/4514/796 0/8192/0 0/8192/0 1839/5771/582 0/8192/0 3260/24/4908 1428/2209/4555 4100/2568/1524 1661/3157/3374
Regions with structural evidence 628 Observed code bytes 6452

## Round 1 — redirect active

Input pass-001 and verified commentary. No incoming lead IDs. Check spawn fallthrough, stage and audio dispatch and other remaining gaps.

## Round 1 redirect complete • pass-001 • incomplete

ROM classification: 87.77% (115055 / 131088 bytes classified; 16033 bytes unknown).

No changes to map, state, ROM, current source, scenarios or accepted counts. See coordinator cross-check above for per-bank split, 6452 observed code bytes. Verified input [pass-001](pass-001-verification.json), map 750edb6b36786fc827adf2600414967056ab8326c324fc70c048b1040dd787eb. No incoming leads. [Ready batch](leads.json) spawn-01 corrects 10 static code bytes to coordinates, dispatch-01 proposes 640 data bytes, flow-01 proposes 9536 code bytes and records-01 proposes 5855 data bytes. Static proposals only. Independent review next. If all accepted, two unknown bytes at file $182CF and $1DC12.

[Investigation](redirect/r1-dispatch/notes.md) • [exact ledger](redirect/r1-dispatch/ledger.json) • [instruction starts](redirect/r1-dispatch/flow.json) • [dispatch targets](redirect/r1-dispatch/dispatch.json) • [data references](redirect/r1-dispatch/records.json). Direct traversal extended with stacked and indexed dispatch, nested selector updates, analogous routines and bounded field inspection. Recheck roots and residual RTS ambiguity before advancing. No new runtime questions discriminated by further stage trials. [Toolkit](toolkit-issues.md) no toolkit issues found.

## Round 2 — disassembly active

Input pass-001, ready batch spawn-01, dispatch-01, flow-01 and records-01. Independent verification pending.

## Round 2 disassembly • pass-002 • incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

26057 code, 105030 other classified including 16 header bytes. All 785 regions have evidence. Physical PRG banks in code/data/unknown order

0=0/8192/0 1=0/8192/0 2=0/8192/0 3=0/8192/0 4=0/8192/0 5=0/8192/0 6=1567/6625/0 7=2921/5271/0 8=0/8192/0 9=0/8192/0 10=2387/5805/0 11=0/8192/0 12=4478/3713/1 13=5129/3063/0 14=4888/3304/0 15=4687/3505/0

[Independent check](check2.py) and [results](check2.log) from pass-001. All four [leads](leads.json) verified Static. spawn-01 corrects ten bytes at file $19115 to Y,X pairs. Doubled stage index, nonzero X branch and two init entries at $910F exclude fallthrough. dispatch-01 adds 640 bytes, 30 LE tables. Verified both PLAs and doubled selectors through indirect jumps, including Y preservation at $84B8 and X at $9556. Three separate indexed dispatches at $85AD, $DC9E, $EC5C. All 320 words resolve to instruction starts. flow-01 adds 9536 code bytes, 4306 starts. Checked direct targets, table barriers and 13 remaining roots against [contracts](redirect/r1-dispatch/notes.md), including $AC03/6 via fixed horizontal callers, matched Select and clipping helpers and color loops. Only conditional fallthrough exceptions at $8EEE (HUD loop) and $9103. records-01 adds 5855 data bytes. Operand sites checked against decode, paired and repeated fields bounded by code, biased $85C6 replacement lookup and WINGS trailer exceptions. Detailed subformats and selector reachability remain partial. Revisit if contradicting evidence appears.

Additional Static data at file $1DC12, fixed $DC02. Prior six valid triples stand. Scene type 2 separately takes LeaveSideScene and skips darkening but still calls $FF2A to $D9B3. $D99A returns 6, $D9CD reads $DBF0+18 and following two bytes. [Exit trial](exit2.log) confirms $06FD–FF changes to 60 29 1F with [accepted copy loop](side65exit.json), versus 16 11 38 for scene 1 in [control](side2.log). The first byte has a demonstrated data use and no code edge, unlike the next two with independent DimSlow entry at $DC03. This may be an overread. No intended seventh palette or natural use asserted.

[Scenarios](scenarios.json) retain prior coverage including stage 5, dragon and victory. Correction to pass-001 — saved dangerb and luckyb both have route 5 and type 0 at $47/48. New artificial [side2.py](side2.py) uses $CB1A display and bank setup from first.snap with SP FD, stops inside scene before any caller return. [exit2.py](exit2.py) shifts tracing to catch the earlier copy on type 2. Initial slots [12,13,14,15], scene [6,7,14,15], trace contexts capture switches. Reassert buttons per step, one operation 100k ticks then 100M ticks per step, 30s each. Distinct captures [type 2](side65.ppm) and [type 1](side129.ppm). 1050 distinct accepted physical starts across three slices with zero aggregate drops, no new flow-01 starts. Existing 6452 Observed map bytes unchanged. No evidence more stage play discriminates remaining choice-loop byte.

Sole gap file $182CF, pair [12,13,14,15], CPU $82BF. WaitFrame then JMP $8280 followed by 60 resembles $8982 but Start targets $82C0. All four other JMP then RTS sites and four data-adjacent RTS examples have incoming edges. No matching direct or minus-one word in inspected program banks. Vestigial return versus literal unresolved. Review possible independent return conventions in commentary and redirect. Forcing PC there would not distinguish.

[Map edits](map2.py) restored pass-001, split region 298, validated and saved. State, current and [checkpoint](pass-002-verification.json) map SHA256 93a0d25296264326889eaa487acdf2f5274d5b2dcfce73949f189a404dfbf96a, byte-identical rebuild 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857. Next full commentary on generated/pass-002. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 — commentary active

Input pass-002, prior pass-001 commentary to preserve. All four leads verified. Fresh review and rebuild pending.

## Round 2 commentary complete • pass-002

[Current-source review](../commentary/progress.md) covers all 131,087 classified bytes and explains the single unresolved byte. Preserved [round 1](round-1/commentary/progress.md). All four accepted leads incorporated. [Fresh verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No structural changes. Redirect question for [file $182CF](../commentary/uncertainties.md) concerns independent computed return or entry contracts. No toolkit issues found.

## Round 2 — redirect active

Input pass-002 and verified round 2 commentary. No pending lead IDs. Review lone file $182CF and any concrete corrections.

## Round 2 redirect complete • pass-002 • incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Verified [checkpoint](pass-002-verification.json) map 93a0d25296264326889eaa487acdf2f5274d5b2dcfce73949f189a404dfbf96a unchanged. Counts and bank breakdown as round 2 disassembly. [Review and exact ledger](redirect/r2-choice/review.md) retains file $182CF CPU $82BF [12,13,14,15]. High confidence boundaries, ambiguous RTS versus literal. Indirect and stack producers, carry decision, alignment and indexed reads do not discriminate. [Scenarios](scenarios.json) add artificial staff credits after victory. No incoming or outgoing ready [leads](leads.json), zero proposed and accepted bytes. Coordinator rejection review next. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 2 coordinator rejection decision • pass-002

Accepted [rejection review](redirect/r2-choice/review.md) after checking [decode and producer scan](redirect/r2-choice/check.log), its [scope](redirect/r2-choice/check.py), [comparison sites](check2.log), ROM and source. The $D0 $3A at CPU $8284 reaches $82C0. WaitFrame preserves its caller return into JMP $8280. HandleLoss needs the carry decision supplied by ConfirmChoice. The tempting parallel with AcceptStage supports an older RTS hypothesis but supplies no equivalent exit contract. The push scan is conditional on ordinary calls and the exceptional TXA/PHA/BNE follows a nonzero gate. No concrete alternative return producer emerges. Unlike the indexed read of the other singleton ([scene 2](exit2.log) versus [scene 1](side2.log)), there is no supported consumer or non-code pattern here. Without assuming either an obsolete implementation or padding, the role remains ambiguous even though the boundaries are certain. No unchanged replay can resolve it. No ready lead IDs remain. Terminal incomplete is justified subject to final editorial and fidelity checks.

## Final acceptance active

Input pass-002 and round 2 commentary. Preserve the file $182CF unknown and the distinction between editorial and classification status.

## Terminal handoff — round 2, pass-002, classification incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

The rounded result leaves file $182CF unresolved. [Handoff](handoff.md) and [rejection decision](redirect/r2-choice/review.md) record the residual and four verified [leads](leads.json). No new or pending actionable leads. Final configured store and portable map validation both returned ok. State, current map, frozen commentary input and checkpoint match SHA256 93a0d25296264326889eaa487acdf2f5274d5b2dcfce73949f189a404dfbf96a. [Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 786 regions and 1,120 units. [Source verification](../commentary/verification.json) and audit both match input SHA256 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857. Verified current source hashes and [reading copy](../commentary/reading-after.asm) against include expansion. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) account for all 19 Markdown files under the selection contract, with six additional documents retained and three superseded copies of phase instructions marked for omission. No archive, cleanup or publication performed. Free disk 22 GiB, scratch 126 MiB. Orchestration ends here.

## Round 3 disassembly • pass-003 • complete under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Loaded and validated pass-002. The sole physical gap matched [[99023,1]] before editing. User authorized generic Data without structural proof for that byte only. Manual region 787 at file $182CF, PRG 12, CPU $82BF [12,13,14,15] retains unknown meaning. [Previous review](redirect/r2-choice/review.md) found no decisive entry or consumer to distinguish vestigial RTS from literal. No reachability claim. All 785 prior regions unchanged. Four [leads](leads.json) remain verified, none pending. Reused prior scenarios without replay or new research.

26057 code, 105031 other classified including 16 header bytes. Physical PRG banks in code/data/unknown order

0=0/8192/0 1=0/8192/0 2=0/8192/0 3=0/8192/0 4=0/8192/0 5=0/8192/0 6=1567/6625/0 7=2921/5271/0 8=0/8192/0 9=0/8192/0 10=2387/5805/0 11=0/8192/0 12=4478/3714/0 13=5129/3063/0 14=4888/3304/0 15=4687/3505/0

Validated, saved and exported. [Checkpoint](pass-003-verification.json) rebuilt byte-identically against input SHA256 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857. State, current and checkpoint map SHA256 f44f2af7d4fb6024c2147d361f2060cb55e3b93ba96232cc628ab556801defc4. Next commentary on generated/pass-003 should retain the exception and uncertainty. [Toolkit](toolkit-issues.md) — no toolkit issues found.

## Round 3 commentary • pass-003 • complete

[Review](../commentary/progress.md) covers 131,088 bytes, 786 regions and 1,120 units with no deferred ranges. Preserved [round 2](round-2/commentary/progress.md). Updated the [choice loop](../commentary/source/game.asm#L5589) for Manual Data by user exception at file $182CF. Meaning remains unknown, with no new evidence distinguishing a literal from a vestigial RTS. No new redirect questions or toolkit issues. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Redirect next, final editorial acceptance pending.

## Round 3 redirect reconciliation

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-003](../maps/pass-003.json), current and state match SHA256 f44f2af7d4fb6024c2147d361f2060cb55e3b93ba96232cc628ab556801defc4. Sorted physical intervals cover [0,131088) without overlap. All 785 previous regions match pass-002. Only region 787 adds [99023,99024) as Manual Data by user exception. [Current source](../commentary/source/game.asm#L5585) still skips CPU $82BF [12,13,14,15]. The [accepted review](redirect/r2-choice/review.md) stands. Literal versus vestigial RTS remains unresolved, with no execution claim. No new evidence or actionable correction. [Leads](leads.json) remain four verified, zero pending, added or updated. Redirect proposed and accepted zero bytes. No experiments repeated or new toolkit issues. Final editorial and fidelity acceptance goes to the coordinator.

## Round 3 terminal handoff • pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Final conclusions](handoff.md) separate 131,087 evidence-backed bytes from the sole user-authorized Manual Data fallback [[99023,1]]. Rechecked the unchanged [rejection review](redirect/r2-choice/review.md) and direct decode. Neither path establishes a role for the skipped $60. No new lead IDs consumed or produced. The four previously verified [leads](leads.json) stand.

Both configured validators passed. Confirmed state, portable map, frozen inputs and [checkpoint](pass-003-verification.json) share the pass-003 hash above. [Strict audit](../commentary/audit.json) and [fresh source verification](../commentary/verification.json) passed with the original ROM digest. Checked source hashes and [reading copy](../commentary/reading-after.asm) against include expansion. All 786 regions and 1,120 units accepted. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Checked [archive options](../archive-options.json) against the toolkit document selection contract. All 25 Markdown files accounted for, including nine additional retained conclusions and handoffs and six omitted historical copies of instructions. Preserved the verified NES game profile and recorded the exception. Free disk 22 GiB, scratch 126 MiB. No archive, cleanup or publication performed.
