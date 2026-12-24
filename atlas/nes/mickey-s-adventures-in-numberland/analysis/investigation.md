# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly evidence — pass-001

No incoming leads. See scenarios.json for milestones. Each comma step specifies frame count and full port 1 buttons array (empty unless listed), + enables trace for that step, all subsequent steps reassert inputs. d1/play.py uses max_operations 100000000 and 150s per call, except initial 180 after reset 30s. Zero detail capacity deliberately drops details. Totals and retained contexts in d1/*.json include all previous branches. No aggregate drops. Count unique physical starts instead of trace.summary which separates artificial provenance. No trace replay claimed. Failed direct dispatcher entered invalid CPU space, exclude new starts in molds versus victory. Successful alternative runs NMI disable at E080 before mode entry to avoid old map interrupt while switching banks. PC contracts from E080 RTS and FD97 mode thunk, $066B compare 11 at physical 1BDF7, $055E wait. Map pointer derived from CB7A+8 and CF0A reads node+3, computes $215 = 4*area+cleared+2 if harder. Timer and exit at EC0E and EAE1, matching C51A writes. No natural ending inference.

d1/classify.py natural victory thanks records decisions in d1/starts.json via build.py. Keys are decimal physical offsets with PC, effective slots, source (capture stem or predecessor file offset). For static views only resolving slot and established fixed-bank invariants required. 3723 natural plus 198 artificial-only distinct observed instruction starts, 9628 total classified starts. Validated vectors E000 reset SEI CLD and PPU waits, E091 IRQ disable and NMI indirect $24, E08E IRQ via $26. Static discover_context from reset slots 0,1,14,15 and vectors produced 15 hypotheses, stops on mapper uncertainty and indirect jumps. Extended using observed aliases and local official flow with branch, direct calls, absolute jumps, returns and dispatch barriers. No opcode/ownership conflicts. MMC3 $40 set at startup, $ED2A via X >= C0 selects R6 at C000 else R7 at A000, mirrored $54/$55. Fixed $8000 bank 14 and $E000 bank 15 after setup. Mode 0–16 table FD07 to FD29 supported by ASL/TAY and JMP ($275), matching bank thunks with immediate bank and target high byte, gameplay and demo exceptions. Other dispatch slices bounded by repeated entries and adjacent code/format changes with coherent destination routines, e.g. C084 indexed by $440 to JMP ($06), F176/F1E4 sprite handlers via $18, E9A6 and bank 13 D16F/D1D7/D24F/D2C7 via $275, EE78 via $6D, interrupt words E068/E074. $9436 five sample decoder addresses lead to related $4011 loops, no assumption all 3-bit values valid.

Physical data bounds and reasons in maps/pass-001.json. For generic areas inspected slot references, bank seams and competing instruction runs with d1/probe.py and check.py. Correlated sample-like variation banks 0–4 and repetitive grids 5–8,10,12 interrupted by separately isolated handlers. Header and CHR lengths from inspect. Excluded code-like run at 12B23, isolated 11D1B and FD8B transitions. Format details unresolved.

Remaining half-open physical gaps in d1/gaps.json. Redirect should inspect bank 8 BD0B entry using special-number route, $1AC94–1B16F final slideshow and adjacent text (WAY TO GO visible around 1B020, inspect control markers and CC3B continuation), 13A20–13C78 update routines, 16D20 via 16E07 node table, bank14 mapper call fallthroughs incl 1C6BB, fixed-bank motion and sprite tails. Need exact call/return and record boundaries beyond direct edges. No rejection of static evidence. No further routine play needed without new targets.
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

## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This total includes the user's four-byte exception. Evidence supports 262156 bytes (24687 code, 237469 non-code). All 739 prior regions remain identical. The [pass-002b map](../maps/pass-002b.json), state and export matched before the edit. A physical coverage scan excluding Unknown found exactly [[123037,1],[124337,1],[125008,1],[125017,1]] in fixed PRG 15. Only these received user-authorized generic Data via map.annotate (IDs 740–743, Manual, confidence zero, no labels or views). Their meaning and code versus data status remain unknown. [Prior review](redirect/r2/review.md) leaves a possible RTI at 0x1E09D without an established frame, a possible second RTS at 0x1E5B1 without a branch selecting it and possible spare exits or separators at 0x1E850 and 0x1E859. No new research, gameplay or reachability claim. All six [leads](leads.json) remain verified. Of 10888 instruction starts, 3723 were observed naturally and 349 only in artificial scenarios.

Per-bank counts above for pass-002b carry forward unchanged except PRG 15 now has 6939 code, 1253 Data including four manual bytes and zero unknown. Every PRG and CHR bank has 8192 classified and zero unknown. All 16 header bytes remain classified.

Validated before and after annotation. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) agree on SHA256 f97e946f74dde0e5f57c4e302059f93f3a10f5e5fe30d0f89b8c3be5c227dabb. [Generated source](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json) against unchanged input. [No toolkit issues found](toolkit-issues.md). Disk 22 GiB free, scratch absent. Ready for commentary refresh on pass-003 under the exception.
