# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized input only, no baseline or prior checkpoint, no incoming leads.

## Round 1 • disassembly pass-001 • incomplete

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical, ROM SHA-256 unchanged. Internal map.validate passed. [State](state.json) exported to [current map](../maps/current.json), identical to [checkpoint map](../maps/pass-001.json) SHA-256 a155a70fb1dba4ed30fce60ed8bb9f0d7ca38b6e8c9f8f90a1b7b7acde23794a. [Current assembly](../generated/pass-001/game.asm). No incoming lead IDs. Static fixed-pair and script analysis, observed natural startup/Neighborhood gameplay, RAM-assisted visits to all later courses, bonus and trophy are in [investigation](investigation.md), [gameplay](gameplay.md) and [scenarios](scenarios.json). Execution sampled only. Remaining physical offsets $1C33D, $1D8E9 and $1FCD8..1FCE1 inclusive. Review DB14/DB15 overlapping entry in commentary. Redirect should assess isolated skip and IRQ contracts. Rounding obscures the gaps. Commentary and final editorial gates pending. [Toolkit report](toolkit-issues.md) • no toolkit issues found.
ROM classification: 100.00% (262148 / 262160 bytes classified; 12 bytes unknown).

13542 code and 248606 non-code bytes. 701 evidence-bearing regions, 103 labels, 7886 observed instruction bytes.

| Storage | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 6777 | 1413 | 2 |
| PRG 15 | 6765 | 1417 | 10 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

Accepted physical instruction starts in traced windows: 3708 . Natural subset 2980 .

## Round 1 — commentary active

Disassembly produced pass-001, byte-identical, 12 unknown bytes. No incoming or outgoing lead IDs. See investigation.md for residuals. Percentage reported before commentary.

## Round 1 • pass-001 • commentary complete

[Source and review scope](../commentary/progress.md) • [fresh byte-identical rebuild](../commentary/verification.json) • [reading copy](../commentary/reading-after.asm) • [redirect questions](../commentary/uncertainties.md). Frozen map and state still match. All 704 entries reviewed including the boundaries of file $1C33D, $1D8E9 and $1FCD8..$1FCE1, still unknown. No structural changes, route changes or new lead IDs. Final editorial audit pending. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

## Round 1 — redirect active

Input pass-001 and verified commentary 21796e29. No prior redirect leads. Investigate the three residual ranges and commentary questions.

## Round 1 • redirect complete

pass-001 a155a70f, source 21796e29. [Review](redirect/r1-fixed/review.md) compares independent sprite and interrupt contracts plus alternate return and selector paths. [Leads](leads.json) added R1-skip ($1C33D) and R1-irq ($1FCD8..$1FCE1) ready, R1-return ($1D8E9) rejected. Proposed 11 static bytes, accepted 0 this phase. All 12 remain unknown pending review. No new execution. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

## Round 2 — disassembly active

Resume pass-001 with R1-skip and R1-irq for independent review. R1-return currently rejected. Existing progression covers all known courses and trophy.

## Round 2 • pass-002 • disassembly incomplete

[Independent checks and map update](pass2/apply.py) loaded pass-001, checked physical bytes against the [redirect comparisons](redirect/r1-fixed/comparison.txt) and source, and preserved all 701 prior regions. Effective MMC3 slots [variable, variable, 14, 15]. [Leads](leads.json) R1-skip and R1-irq verified as static code only.

* Bank 14 file $1C33D, CPU $C32D. Actor reads at $C2ED/$C2FB/$C310/$C316 advance Y four times. Clipping after one or two reads enters at $C32E or $C32F. The extra INY after RTS completes a full skip from dx, clears carry before the next dx add and consumes one count without allocating OAM. The scene budget branch at $C382 independently enters the same four advances and count update at $C3B8. Actor budget exhaustion instead exits, so no actual entry is claimed.
* Bank 15 file $1FCD8..$1FCE1 inclusive, CPU $FCC8..$FCD1. Both $FD53 and $FED6 restore Y from A followed by stacked X and A. The same suffix here, local $E000 acknowledge as at $FCD2 and terminal jump fill exactly the interval skipped by $FCC5. This requires saved Y already pulled. The actual IRQ jump bypasses it with all saves stacked. No executable destination inferred at $1000 (mirror of $0000).
* Sole unknown is bank 14 file $1D8E9, CPU $D8D9. [R1-return rejection](redirect/r1-fixed/review.md#r1-return) stands. $D8D6 jumps via $03E7, and the empty case is $D8FA beyond both columns. Analogous dispatches $CE20 and $E74D directly abut tables. A redundant RTS and a spacer remain indistinguishable. Reopen only with new evidence or a supported alternate inference. [Existing scenarios](scenarios.json) cover all courses and trophy including artificial shortcuts. No new runs or reachability changes. Stage variation would still use the same two columns. Accepted starts 3708 including 2980 natural.
* map.validate passed. [State](state.json) exported to [current](../maps/current.json), identical to [pass-002](../maps/pass-002.json) SHA-256 781971d3cdfb864913613ff8a4503e8b96d57ab1f1d07790840b41a32f22b56e. [Rebuild](pass-002-verification.json) byte-identical. Commentary should refresh [assembly](../generated/pass-002/game.asm) lines 563 and 9178, preserve uncertainty at line 4080 and review the full current source. Previous commentary untouched. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

13553 code and 248606 non-code bytes. 703 evidence-bearing regions, 105 labels, 7886 observed instruction bytes.

| Storage | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 6778 | 1413 | 1 |
| PRG 15 | 6775 | 1417 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

## Round 2 — commentary active

Input pass-002 781971d3 verified. R1-skip and R1-irq accepted. R1-return remains unknown. Percentage reported before commentary.

## Round 2 — redirect active

Pass-002 and reviewed commentary. R1-return sole remaining candidate, assess prior rejection on current premises.

## Redirect 2 • pass-002 • commentary b1c8cdad

[Complement and terminal rejection review](redirect/r2-return/review.md) • [leads](leads.json). Overlapping $D8D8 check and split dispatch comparison leave only file $1D8E9, bank 14 CPU $D8D9, ambiguous between spare RTS and spacer. No new classification, execution, ready leads or productive next test. Incomplete pending coordinator review. [Toolkit report](toolkit-issues.md) • no toolkit issues found.

## Round 2 — coordinator rejection review and final editorial acceptance in progress

Accepted [redirect 2 review](redirect/r2-return/review.md) after inspecting [selector and overlap results](redirect/r2-return/results.txt), [earlier script and stack checks](redirect/r1-fixed/comparison.txt) and the actual CheckSurface, SampleTerrain, dispatchJump initialization, EndContactLoop and DrawRestart paths in [source](../commentary/source/game.asm). The JMP through RAM passes the caller frame outward. None of the 16 pairs needs the byte and the four empty responses already reach PlainSurface. The collision analogue independently branches to its pre-table return, and the pause caption falls through to its own. Neither establishes that a tail dispatcher uses a spare return. Both newly found overlapping words stay in existing tables. A one-byte gap lacks a repeated data pattern or a site-specific operation predicted by neighboring code as in the sprite skip. A dormant RTS is plausible but a spacer remains equally compatible. No useful discriminating test or ready lead remains. Preserve R1-return unknown. Terminal structural assessment incomplete, pass-002.

## Round 2 — terminal handoff, classification incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

Rounding conceals the unresolved $60 at file $1D8E9 (PRG 14, CPU $D8D9). [Checkpoint pass-002](pass-002-verification.json) and [bank counts](pass2/counts.md) cover 13,553 code bytes and 248,606 non-code bytes. Observed instruction coverage is 7,886 bytes. [Scenarios](scenarios.json) separate natural play from RAM-assisted courses and trophy. Both configured store and map validators passed. [Leads](leads.json) R1-skip and R1-irq verified statically, R1-return rejected after [review](redirect/r2-return/review.md). No ready leads. Reopen only with evidence that discriminates the remaining interpretations.

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover 704 entries and 881 unit records, including the explained gap. [Source](../commentary/source/game.asm) 8ebe2a26 and [reading copy](../commentary/reading-after.asm) current, [rebuild](../commentary/verification.json) byte-identical. [Uncertainties](../commentary/uncertainties.md) remain explicit. [Toolkit report](toolkit-issues.md) — no toolkit issues found. [Archive options](../archive-options.json) preserve both redirect plans and reviews, counts and earlier commentary handoffs. Only redundant round 1 instruction copies are marked for omission. No archive, cleanup or publication performed.

## Round 3 • pass-003 • disassembly complete under the user exception

[Precheck and annotation](pass3/apply.py) verified the exact physical complement of pass-002 as `[[121065,1]]` (decimal offset and length, header included). The user explicitly authorized generic Data for this byte alone despite the unresolved [R1-return review](redirect/r2-return/review.md). File $1D8E9, PRG 14 CPU $D8D9, value $60, could be a spare RTS or spacer. Region 704 records Manual provenance with zero confidence and unknown meaning. No execution, reachability or spacer function established. The earlier rejection stands. No new research or gameplay, no ready leads.

All 703 prior regions match pass-002. The complement is now empty. Internal map validation and exported map validation passed. [Checkpoint pass-003](pass-003-verification.json) rebuilt byte-identically. [Bank counts](pass3/counts.md) include the exception. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

13,553 code and 248,607 non-code bytes including one user-authorized Manual Data byte. Observed instruction coverage remains 7,886 bytes.

| Storage | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 0 | 8192 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 0 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 0 |
| PRG 9 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 0 |
| PRG 13 | 0 | 8192 | 0 |
| PRG 14 | 6778 | 1414 | 0 |
| PRG 15 | 6775 | 1417 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |

## Round 3 — commentary active

[Pass-003](pass-003-verification.json) verified. Reported 100.00% coverage including one Manual exception before commentary. Reconcile the prior gap and its dependencies with region 704. No new leads.

## Round 3 — commentary handoff and redirect acceptance

[Commentary](../commentary/progress.md) on pass-003, source 519fcde6, passed [strict audit](../commentary/audit.json) and fresh byte comparison. 704 regions and 882 unit records reviewed. No leads produced or deferred ranges. [Editorial findings](../commentary/editorial-audit.md) cover the exception and adjacent dispatch. Redirect limited to confirming closure on the existing R1-return review under the user exception. No new research authorized.

## Redirect 3 • terminal handoff • pass-003 • source 519fcde6

[Pass-003](../maps/pass-003.json) matches current map, state and [verification](pass-003-verification.json). Checked all 704 sorted regions for contiguous physical coverage of 262,160 bytes. Complement `[]`. Only the user's Manual Data exception in region 704 closes the prior gap `[[121065,1]]` (PRG 14, CPU $D8D9). The [redirect 2 review](redirect/r2-return/review.md) and [results](redirect/r2-return/results.txt) still apply. Normal dispatch bypasses this byte, leaving a spare RTS and spacer indistinguishable. No new execution or reachability claim.

[Commentary handoff](../commentary/progress.md) accepted. [Lead history](leads.json) retains R1-skip and R1-irq verified and R1-return rejected. Added IDs `[]`, updated IDs `[]`, ready IDs `[]`. No further investigation or disassembly proposed. [Toolkit report](toolkit-issues.md) unchanged.

## Round 3 — coordinator acceptance • pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Bank totals](pass3/counts.md) include 262,159 evidence-backed bytes and one user-authorized Manual Data exception at decimal [[121065,1]]. Its structural role remains unproven. The selector results and [source](../commentary/source/game.asm#L4827) still support the earlier rejection of R1-return. No ready leads. [Observed scenarios](scenarios.json) unchanged.

Both validators passed. [Checkpoint](pass-003-verification.json) and [final commentary verification](../commentary/verification.json) matched the unchanged input. Repeated [strict audit](../commentary/audit.json) after redirect and independently checked the [reading copy](../commentary/reading-after.asm) and inventory against the current inputs. All 704 regions and 882 units reviewed. [Archive options](../archive-options.json) account for all 28 Markdown files under the toolkit selection contract, adding 12 results and omitting six historical instruction copies. The fallback record and [verified game profile](gameplay.md) are retained. Ready for archive. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
