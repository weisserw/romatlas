# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly active

Input initialized workspace, no previous checkpoint or leads. Baseline pending.
Baseline verified (analysis/baseline-verification.json). Title confirms Princess Tomato. Exploring $03B2 chapter and $0529 scene in bank 14 via the password restore path.

## Round 1 · Disassembly handoff · incomplete

Verified pass-001c via run.py checkpoint and map.validate after map.save/export. See [verification](pass-001c-verification.json), [scenarios](scenarios.json), [gameplay](gameplay.md) and [toolkit issues](toolkit-issues.md) (no toolkit issues found). No incoming leads. Assembly and commentary review pending. Source generated/pass-001c/game.asm. Earlier intermediate checkpoints pass-001 and pass-001b verified byte-identical at 1312 and 9 unknown respectively.

R1 evidence is local. The static vector check in cfg.py disc used initial [0,1,30,31], budget 5000, 63 candidates with no diagnostics, all inside confirmed flow. Expanded using analysis.decode successors in cfg.py from vectors, sampled accepted fetches and supported entry contracts. The upper pair stays fixed. C134 serializes MMC1 bank n to select [2n,2n+1,30,31]. C051 and NMI sound calls use n=11. Title, password and ending use 13 via DC52/DC5A/DCD3. DD5D switches to 14 at DD6B, including demo via DFA8 and debug via E0B5. Initial demo traversal with 13 yielded invalid opcodes and overlap, corrected by inspecting this switch. Static fixed-bank views leave lower slots unspecified. Direct indexed accesses alone did not supply executable roots. Audio RTS dispatch at 84BF and 896A has bounded indices, high/low pushes and consistent target handlers. Final walk had no overlapping starts. 2346 distinct fetched physical instruction starts in scenario logs. Artificial routes prove execution only in the patched state. Trace detail discarded by design. Initial 90-frame trace with 10s timeout abandoned and superseded by selected windows.

Map scripts are historical, not resume commands. map1.py applied grouped code views, scene directories and generic noncode blocks, then close1.py and tails1.py applied narrower residuals. audit.py screened opcode continuity, scan1.py and direct dumps sampled boundaries, distributions and pointer shapes. Resource assignments rely on repeated tile planes and masks, indexed directories, recurring packed control formats and distinct bank selection in C882, D3AD, E4C8/E972 and E06B. Mixed data blocks do not specify every record or claim every byte consumed. Static classification of the broad resource spans is inferential and merits independent review. CC2A indirect dispatch and EC30 RTS dispatch resolve runs and motion including inline deltas. Two short sound tails accepted on review using repeated jumps to 84A4 (17) and matching effect variable plus split exit to 8919 or 8912 (39 jump sites clear there). No reachability claim for those tails.

Remaining question for redirect is physical 3C475, fixed C465. C464 already returns from PPU cleanup and C466 opens the queue wait routine. The second 60 lacks any identified transfer or distinct contract. Check for indirect return targets, alternate entries, or independent layout evidence. Mere adjacency and successful decoding do not distinguish code from a one-byte filler. More normal play repeats known engines. No ready leads pending. Broad gameplay included travel, password combat, later maze states and ending transition. No specific final boss or scrolling credits verified.

Physical PRG 8 KiB bank classified/unknown pairs below. Header 16/0 separate. Counted by count1.py from state.json.
ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
Code 23869 data including header 238290
00 8192/0 | 01 8192/0 | 02 8192/0 | 03 8192/0
04 8192/0 | 05 8192/0 | 06 8192/0 | 07 8192/0
08 8192/0 | 09 8192/0 | 10 8192/0 | 11 8192/0
12 8192/0 | 13 8192/0 | 14 8192/0 | 15 8192/0
16 8192/0 | 17 8192/0 | 18 8192/0 | 19 8192/0
20 8192/0 | 21 8192/0 | 22 8192/0 | 23 8192/0
24 8192/0 | 25 8192/0 | 26 8192/0 | 27 8192/0
28 8192/0 | 29 8192/0 | 30 8191/1 | 31 8192/0
Unknown file intervals [start,end) in hex
3c475-3c476

## Round 1 · Commentary active

Input pass-001c verified, no lead IDs consumed or produced. Coordinator reported rounded percentage and one unknown before phase change.

## Round 1 · Commentary handoff · pass-001c

All current classified source reviewed. See [scope](../commentary/progress.md), [inventory](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [verification](../commentary/verification.json) and [uncertainties](../commentary/uncertainties.md). All 696 regions accounted for with 1,064 unit spans and a fresh byte-identical rebuild. Remaining unknown [0x3C475,0x3C476) is documented at game.asm line 10015. Redirect can check direct and stacked aliases against supported consumers. No additional lead IDs, emulator inputs or changes to maps, classification or execution counts. Editorial audit pending. [Toolkit report](toolkit-issues.md) unchanged, no toolkit issues found.

## Round 1 · Redirect active

Input pass-001c and verified [commentary](../commentary/progress.md), no incoming lead IDs. Recheck 3C475 and deferred late scenarios, review broad resource claims.

## Round 1 · Redirect handoff · pass-001c

Incomplete. [Rejection review](redirect/r1/review.md), [exact ledger and fetch checks](redirect/r1/coverage.txt), [leads](leads.json) and [artificial late routes](scenarios.json). R1-C465 added blocked, no ready leads. Zero bytes proposed or accepted. Unchanged 262159/262160 classified, only [0x3C475,0x3C476) fixed $C465 ambiguous between return and spare byte. No conflicting resource fetches. Chapter 8 boss candidate, last rival, scrolling credits and final card reached with patches. No new toolkit issues. No state, map, source or verification changes. Coordinator rejection review pending.

## Round 1 · Coordinator rejection decision · pass-001c

Accepted [R1-C465 review](redirect/r1/review.md) as terminal incomplete. Compared the physical 60 60 48 sequence, DrainVideoQueue budget and empty paths, WaitVideo, CallBanked setups, indirect map and stacked dispatch code with [decoded targets](redirect/r1/coverage.txt). Both queue paths already return. The second return in LongSweep has a separate delay branch. Neither that branch nor the specific shared exits of the two accepted sound tails transfer to this case. No static contract distinguishes a separate return from an isolated spare byte. One extra byte supplies no independent run or alignment pattern. The negative checks constrain supported transfers only. There is no discriminating next method on current evidence. R1-C465 remains unresolved, no ready leads. No further classification round. Final editorial acceptance underway.

## Final editorial handoff · pass-001c

[Editorial audit](../commentary/audit.json) passed with 696 reviewed regions and 1,064 unit spans. [Findings](../commentary/progress.md), [fresh verification](../commentary/verification.json) and [refreshed reading copy](../commentary/reading-after.asm). Rebuilt byte-identical after correcting credit separator handling and refining ending, battle and motion descriptions. No structural edits or new scenarios. The one-byte [R1-C465](redirect/r1/review.md) question remains unresolved. No toolkit issues found per [report](toolkit-issues.md).

## Round 1 · Terminal incomplete · pass-001c

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Rounded percentage. Code 23,869 bytes, data including text and header 238,290 bytes. See [bank counts and execution](investigation.md). The [lead ledger](leads.json) retains R1-C465 at physical 0x3C475 as unresolved. The [rejection review](redirect/r1/review.md) and coordinator decision above exhaust the current proposals. No worker is waiting on input or an unfinished experiment.

The input digest matches workspace.json. Store and portable map validation passed. Frozen state and map, live state and map and [checkpoint](../maps/pass-001c.json) match the [verified map digest](pass-001c-verification.json). [Source](../commentary/source/game.asm) and symbols match [final audit](../commentary/audit.json) and verification hashes. Reading copy checked against fresh include expansion. All classified code bytes have reviewed units. [Scenarios](scenarios.json) include the later artificial boss and staff roll work superseding the initial deferral. No normal full playthrough claimed. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

[Archive options](../archive-options.json) preserve the disassembly handoff, redirect plan and rejection review in addition to automatic documents. No unrecognized scratch Markdown remains to list. No archive, cleanup or publication performed.

## Round 2 · Disassembly handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes one user-authorized batch exception. Structural evidence still supports 262159 bytes, comprising 23869 code and 238290 data including text and header. The user allowed generic Data for the verified exact residual [[246901,1]] within the ten-byte limit. Region 696 is Manual with confidence 0, unknown meaning, no label or execution view. Mapped data totals 238291 bytes. Header 16/0 and physical PRG banks 00–31 each 8192/0 classified/unknown. Only bank 30 changed, to 6037 code and 2155 data including the exception.

[R1-C465](redirect/r1/review.md) remains structurally unresolved. The $60 at physical [0x3C475,0x3C476), fixed $C465 in [2n,2n+1,30,31], could be a separate RTS or a spare byte. Queue cleanup already returns at $C464 and WaitVideo starts at $C466. Prior direct, indirect and stacked transfer checks found no supported entry, and no pattern establishes padding. No new execution or reachability claims. Preserve the blocked lead unless distinguishing evidence emerges.

State and export matched verified pass-001c before annotation. Unique physical coverage including the header gave exactly the authorized complement. map.load and map.validate succeeded, followed by map.annotate, validation, save and export. Only the new region and next_id changed. State, export and [checkpoint](../maps/pass-002.json) match the [verification digest](pass-002-verification.json). Rebuild byte-identical, input SHA-256 unchanged. Prior editorial work covers pass-001c. [Toolkit report](toolkit-issues.md) unchanged, no toolkit issues found.

## Round 2 · Commentary handoff · pass-002

Coordinator reported 100.00% with the one-byte exception before commentary. No ready leads consumed or produced in either phase. [Commentary](../commentary/progress.md) preserved the complete prior tree under analysis/round-1/commentary, reconciled the changed physical entry and retained 695 unchanged reviews. All 696 entries and 1064 spans reviewed, [reading copy](../commentary/reading-after.asm) refreshed and [verification](../commentary/verification.json) byte-identical. Only the three lines introducing the fallback changed in game.asm. No readability backlog or new structural evidence. Redirect closure limited to checking the existing R1-C465 disposition under the exception.

## Round 2 · Redirect closure · pass-002

Checked [pass-002](../maps/pass-002.json) by physical offset. The map covers 262160/262160 bytes with residuals `[]`. Excluding region 696 leaves exactly `[[246901,1]]`. This user-authorized generic Manual Data byte has confidence zero and unknown meaning.

[R1-C465](leads.json) remains blocked. The [accepted review](redirect/r1/review.md) still applies. Cleanup returns at $C464, WaitVideo starts at $C466 and neither transfer evidence nor layout distinguishes a separate RTS from a spare byte at fixed $C465. No structural or execution claim follows from the exception. No ready leads or pending experiments. Proceed to final editorial review and verification.

## Round 2 · Terminal handoff under the user exception · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Structural evidence and exception](r2-report.md) account separately for 262159 evidence-backed bytes and one Manual Data byte at [[246901,1]]. All 695 prior annotations match pass-001c exactly. [R1-C465](leads.json) still has no proven role. Redirect proposed and accepted zero additional bytes, with no new leads or experiments. Final acceptance used pass-002 unchanged.

Store and portable map validation passed. The live and frozen state and map match the [verified checkpoint](pass-002-verification.json). [Editorial findings](../commentary/progress.md), [strict audit](../commentary/audit.json), [fresh rebuild](../commentary/verification.json) and [reading copy](../commentary/reading-after.asm) agree with current source. Independently matched every inventory range and kind, all code byte coverage by reviewed units, source hashes and reading copy expansion. Both rebuilds are byte-identical to the unchanged input. [Toolkit report](toolkit-issues.md) records no toolkit issues found.

[Archive options](../archive-options.json) retain the exception, both disassembly handoffs, prior redirect evidence and prior commentary conclusions. Only superseded instruction copies are omitted from the additional Markdown selection. Checked the NES profile against [gameplay sources](gameplay.md), including Nintendo Life for the US year and the manual for Percy and Praise. All Markdown accounted for under the archive selection rules. No archive, publication, cleanup or toolkit change performed.
