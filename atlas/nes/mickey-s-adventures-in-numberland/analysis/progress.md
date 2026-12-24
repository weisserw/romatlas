# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace d59b3a0f…9dac, no checkpoint or leads. Inspection and baseline pending. Disk 22 GiB free, scratch absent.

## Round 1 disassembly handoff — incomplete

ROM classification: 98.39% (257927 / 262160 bytes classified; 4233 bytes unknown).
666 regions with evidence. 21910 code, 236017 non-code. {'Static': 249316, 'Observed': 8611}
PRG | code | non-code | unknown
---|---:|---:|---:
0 | 0 | 8192 | 0
1 | 0 | 8192 | 0
2 | 0 | 8192 | 0
3 | 0 | 8192 | 0
4 | 0 | 8192 | 0
5 | 0 | 8192 | 0
6 | 0 | 8192 | 0
7 | 313 | 7844 | 35
8 | 0 | 7694 | 498
9 | 1526 | 5752 | 914
10 | 709 | 7483 | 0
11 | 3139 | 4703 | 350
12 | 568 | 7618 | 6
13 | 3483 | 3462 | 1247
14 | 6020 | 1832 | 340
15 | 6152 | 1197 | 843

Header 16 non-code. CHR banks 0–15 each 8192 non-code. No unknown bytes in those sections.

Baseline and pass-001 validated and rebuilt byte identical, ROM SHA256 d59b3a0f87643d55878e232a1981455a9a039328bdb9a29ac4e848c5187f9dac. [Verification](pass-001-verification.json) · [map](../maps/pass-001.json) · [source](../generated/pass-001/game.asm) · [state](state.json). No incoming leads. 3723 natural and 198 artificial-only accepted execution starts, distinct from structural coverage. [Investigation](investigation.md) and [scenarios](scenarios.json) cover Normal city, patched Pete's Hideout and congratulations screen, failed dispatcher excluded. Next full commentary review then redirect on [45 residual intervals](d1/gaps.json), especially bank 13 slideshow text and bank 8 special-number handlers. No editorial completion claim. [Toolkit issues](toolkit-issues.md) — no toolkit issues found. Disk 22 GiB free, no scratch, d1 evidence 21 MiB.

## Round 1 — commentary active

Input pass-001. No lead IDs consumed or produced in disassembly. Verified 666 disjoint regions, 257927 classified.

## Round 1 commentary handoff

Current-source readability complete for pass-001, all 711 entries including boundary explanations for 45 unknown intervals. Review and fresh byte-identical verification in [commentary progress](../commentary/progress.md) and [c1/verification.json](c1/verification.json). Reading copy refreshed. No classification changes or editorial audit. Redirect questions in [uncertainties](../commentary/uncertainties.md) include indexed puzzle, map and split palette records plus mapper and callback continuations. No incoming lead IDs. Remaining 4233 unknown bytes in [d1/gaps.json](d1/gaps.json).

## Round 1 — redirect active

Input pass-001 and reviewed commentary. No prior lead IDs. Review remaining progression before terminal disposition.

## Round 1 redirect handoff — pass-001 unchanged

45 gaps, 4233 bytes unknown. No incoming leads. Six ready proposals for independent disassembly totaling 4229 bytes, zero accepted here. See [leads](leads.json), [exact ledger](redirect/r1/ledger.json) and [contracts, rejection review and routes](redirect/r1/review.md). Replaced local flow stops with mapper return constraints, script callback decoding, full record checks and closed helper contracts. Shortened interrupted game routes with early clean snapshot and E080 RTS to known thunks. Confirmed credits, puzzle and Space Center artificially, see [scenarios](scenarios.json). No distinct boss contract established. Four one-byte candidates at 1E09D,1E5B1,1E850,1E859 lack independent evidence beyond plausible spare returns. Review each proposed slice independently, including short helpers. No toolkit changes. 22 GiB free, scratch absent.

## Round 2 — disassembly active

Input pass-001. Round 1 produced r1-screen, r1-chooser, r1-indexed, r1-closing, r1-script and r1-helpers for independent review.

## Round 2 disassembly handoff — incomplete, pass-002b

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).
739 regions with evidence. 24687 code, 237469 non-code. {'Static': 253217, 'Observed': 8939}
PRG | code | non-code | unknown
---|---:|---:|---:
0 | 0 | 8192 | 0
1 | 0 | 8192 | 0
2 | 0 | 8192 | 0
3 | 0 | 8192 | 0
4 | 0 | 8192 | 0
5 | 0 | 8192 | 0
6 | 0 | 8192 | 0
7 | 348 | 7844 | 0
8 | 453 | 7739 | 0
9 | 1991 | 6201 | 0
10 | 709 | 7483 | 0
11 | 3474 | 4718 | 0
12 | 568 | 7624 | 0
13 | 3857 | 4335 | 0
14 | 6348 | 1844 | 0
15 | 6939 | 1249 | 4

Header 16 non-code. CHR banks 0–15 each 8192 non-code. No unknown bytes in those sections.

[Verified byte-identical](pass-002b-verification.json) against d59b3a0f87643d55878e232a1981455a9a039328bdb9a29ac4e848c5187f9dac. [Map](../maps/pass-002b.json) · [source](../generated/pass-002b/game.asm) · [state](state.json). Earlier pass-002 checkpoint retained. Corrected its C40B reference to C40A (physical 1241A, C40B is operand) via map.annotate id 675 and revalidated. All 666 prior regions retained. [Six verified leads](leads.json), 4229 bytes accepted. No retry without contrary evidence.

* r1-screen — 1061 bytes. Stage and stream calls map 9 before DA10 and DA7B. Panel sources 128 bytes apart match two 64-byte loops.
* r1-chooser — 498 bytes. Rows contain 5,10,15 bytes exactly with matched XY and response pointer sets. JSR and clamp paths close without a known mode caller.
* r1-indexed — 373 bytes. Masked glyph index at C40A, four map actor triples and CD10 readback loops support indexed boundaries. Zero runs generic only.
* r1-closing — 1243 bytes. Nine page streams parsed to next start except extra 00 at 1AF1B split as generic. Two line streams end exactly.
* r1-script — 1018 bytes. 26 callback operands checked against code starts. Bank 9 wrappers preserve A, motion index wraps match delta lengths. CB98 remains generic.
* r1-helpers — 36 bytes. 819B shares split planner return after frame wait. E51E writes exit latch between routines. Both F97A and F98E balance saved mapping. Actual callers unresolved.

[Review](redirect/r1/review.md) and [ledger](redirect/r1/ledger.json) supply physical boundaries and slot conditions. [Independent checks](d2/verify.py) and [decoded candidates](d2/check.log) confirm 184 direct/relative targets and five additional mapped calls. 1260 new starts, 151 observed in artificial contexts only (328 bytes). Total 10888 classified starts, 3723 natural observed and 349 artificial-only. Reused [scenarios](scenarios.json) including city, Hideout, Space Center, number puzzle and staff roll, with no aggregate loss on r1 captures. No new execution or normal reachability claim. No distinct boss selector established and no useful connection from longer gameplay to remaining returns.

[Four residuals](d2/gaps.json) in fixed PRG 15. Rechecked local disassembly against [audit](redirect/r1/audit.log). RTI 1E09D has interrupt neighbors but no matching vector or established stack path. Branches converge at the first RTS before 1E5B1, unlike distinct entries at CB7F. Paired 1E850 and 1E859 follow terminal jumps, compatible with duplicated spare exits or separators. No format or independent entry resolves them. Review only with new structural evidence such as a repeated template with established return role. Next refresh commentary on pass-002b then redirect. Old commentary unchanged. [Toolkit issues](toolkit-issues.md) — no toolkit issues found. Disk 22 GiB free, scratch absent.

## Round 2 — commentary active

Input pass-002b. Six leads consumed in disassembly, no new IDs. Current map digest matches checkpoint.

## Round 2 commentary handoff — pass-002b

[Current readability complete](../commentary/progress.md). Preserved [round one](round-1/commentary/) and compared every carried interval. Reviewed 743 entries including four explained unknown bytes. Covered all 10888 instructions and classified data, including map window transfers, stage drawing, chooser, closing pages and script callbacks. [Byte-identical verification](c2/verification.json) passed and reading-after.asm refreshed. No new structural lead or toolkit issue. [Uncertainties](../commentary/uncertainties.md) include caller gaps and the four fixed-bank singletons. Whole-ROM classification remains incomplete. Editorial audit reserved. Next phase is redirect.

## Round 2 — redirect active

Input pass-002b, refreshed commentary. Assess four singletons against newly accepted controls and documented alternatives.

## Round 2 redirect handoff — pass-002b

[Rejection review and ledger](redirect/r2/review.md), [controls](redirect/r2/test.log), [leads](leads.json). No added or changed leads, all six verified. Compared all classified PRG return templates, indirect dispatch and stacked addresses. New chooser controls have local exit joins. Neither push handler has an equivalent guard. No supported new classification or remaining actionable test. 262156/262160 unchanged, unknown physical 1E09D, 1E5B1, 1E850, 1E859, one byte each. Prior [progression](scenarios.json) covers later play and credits, no new runtime trial. Incomplete pending coordinator review. No toolkit issues found.

## Coordinator review and final editorial acceptance in progress

Accepted round 2 redirect exhaustion on pass-002b after inspecting [the reasoning](redirect/r2/review.md), [comparison code](redirect/r2/test.py), [output](redirect/r2/test.log), [installed vectors](redirect/r1/audit.log), input bytes and corresponding source. The E074 words and IRQ updates give no bare RTI destination, while the frame handler has additional saves. A clean interrupt frame remains possible elsewhere. At E5A1 the slope selectors skip to E5A2 and all three guards select E5A0, unlike the separate exit at EB36. Floor words select both push bodies but the shared jump retains no local return address. Unlike guarded chooser jumps and explicit jumps to 9532 and 9548, no structure selects either ninth byte. Copied separators and copied epilogues both explain the symmetry. The accepted standalone helpers perform multi-instruction work under independent calling constraints. The four isolated bytes have no analogous contract or positive data evidence. No useful corrected test remains. Earlier progression review and zero-drop route summaries include staff roll and later play. Boss contact unconfirmed. No classification changes. Next final commentary acceptance only.

## Terminal handoff — round 2, pass-002b, classification incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Rounding hides four one-byte intervals in fixed bank 15 at physical 0x1E09D, 0x1E5B1, 0x1E850 and 0x1E859. The [rejection review](redirect/r2/review.md) and coordinator decision above close this investigation. 24687 code bytes, 237469 non-code bytes. All six [leads](leads.json) verified, none pending. No new execution in final acceptance. See [scenarios](scenarios.json) for artificial routes.

[Checkpoint](pass-002b-verification.json), [current map](../maps/current.json), internal state and both frozen commentary inputs agree on map SHA256 fd5685312c6126dfea6a8095bc80856a763d0f16a24037dc1333ed4b03565c4b. [Final editorial audit](../commentary/audit.json) passed for 743 entries and 937 unit slices. [Verified](../commentary/verification.json) byte-identical to unchanged input. Checked live source digests and [reading copy](../commentary/reading-after.asm) against current source. See [commentary handoff](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md).

[Archive options](../archive-options.json) retain both redirect plans and reviews plus prior commentary conclusions. Only superseded instruction copies omitted from the additional documents. No archive, publication or cleanup performed. Disk 22 GiB free, scratch absent. [No toolkit issues found](toolkit-issues.md).

## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This total includes the user's four-byte exception. Evidence supports 262156 bytes (24687 code, 237469 non-code). All 739 prior regions remain identical. The [pass-002b map](../maps/pass-002b.json), state and export matched before the edit. A physical coverage scan excluding Unknown found exactly [[123037,1],[124337,1],[125008,1],[125017,1]] in fixed PRG 15. Only these received user-authorized generic Data via map.annotate (IDs 740–743, Manual, confidence zero, no labels or views). Their meaning and code versus data status remain unknown. [Prior review](redirect/r2/review.md) leaves a possible RTI at 0x1E09D without an established frame, a possible second RTS at 0x1E5B1 without a branch selecting it and possible spare exits or separators at 0x1E850 and 0x1E859. No new research, gameplay or reachability claim. All six [leads](leads.json) remain verified. Of 10888 instruction starts, 3723 were observed naturally and 349 only in artificial scenarios.

Per-bank counts above for pass-002b carry forward unchanged except PRG 15 now has 6939 code, 1253 Data including four manual bytes and zero unknown. Every PRG and CHR bank has 8192 classified and zero unknown. All 16 header bytes remain classified.

Validated before and after annotation. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) agree on SHA256 f97e946f74dde0e5f57c4e302059f93f3a10f5e5fe30d0f89b8c3be5c227dabb. [Generated source](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json) against unchanged input. [No toolkit issues found](toolkit-issues.md). Disk 22 GiB free, scratch absent. Ready for commentary refresh on pass-003 under the exception.

## Round 3 commentary handoff — pass-003

[Current readability complete](../commentary/progress.md). Preserved [round 2](round-2/commentary/) and reconciled 743 intervals and 937 unit slices. Four Manual Data headers now identify the exception. Their meanings and code versus data remain unresolved. No new lead or deferred readability work. [Verification](c3/verification.json) matched all 262160 bytes and reading-after.asm was refreshed. Ready for redirect. Editorial audit pending.

## Round 3 redirect handoff — pass-003

[Closure review](redirect/r3/review.md) confirms the accepted round 2 premises remain unchanged. 262160/262160 mapped, zero Unknown, including four user-authorized Manual Data exceptions with unresolved structural roles and meanings. All six [leads](leads.json) verified, none added or changed. No new investigation or gameplay. Ready for coordinator final audit.

## Round 3 terminal handoff under the authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-003](pass-003-verification.json) is the final checkpoint for disassembly, commentary, redirect and acceptance. Evidence supports 262156 bytes. The four Manual Data bytes at physical [[123037,1],[124337,1],[125008,1],[125017,1]] exhaust the user-authorized exception. Whole-ROM structural proof remains incomplete. The [retained conclusions](investigation.md) and [closure review](redirect/r3/review.md) preserve the ambiguity. Checked the earlier vector assignments, branch controls and local exits against the source. The annotations change none of those constraints. No new execution. No leads consumed or produced this round. r1-screen, r1-chooser, r1-indexed, r1-closing, r1-script and r1-helpers remain verified in the [ledger](leads.json).

Validated the [store](state.json) and [map](../maps/current.json) with the configured binary and compared both with the checkpoint and both frozen inputs. All five match. The [strict editorial audit](../commentary/audit.json) passed for 743 regions and 937 unit slices. Both the checkpoint and [commented source](../commentary/progress.md) rebuilt byte-identically. Verified current source digests and [reading copy](../commentary/reading-after.asm). No pending review.

[Archive options](../archive-options.json) retain the fallback, publication profile, all redirect reviews and prior commentary handoffs. All 24 Markdown files accounted for under the archive script contract. Only six old instruction copies explicitly omitted. No archiving, publication or cleanup. Disk 22 GiB free, scratch absent. [No toolkit issues found](toolkit-issues.md).
