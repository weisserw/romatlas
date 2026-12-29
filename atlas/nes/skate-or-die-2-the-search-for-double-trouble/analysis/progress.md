# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace without baseline or leads. Output checkpoint and verification pending.

Baseline checked by inspect and baseline, byte-identical [report](baseline-verification.json). Empty initialized state loaded. Reset at C4B3 in effective banks [0,1,30,31] selects PRG pair 10/11 then jumps to A091. Adventure title and opening video reached by normal input, see [routes](d1/routes.log). Traces use small sampled windows with retained aggregate contexts. Map work pending.

Controller-only traces now include the Rad Pack, four levels and half-pipe. Separate artificial traces exercise the Warehouse boss and permit room and the ending to half-pipe transition. [Room breakpoint](d1/room.log) confirmed effective pair 16/17 before either room edit. [Vector discovery](d1/vectors.json) and a local graph review extended sampled fetches through related handlers, preserving indirect table boundaries. Internal state still at initialized checkpoint before annotation.

### Round 1 disassembly checkpoint — incomplete

[Pass-001 report](pass-001-verification.json) verified byte-identical. Internal state validated, [export](../maps/current.json) matches [checkpoint](../maps/pass-001.json). [Handoff](d1/handoff.md) and [investigation](investigation.md) describe evidence, unresolved isolated returns, short jumps, and the title loop tail. No incoming leads. [Scenarios](scenarios.json) include controller-only later levels and ramp, separate edited boss, permit and ending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary next.

ROM classification: 99.99% (393200 / 393232 bytes classified; 32 bytes unknown).

58050 code and 335150 non-code bytes. All 1148 regions have structural evidence, 75 labels. No editorial review yet. Sampled 5874 distinct PRG instruction starts covering 12916 bytes, 11342 controller-only and 1574 additional bytes seen only after RAM edits.

| Physical unit | Code | Data incl. text, graphics, padding | Unknown | Sampled code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 7199 | 993 | 0 | 2317 |
| PRG 1 | 6316 | 1872 | 4 | 1644 |
| PRG 2 | 2185 | 6006 | 1 | 1229 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 1506 | 6686 | 0 | 1018 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 1283 | 6909 | 0 | 180 |
| PRG 11 | 1958 | 6227 | 7 | 642 |
| PRG 12 | 6111 | 2081 | 0 | 934 |
| PRG 13 | 1976 | 6216 | 0 | 181 |
| PRG 14 | 7269 | 915 | 8 | 0 |
| PRG 15 | 5198 | 2992 | 2 | 0 |
| PRG 16 | 13 | 8179 | 0 | 0 |
| PRG 17 | 1036 | 7156 | 0 | 297 |
| PRG 18 | 128 | 8064 | 0 | 0 |
| PRG 19 | 0 | 8192 | 0 | 0 |
| PRG 20 | 128 | 8064 | 0 | 0 |
| PRG 21 | 1394 | 6798 | 0 | 28 |
| PRG 22 | 128 | 8064 | 0 | 0 |
| PRG 23 | 0 | 8192 | 0 | 0 |
| PRG 24 | 128 | 8064 | 0 | 0 |
| PRG 25 | 0 | 8192 | 0 | 0 |
| PRG 26 | 128 | 8064 | 0 | 88 |
| PRG 27 | 0 | 8192 | 0 | 0 |
| PRG 28 | 1499 | 6693 | 0 | 1033 |
| PRG 29 | 0 | 8192 | 0 | 0 |
| PRG 30 | 7269 | 915 | 8 | 2297 |
| PRG 31 | 5198 | 2992 | 2 | 1028 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Remaining physical file ranges, inclusive, in hex. `03229–03229`, `033B6–033B6`, `0349E–0349E`, `034C5–034C5`, `04584–04584`, `160FD–16103`, `1C1E9–1C1EB`, `1D592–1D594`, `1DC82–1DC82`, `1DDB7–1DDB7`, `1EF36–1EF36`, `1EF42–1EF42`, `3C1E9–3C1EB`, `3D592–3D594`, `3DC82–3DC82`, `3DDB7–3DDB7`, `3EF36–3EF36`, `3EF42–3EF42`.

## Round 1 — commentary active

[Disassembly handoff](d1/handoff.md) at pass-001, verified byte-identical. No incoming or outgoing lead IDs. Readability and review pending.

### Round one commentary handoff

[Readability pass](c1/handoff.md) complete on pass-001. [Fresh byte-identical rebuild](../commentary/verification.json), [reading copy](../commentary/reading-after.asm) and [inventory](../commentary/review.json). No map changes. [Structural gaps and uncertainty](../commentary/uncertainties.md) remain for redirect. Final editorial audit pending.

## Round 1 — redirect active

Input pass-001, commentary verified, no lead IDs yet. Investigate 18 intervals.

Redirect r1-exits started on verified pass-001. [Plan](redirect/r1-exits/plan.md) compares epilogue templates, dispatch and timing beyond direct entry search.

Redirect r1-exits complete on pass-001. [Results and residual review](redirect/r1-exits/handoff.md) and [combined leads](leads.json). Full tile pages and RAM stack contract support 11 bytes, local exit and delay comparisons propose 16 more. Four ready IDs R1-TILE, R1-PAIR, R1-CHASE, R1-PCM. No annotations, 32 bytes remain. Independent review next.

## Round 2 — disassembly active

Input pass-001 and four R1 leads above. Preserve commentary until next commentary worker carries review forward.

### Round 2 disassembly • incomplete

[Pass-002](pass-002-verification.json) byte-identical, state validated and matches [checkpoint](../maps/pass-002.json) and current. [Review and handoff](d2/handoff.md), [ranges and evidence](d2/review.txt), [confidence and views](d2/plan.json), [lead history](leads.json). Verified R1-TILE +11, R1-PAIR +6, R1-CHASE +4 and R1-PCM +6, all Static. Reused [progression](scenarios.json), no new execution or patches. Five ambiguous return bytes remain. Commentary next. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

58077 code and 335150 non-code bytes. All 1162 regions have structural evidence, 75 labels. Round 2 commentary pending. Sampled 5874 distinct PRG instruction starts covering 12916 bytes, 11342 controller-only and 1574 additional bytes seen only after RAM edits.

| Physical unit | Code | Data incl. text, graphics, padding | Unknown | Sampled code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 7199 | 993 | 0 | 2317 |
| PRG 1 | 6319 | 1872 | 1 | 1644 |
| PRG 2 | 2185 | 6006 | 1 | 1229 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 1506 | 6686 | 0 | 1018 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 1283 | 6909 | 0 | 180 |
| PRG 11 | 1964 | 6227 | 1 | 642 |
| PRG 12 | 6111 | 2081 | 0 | 934 |
| PRG 13 | 1976 | 6216 | 0 | 181 |
| PRG 14 | 7277 | 915 | 0 | 0 |
| PRG 15 | 5199 | 2992 | 1 | 0 |
| PRG 16 | 13 | 8179 | 0 | 0 |
| PRG 17 | 1036 | 7156 | 0 | 297 |
| PRG 18 | 128 | 8064 | 0 | 0 |
| PRG 19 | 0 | 8192 | 0 | 0 |
| PRG 20 | 128 | 8064 | 0 | 0 |
| PRG 21 | 1394 | 6798 | 0 | 28 |
| PRG 22 | 128 | 8064 | 0 | 0 |
| PRG 23 | 0 | 8192 | 0 | 0 |
| PRG 24 | 128 | 8064 | 0 | 0 |
| PRG 25 | 0 | 8192 | 0 | 0 |
| PRG 26 | 128 | 8064 | 0 | 88 |
| PRG 27 | 0 | 8192 | 0 | 0 |
| PRG 28 | 1499 | 6693 | 0 | 1033 |
| PRG 29 | 0 | 8192 | 0 | 0 |
| PRG 30 | 7277 | 915 | 0 | 2297 |
| PRG 31 | 5199 | 2992 | 1 | 1028 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Remaining physical file ranges, inclusive, in hex. `0349E–0349E`, `04584–04584`, `16103–16103`, `1EF42–1EF42`, `3EF42–3EF42`.

## Round 2 — commentary active

Input pass-002 after four verified R1 leads. Carry pass-001 review and repair RAM stub descriptions.

[Commentary handoff](c2/handoff.md) on unchanged pass-002. All 1167 regions reviewed, RAM stubs corrected, fresh byte-identical verification and reading copy checked. No new lead IDs.

## Round 2 — redirect active

Input pass-002 and five remaining singletons after R1 leads.

Redirect r2-tails underway on pass-002. [Plan](redirect/r2-tails/plan.md) tests skipped epilogues against other singleton roles and transfer boundaries.

Redirect r2-tails [comparison](redirect/r2-tails/test.txt) finds all four distinct singletons after JMP, 53 classified JMP/RTS pairs and no isolated one- or two-byte data islands. A second title entry via WaitPanelInput bypasses TXS. Check whether its JSR frame survives the title RAM sweep and discriminates the foreground case.

[Artificial warm-title route](redirect/r2-tails/warm.txt) reached A099 with stack F0, bytes F6 B8 pointing into the live panel routine. A0F3 remains unobserved. [Scenario](scenarios.json) updated. Rejection premise narrowed to cold entry.

[Redirect r2-tails handoff](redirect/r2-tails/handoff.md) on pass-002, 393227/393232 unchanged. Four [ready leads](leads.json) R2-LAYOUT, R2-VIDEO, R2-LANDING and R2-TITLE propose independent Static review for all five bytes. No map changes or new reachability claims. No toolkit issues found. [Report](toolkit-issues.md).

## Round 3 — disassembly active

Input pass-002, four ready R2 leads from [round two](redirect/r2-tails/handoff.md). Independent evaluation pending.

### Round 3 disassembly • structural coverage complete

[Verified rebuild](pass-003-verification.json) byte-identical. Internal state validated and equal to current and [pass-003](../maps/pass-003.json). [Independent review](d3/handoff.md), [views and evidence](d3/plan.json), [lead outcomes](leads.json). Verified Static returns R2-LAYOUT +1, R2-VIDEO +1, R2-LANDING +2, R2-TITLE +1. A0F3 weakest, warm frame preserved but no entry inferred. Reused [progression and warm experiment](scenarios.json), no additional inputs, edits or observed coverage. Commentary and editorial gates pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

58082 code and 335150 non-code bytes. All 1167 regions have structural evidence, 75 labels. Round 3 commentary pending. Round 1 retained trace sample includes 5874 distinct PRG instruction starts covering 12916 bytes, 11342 controller-only and 1574 additional bytes seen only after RAM edits.

| Physical unit | Code | Data incl. text, graphics, padding | Unknown | Sampled code bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 7199 | 993 | 0 | 2317 |
| PRG 1 | 6320 | 1872 | 0 | 1644 |
| PRG 2 | 2186 | 6006 | 0 | 1229 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 1506 | 6686 | 0 | 1018 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 |
| PRG 8 | 0 | 8192 | 0 | 0 |
| PRG 9 | 0 | 8192 | 0 | 0 |
| PRG 10 | 1283 | 6909 | 0 | 180 |
| PRG 11 | 1965 | 6227 | 0 | 642 |
| PRG 12 | 6111 | 2081 | 0 | 934 |
| PRG 13 | 1976 | 6216 | 0 | 181 |
| PRG 14 | 7277 | 915 | 0 | 0 |
| PRG 15 | 5200 | 2992 | 0 | 0 |
| PRG 16 | 13 | 8179 | 0 | 0 |
| PRG 17 | 1036 | 7156 | 0 | 297 |
| PRG 18 | 128 | 8064 | 0 | 0 |
| PRG 19 | 0 | 8192 | 0 | 0 |
| PRG 20 | 128 | 8064 | 0 | 0 |
| PRG 21 | 1394 | 6798 | 0 | 28 |
| PRG 22 | 128 | 8064 | 0 | 0 |
| PRG 23 | 0 | 8192 | 0 | 0 |
| PRG 24 | 128 | 8064 | 0 | 0 |
| PRG 25 | 0 | 8192 | 0 | 0 |
| PRG 26 | 128 | 8064 | 0 | 88 |
| PRG 27 | 0 | 8192 | 0 | 0 |
| PRG 28 | 1499 | 6693 | 0 | 1033 |
| PRG 29 | 0 | 8192 | 0 | 0 |
| PRG 30 | 7277 | 915 | 0 | 2297 |
| PRG 31 | 5200 | 2992 | 0 | 1028 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 0 | 0 |

Remaining physical file ranges, inclusive, in hex. None.

## Round 3 — commentary active

Input pass-003 with four R2 leads verified. Carry pass-002 credit and check outstanding editorial points.

## Round 3 — redirect active

Input pass-003 with [current commentary](c3/handoff.md) verified and reading copy checked. No new commentary lead IDs. Check structural closure and outstanding evidence before acceptance.

Redirect r3-closure started on pass-003. [Plan](redirect/r3-closure/plan.md) checks for edge conflicts and competing data consumers after the last five annotations.

[Redirect r3-closure complete](redirect/r3-closure/handoff.md). Pass-003 unchanged and verified against state and current source hashes. 393232/393232 classified, zero unknown. [Static checks](redirect/r3-closure/result.txt) place AC21 in a sprite pose and title samples before the retained exit. Prior scenarios reused, no new inputs, runtime edits or observations. No new or reopened [leads](leads.json), zero bytes proposed or accepted. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 — final editorial acceptance active

Verified pass-003, no ready leads. Reconcile [closure findings](redirect/r3-closure/handoff.md) and run final acceptance.

## Round 3 — terminal handoff, whole ROM complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

[Pass-003](pass-003-verification.json) remains the final checkpoint. The configured binary validated [state](state.json) and [portable map](../maps/current.json), both identical to [pass-003](../maps/pass-003.json). [Counts](d3/counts.md) give 58,082 code and 335,150 non-code bytes. All eight [leads](leads.json) verified, none pending. [Closure](redirect/r3-closure/handoff.md) and [final acceptance](acceptance/handoff.md) produced no new leads. [Editorial audit](../commentary/audit.json) passed with 1,167 regions and 1,688 unit fragments. Current [source](../commentary/source/game.asm) hashes agree with [byte-identical verification](../commentary/verification.json) and the expanded [reading copy](../commentary/reading-after.asm) was checked. No toolkit issues found ([report](toolkit-issues.md)).

The [scenarios](scenarios.json) include assisted endpoints. Five retained returns are static inferences, with title A0F3 the least certain. No observed execution is asserted for those returns or the duplicate upper bank. See [interpretation limits](../commentary/uncertainties.md).

[Archive options](../archive-options.json) preserve 20 additional analysis documents and omit six redundant instruction copies from prior commentary snapshots. All extra Markdown accounted for against scripts/archive.py. US title and description checked against [gameplay sources](gameplay.md). No archive, cleanup or publication performed. Disk check showed 20 GiB free and 188 KiB of analysis scratch.
