# Disassembly progress

Initial status at workspace creation, before baseline and classification. See the final handoff below.

## Round 1 — disassembly active

Input is the initialized mapper 66 workspace, no checkpoint or incoming leads. Baseline, analysis and verification pending.

Baseline inspected and rebuilt byte-identically ([report](baseline-verification.json)). Title identified as Gumshoe. GxROM contexts G0–3 each map [4g,4g+1,4g+2,4g+3]. CPU $E700 reset initializes $3C/$3D, writes a matching latch byte and dispatches through $14 to G3:$E730. G0–2 instead contain the latch matrix at $E730. Title input restriction and experiment notes in gameplay.md. No incoming leads.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (163855 / 163856 bytes classified; 1 bytes unknown).

Physical offset $1884D remains unknown despite rounding. 52,446 code, 111,409 non-code (56,474 Data, 475 Text, 21,692 Padding, 32,768 Image). The 608 annotated regions all have evidence, 129 have initial labels. Full source commentary and editorial review pending. [Internal store](state.json), [current export](../maps/current.json), [checkpoint map](../maps/pass-001.json), [assembly](../generated/pass-001/game.asm) and [verification](pass-001-verification.json). Internal map.validate and stock validation passed. The fresh ca65 rebuild matched all 163,856 bytes, SHA-256 f62529ff98015d8feb6b7288200a4d8a3acfd2fbcbb90ce0b4a6379be342f38a. Baseline also [matched](baseline-verification.json).

[Execution counts](r1/counts.txt) are independent of Static annotations. 719 unique naturally fetched ROM starts covering 1,480 instruction bytes. Union including artificial sessions 8,118 starts covering 16,795 bytes. All agree with independently traced structural boundaries. [Scenarios](scenarios.json) include normal title/attract, all four active phases, partial final encounter, thanks text and game over. [Toolkit report](toolkit-issues.md) has one missing feature, NES-01 Zapper support, no bugs recorded or classification blocker. No incoming leads. The one remaining question concerns an isolated $60 after the demo request array. See [investigation](investigation.md) and [gap inspection](r1/gaps.txt).

| Storage | Code | Data incl. text, padding and image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 6970 | 1222 | 8192 | 0 |
| PRG 1 | 1323 | 6869 | 8192 | 0 |
| PRG 2 | 2806 | 5386 | 8192 | 0 |
| PRG 3 | 2731 | 5461 | 8192 | 0 |
| PRG 4 | 6979 | 1213 | 8192 | 0 |
| PRG 5 | 2357 | 5835 | 8192 | 0 |
| PRG 6 | 2035 | 6157 | 8192 | 0 |
| PRG 7 | 2731 | 5461 | 8192 | 0 |
| PRG 8 | 6647 | 1545 | 8192 | 0 |
| PRG 9 | 3705 | 4487 | 8192 | 0 |
| PRG 10 | 2995 | 5197 | 8192 | 0 |
| PRG 11 | 2731 | 5461 | 8192 | 0 |
| PRG 12 | 3209 | 4982 | 8191 | 1 |
| PRG 13 | 2050 | 6142 | 8192 | 0 |
| PRG 14 | 361 | 7831 | 8192 | 0 |
| PRG 15 | 2816 | 5376 | 8192 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |

Execution scripts and handoff notes are in [r1](r1/) and [gameplay](gameplay.md). The longer attract attempt stopped at frame 795 before recording the requested trace, and the extended phase batch after the G2 branches. Both were superseded by shorter completed captures in attract.py and late.py. Only completed windows enter the counts. No event detail was retained at capacity zero, and all recorded aggregate drop counters were zero. At handoff 24 GiB free, 52 KiB scratch.

## Round 1 — commentary active

Input pass-001, byte-identical. No ready leads consumed or produced. R1-883D deferred to redirect. Full current-source review pending.

## Round 1 — commentary handoff

Pass-001 [current-source review](../commentary/progress.md) covers all 609 regions and 1,930 named units across four PRG windows, header and CHR. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json) and [fresh verification](../commentary/verification.json). All 163,856 bytes matched the input. No unreviewed classified ranges or new toolkit issues. Editorial audit pending. [R1-883D](../commentary/uncertainties.md) at physical $1884D is unchanged and ready for redirect investigation. No incoming or newly classified leads.

### Round 1 commentary handoff and redirect start

Pass-001 unchanged. [Commentary handoff](../commentary/progress.md) covers all 609 regions including one explained unknown and 1,930 units. [Verification](../commentary/verification.json) and direct ROM comparison passed, reading copy refreshed. No new leads. Editorial acceptance reserved for final handoff. Redirect active on R1-883D and [related questions](../commentary/uncertainties.md), using pass-001.

### Round 1 redirect — pass-001 incomplete, coordinator review pending

[Plan](redirect/r1-883d/plan.md), [comparison](redirect/r1-883d/compare.txt), [rejection review and handoff](redirect/r1-883d/review.md), [leads](leads.json). No ready leads, no proposed or accepted bytes. Exact complement [$1884D,$1884E) G3 $883D [12,13,14,15] remains ambiguous between orphan RTS and noncode. Comparing parallel request paths, stack and dispatch contracts, indexed readers, analogous returns and repeated sequences found no distinguishing evidence. No actionable alternate structure or classification conflict. Incomplete 163,855/163,856. Map, state, source and verified checkpoint unchanged. [Current-source review](../commentary/progress.md) complete and [prior verification](../commentary/verification.json) matched all bytes. No rebuild needed during research. Editorial acceptance pending.

[Gameplay](gameplay.md) now includes the initialized boss, simulated damage, ending composition and return. [Trace audit](redirect/r1-883d/coverage.txt) added 364 artificial starts, bringing the combined total to 8,482 starts covering 17,577 bytes, with no disagreement. Aggregate drops zero, detail discarded by design. [Toolkit report](toolkit-issues.md) remains one missing feature NES-01, no bugs or classification blockers. Scratch 52 KiB, 24 GiB available. No unfinished productive frontier or unchanged replay recommended.

## Round 1 final handoff — terminal incomplete

ROM classification: 100.00% (163855 / 163856 bytes classified; 1 bytes unknown).

[Pass-001](../maps/pass-001.json) remains the final checkpoint, identical to [current](../maps/current.json). The rounded percentage includes 52,446 code and 111,409 non-code bytes, with one unknown in PRG 12. No incoming or outgoing ready [leads](leads.json). R1-883D was investigated and retained as unknown. The [redirect review](redirect/r1-883d/review.md) and [comparison](redirect/r1-883d/compare.txt) were checked against G3 ROM bytes and the current source, including the inline dispatcher, demo table, frame wait and independent return sites.

At G3 $881F the call goes to $883E. The mask and transfer to Y select precisely the four bytes starting at $8839. The tail jump goes to $AB10 and returns at $AB1E. No stack continuation points into the gap. The $8348 stub has two explicit selectors and $86CE has a branch, while $8700 demonstrates that the transfer sequence alone does not imply a return stub. This distinguishes their positive code evidence from the isolated $60 at file $1884D. The mask only bounds one reader. It supplies no affirmative evidence for a spare data byte. Unlike the repeated descending G1 values or the G2 pair fenced by an independent routine, this byte can stand alone as a complete return. Neither a specific table extension nor generic non-code is justified. Only an independent entry, range use or distinguishing layout analogue would warrant reopening. The new encounter traces resolve gameplay questions without bearing on this byte. No further actionable method emerged.

[Current commentary](../commentary/progress.md) passed [final audit](../commentary/audit.json), with 609 regions, 1,930 units, a refreshed [reading copy](../commentary/reading-after.asm) and a [byte-identical rebuild](../commentary/verification.json). See [editorial findings](../commentary/editorial-audit.md) and [limitations](../commentary/uncertainties.md). [Scenarios](scenarios.json) cover four phases, an initialized boss, ending and return with artificial shortcuts. Natural starts remain 719, combined starts 8,482. [NES-01](toolkit-issues.md) is one missing feature, no bugs or workflow blockers.

[Archive options](../archive-options.json) select both additional Markdown records, the redirect plan and review. The other final Markdown files are covered by the toolkit defaults. No disposable Markdown required omission. US title and year evidence is in [gameplay](gameplay.md). No archive, publication or cleanup was performed. At handoff 24 GiB free, 52 KiB scratch.

## Round 2 disassembly — pass-002, user-authorized exception

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

The map includes 163,855 evidence-backed bytes and one Manual byte. Evidence alone leaves one role unresolved. The restored pass-001 state and current map matched the checkpoint. The exact physical complement was `[[100429,1]]`, file [$1884D,$1884E), PRG 12, G3 $883D with banks [12,13,14,15]. By explicit user authorization, map.annotate added only region 609 as unlabeled generic Data of unknown meaning. The [R1-883D review](redirect/r1-883d/review.md) still leaves $60 ambiguous between an orphan RTS and noncode. No new research, execution or ready leads.

All 608 Static regions are unchanged. Totals are 52,446 code and 111,410 non-code including 56,475 Data. Only PRG 12 changes in the Round 1 table above, now 3,209 code, 4,983 non-code, 8,192 mapped and zero gaps. [Execution](redirect/r1-883d/coverage.txt) remains 719 natural starts and 8,482 combined starts covering 17,577 bytes including artificial routes.

Internal and stock validation passed. [State](state.json), [export](../maps/current.json) and [pass-002](../maps/pass-002.json) match. [Fresh assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). Commentary handoff pending. [NES-01](toolkit-issues.md) remains one missing feature, no reported bugs or blockers. Free space 24 GiB, scratch 52 KiB.

## Round 2 commentary active — pass-002

Preserved the complete [pass-001 commentary](round-1/commentary/progress.md). Both frozen inputs differ only by the Manual region and next ID. Fresh baseline verified. R1-883D requires a revised boundary note. No ready leads consumed or produced.

## Round 2 commentary handoff — pass-002

[Current-source readability](../commentary/progress.md) and [editorial review](../commentary/editorial-audit.md) complete. [Audit](../commentary/audit.json) passed 609 regions and 1,930 units with a fresh [byte-identical rebuild](../commentary/verification.json) of all 163,856 bytes and checked [reading copy](../commentary/reading-after.asm). All previous line references retained. The [manual byte](../commentary/source/game.asm#L32070) at file $1884D remains ambiguous between an isolated RTS and noncode. [Limitations](../commentary/uncertainties.md) retained. No deferred source, incoming or outgoing ready leads, new toolkit issues or map edits.

## Round 2 redirect closure — pass-002

[Pass-002](../maps/pass-002.json) matches [current](../maps/current.json). All 163,856 bytes are mapped, including one user-authorized Manual Data byte. The [source](../commentary/source/game.asm#L32044) differs from [pass-001](round-1/commentary/source/game.asm#L32044) only in that byte’s designation, note and label. The two-bit index excludes G3 $883D from this lookup, and the call targets $883E. The [R1-883D review](redirect/r1-883d/review.md) still leaves an isolated RTS and noncode plausible at file $1884D, banks [12,13,14,15]. No independent entry, consumer or distinguishing layout emerged.

The [commentary handoff](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md) reveal no new structural conflict or actionable follow-up. Zero gaps, no [ready leads](leads.json), no additional experiments or map changes during redirect.

## Round 2 terminal handoff — pass-002 accepted with one manual exception

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).

[Pass-002](../maps/pass-002.json) closes the map under the explicit user exception for `[[100429,1]]`. Structural evidence accounts for 163,855 bytes. The remaining $60 at G3 $883D is Manual Data of unknown meaning. The [prior review](redirect/r1-883d/review.md) and [comparison](redirect/r1-883d/compare.txt) still allow an isolated return or noncode. The four-request reader and independent initializer establish boundaries only. No new execution or [ready leads](leads.json). [Gameplay coverage](scenarios.json) includes artificial shortcuts because [NES-01](toolkit-issues.md) prevents natural Zapper input.

The validated [state](state.json), [export](../maps/current.json), checkpoint and frozen commentary inputs match byte for byte. The [checkpoint rebuild](pass-002-verification.json) and [reviewed assembly rebuild](../commentary/verification.json) match the unchanged input. [Strict audit](../commentary/audit.json) and the archive script’s editorial status check passed all 609 regions and 1,930 units. The [reading copy](../commentary/reading-after.asm) matches the [source](../commentary/source/game.asm). No pending source review.

[Archive options](../archive-options.json) retain the fallback, original Gumshoe profile, redirect plan and review, and three historical commentary reports. Only duplicate round-1 instructions are excluded from document selection. All 18 Markdown files are accounted for. No archive, cleanup or publication performed. Free space 24 GiB, scratch 52 KiB.
