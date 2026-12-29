# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no prior checkpoint or leads. Baseline pending.

## Round 1 disassembly · pass-001 · incomplete

Section Z, US-facing NES title. Input SHA-256 unchanged. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) byte-identical. Internal map validated, saved, reloaded and matched [portable checkpoint](../maps/pass-001.json) and maps/current.json byte for byte, SHA-256 4a7556edb12dc84abf2226231b41588289cb122c6d38417f34ccd68e6d14834c. [Assembly](../generated/pass-001/game.asm) generated without diagnostics. No incoming leads. P1-Vectors, P1-Dispatch, P1-Disk, P1-Data and P1-Play yielded the combined batch. [Investigation](investigation.md) records exact methods, confidence limits and remaining P1-RTS and P1-Tail questions. [Scenarios](scenarios.json) links natural Section 00 and artificial later areas, final encounter, credits and menus. Startup timeout retained partial evidence. 3,104 unique observed ROM starts. No aggregate drops. [Toolkit issues](toolkit-issues.md) includes one confirmed input protocol bug, NES-01, worked around with buttons arrays. No blockers. Next phase is full current-source commentary.

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

26918 code, 104163 non-code, 6270 observed code bytes in aggregate windows. All 1027 regions have structural evidence. 54 explicit labels. Commentary pending.

| Physical PRG bank | Code | Non-code | Unknown | Observed code |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 2350 | 5842 | 0 | 1659 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 1663 | 6529 | 0 | 327 |
| 5 | 912 | 7280 | 0 | 119 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 6822 | 1369 | 1 | 733 |
| 13 | 4177 | 4015 | 0 | 444 |
| 14 | 4529 | 3662 | 1 | 1366 |
| 15 | 6465 | 1722 | 5 | 1622 |

Remaining file offsets $19F09, $1C018, $1EFFB, $1EFFC, $1EFFD, $1EFFE, $1F00F.

| Trace window | Unique ROM instruction starts | New observed code bytes in row order |
|---|---:|---:|
| startup | 1214 | 2414 |
| natural_action | 847 | 475 |
| first | 1421 | 1422 |
| reverse | 1310 | 267 |
| pause | 908 | 141 |
| sec59 | 1418 | 347 |
| sec59b | 1629 | 192 |
| sec19 | 1600 | 0 |
| sec19b | 1561 | 0 |
| sec39 | 1570 | 8 |
| sec39b | 1564 | 0 |
| sec52 | 1308 | 26 |
| sec52b | 1361 | 0 |
| final2 | 867 | 18 |
| ending | 570 | 169 |
| ending2 | 661 | 126 |
| bossdoor | 1097 | 20 |
| boss | 1148 | 4 |
| brain | 765 | 12 |
| brain2 | 1250 | 99 |
| over | 476 | 45 |
| continue | 586 | 32 |
| terminal | 565 | 92 |
| returntitle | 684 | 19 |
| brain3 | 1492 | 337 |
| epilogue | 561 | 5 |
| epilogue2 | 480 | 0 |

### Round 1 — commentary active

Input pass-001. Disassembly percentage reported. No incoming redirect leads.

### Round 1 · commentary finished on pass-001

[Handoff](../commentary/handoff.md) · [readable source](../commentary/source/game.asm) · [reading copy](../commentary/reading-after.asm) · [verification](../commentary/verification.json) · [review scope](../commentary/progress.md). All 1,031 records reviewed, 1,430 distinct units, 12,905 instruction starts. Full byte-identical rebuild and reading refresh passed. No map, input or scenario changes. Final editorial audit pending. [Redirect questions](../commentary/uncertainties.md) include C1-Stack (ledger/map disagreement in $1F553–1F577), P1-RTS ($19F09, $1C018) and P1-Tail ($1EFFB–1EFFE and $1F00F). The latter single byte may suffice for an empty display stream. [Toolkit issues](toolkit-issues.md) unchanged, NES-01 worked around and no blockers.

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

### Round 1 — redirect active

Input pass-001 and [commentary handoff](../commentary/handoff.md). Investigate C1-Stack, P1-Tail and P1-RTS.

R1 [contracts](redirect/r1-contracts/plan.md) · read-only state complement matches seven bytes. Paired stack accesses and the display sign test support two proposals. The disk ID comparison ends immediately before the display head, and the last disk glyph includes its lower border. Alternate entries, repeated returns and the interrupted tail examined in [checks](redirect/r1-contracts/results.txt) and [follow-up](redirect/r1-contracts/follow.txt). No map or trace changes.

### Round 1 redirect finished · pass-001

[Handoff](redirect/r1-contracts/handoff.md) · [review](redirect/r1-contracts/evidence.md) · [leads](leads.json). Ready C1-Stack, P1-Tail.Display, R1-Font. Three blocked records. No accepted changes. [NES-01](toolkit-issues.md) remains the one confirmed issue, no blockers.

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

### Round 2 — disassembly active

Input pass-001, [r1-contracts](redirect/r1-contracts/handoff.md). Review C1-Stack, P1-Tail.Display, R1-Font.

### Round 2 disassembly · pass-002 · incomplete

[Handoff](pass2/handoff.md) · [investigation](investigation.md#pass-002) · [checkpoint](pass-002-verification.json) · [trace union](pass2/stats.md) · [scenarios](scenarios.json). Verified C1-Stack, P1-Tail.Display, R1-Font and reopened P1-Tail.Loads. Both P1-RTS leads blocked. Validated before and after reload. State, exported and checkpoint maps identical SHA-256 0235fc3d2670373a3e80d8be45db5a41b6dad16a8648127001eb69e6dbc04d54. Byte-identical assembly. Three added windows contributed 159, 6 and 165 newly observed code bytes from special selection, artificial low energy and pickup respectively. 3,258 total unique ROM starts, zero aggregate drops. [Toolkit issues](toolkit-issues.md) unchanged. One confirmed input bug NES-01 worked around with buttons arrays, no suspected bugs, missing features or toolkit blockers. 21 GiB free, scratch 6.4 MiB.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

26959 code, 104127 non-code, 6600 observed code bytes in aggregate windows. All 1047 regions have structural evidence. 57 explicit labels. Commentary pending.

| Physical PRG bank | Code | Non-code | Unknown | Observed code |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 2350 | 5842 | 0 | 1660 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 1663 | 6529 | 0 | 327 |
| 5 | 912 | 7280 | 0 | 119 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 6822 | 1369 | 1 | 782 |
| 13 | 4177 | 4015 | 0 | 568 |
| 14 | 4529 | 3662 | 1 | 1431 |
| 15 | 6506 | 1686 | 0 | 1713 |

Remaining file offsets $19F09, $1C018.


### Round 2 — commentary active

Input pass-002. Percentage reported with rounding caveat. Preserve pass-001 commentary before preparing.

### Round 2 · commentary complete on pass-002

[Previous commentary preserved](round-1/commentary/) · [current handoff](../commentary/handoff.md) · [progress](../commentary/progress.md) · [verification](../commentary/verification.json) · [reading copy](../commentary/reading-after.asm). All 1,049 records and 1,429 units reviewed. Byte-identical verification passed and reading refreshed. Editorial audit pending. [Residuals](../commentary/uncertainties.md) at $19F09 and $1C018 remain unknown. No new traces or map changes. [NES-01](toolkit-issues.md) remains the only confirmed issue, worked around. No blockers.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

### Round 2 — redirect active

Input pass-002, [commentary handoff](../commentary/handoff.md), P1-RTS.Fire and P1-RTS.Latch.

### Round 2 redirect finished · pass-002 · incomplete

[Handoff and rejection review](redirect/r2-boundaries/handoff.md) · [tests](redirect/r2-boundaries/review.txt) · [leads](leads.json). 131086 / 131088 classified. Both P1-RTS records blocked, $19F09 and $1C018. Implicit returns, transfer bounds, checksum arithmetic and stub comparisons did not discriminate either role. No proposals, accepted changes, map edits or new traces. NES-01 remains the sole confirmed [issue](toolkit-issues.md), worked around. No blockers. Coordinator review pending.

### Round 2 — coordinator rejection review and editorial acceptance in progress

I reproduced [r2-boundaries](redirect/r2-boundaries/review.txt) from the pass-002 map and traces and compared the [review](redirect/r2-boundaries/handoff.md) with the source, [earlier byte and reference searches](redirect/r1-contracts/results.txt) and [second-return controls](redirect/r1-contracts/follow.txt). At $19F09 the shared exit targets the preceding byte. The eight bank windows rule out ordinary JSR resumption there. A second stub and a remnant constant both fit, without the distinct entry evidence of the seven comparisons or the repeated animation structure seen at $1DC04. At $1C018 the index sequence ends at 7 and the checker starts independently at $C009. Its failing sum makes a guard plausible but the scan excludes both gaps, so neither the sum nor the error string establishes that guard. The post-data comparison hooks have separate supporting edges. The matching three-byte prefix alone is insufficient. No physical pattern justifies generic data in either singleton. These are limits of the constructions tested, without assuming every static routine needs a caller. No revised inference or promising experiment remains. Accept terminal incomplete structural conclusion, subject to final editorial checks. Carry the Satellite cue correction into acceptance.

### Round 2 — terminal handoff, classification incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Rounding hides two unresolved $60 bytes at file $19F09 and $1C018. See the [rejection review](redirect/r2-boundaries/handoff.md) and coordinator decision above. No ready [leads](leads.json) or workflow blockers remain. The four verified changes and reopening criteria are in the [investigation](investigation.md#pass-002) and review. The last [checkpoint](pass-002-verification.json) is pass-002. Its [map](../maps/current.json) and [internal state](state.json) match the frozen commentary inputs and passed map and store validation. The [counts](pass2/stats.md) separate 26,959 code and 104,127 non-code bytes from 6,600 observed code bytes, including artificial [routes](scenarios.json).

[Commentary](../commentary/handoff.md) passed the [editorial audit](../commentary/editorial-audit.md) after the Satellite and checksum clarifications. All 1,049 records and 1,429 distinct units reviewed. [Verification](../commentary/verification.json) and [audit](../commentary/audit.json) both matched the original exactly. [Reading copy](../commentary/reading-after.asm) refreshed. One confirmed [toolkit issue](toolkit-issues.md), NES-01, has a working full-button-array workaround. No other findings.

[Archive options](../archive-options.json) preserve both rounds of results and handoffs. Only redundant prior instruction copies are listed for omission. Release sources are in [gameplay](gameplay.md). No archive, publication or workspace cleanup performed. Free space 21 GiB, scratch 6.4 MiB.

## Pass-003 · round 3 disassembly complete under user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The pass-002 store, current export and checkpoint matched. The entire physical complement including the header was exactly `[[106249,1],[114712,1]]`, two bytes within the ten-byte limit. The user authorized generic Data of unknown meaning for this batch only, without further investigation. Both annotations use map.annotate, Manual provenance, confidence 0, no label or execution view. The [prior review](redirect/r2-boundaries/handoff.md) still applies.

- P1-RTS.Fire, file $19F09 (106249), length 1, PRG 12 at $9EF9 with [12,13,14,15], ID 1049. Exits select the previous return. This $60 could be a second RTS or a constant.
- P1-RTS.Latch, file $1C018 (114712), length 1, fixed PRG 14 at $C008, ID 1050. The latch indices end at 7 and the checker starts at $C009. This $60 could be a guard RTS or a constant.

Both [leads](leads.json) remain unresolved as structural questions. Evidence covers 131,086 bytes (26,959 code and 104,127 non-code). Two fallback bytes bring mapped non-code to 104,129. All 1,047 previous regions are unchanged. Observed code remains 6,600 bytes including artificial [scenarios](scenarios.json). No new execution or research.

Store validation passed before and after annotation and after reload. [State](state.json), [export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) match exactly. [Generated source](../generated/pass-003/game.asm) rebuilt [byte-identically](pass-003-verification.json). Input SHA-256 unchanged. [NES-01](toolkit-issues.md) remains worked around. No new issues or blockers. [Commentary handoff](pass3/handoff.md). Free 21 GiB, scratch 6.4 MiB.

| Physical PRG | Code | Proven non-code | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| 0 | 0 | 8192 | 0 | 8192 | 0 |
| 1 | 0 | 8192 | 0 | 8192 | 0 |
| 2 | 2350 | 5842 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 | 8192 | 0 |
| 4 | 1663 | 6529 | 0 | 8192 | 0 |
| 5 | 912 | 7280 | 0 | 8192 | 0 |
| 6 | 0 | 8192 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 0 | 8192 | 0 | 8192 | 0 |
| 11 | 0 | 8192 | 0 | 8192 | 0 |
| 12 | 6822 | 1369 | 1 | 8192 | 0 |
| 13 | 4177 | 4015 | 0 | 8192 | 0 |
| 14 | 4529 | 3662 | 1 | 8192 | 0 |
| 15 | 6506 | 1686 | 0 | 8192 | 0 |

## Round 3 commentary · pass-003 · current-source review complete

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Round 2 preserved](round-2/commentary/). [Commentary handoff](../commentary/handoff.md) covers all 1,049 records and 1,429 distinct units. Revised the two one-byte Manual Data exceptions at $19F09 and $1C018. Their purposes remain unknown. No readability gaps or blockers. [Verification](../commentary/verification.json) passed byte for byte and [reading copy](../commentary/reading-after.asm) refreshed. Redirect next. Final editorial audit pending.

## Round 3 redirect · pass-003 · terminal closeout

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Redirect handoff](redirect/r3-closeout/handoff.md) confirms contiguous coverage and unchanged prior evidence. Two user-authorized Manual Data exceptions remain structurally unresolved at $19F09 and $1C018. [Lead history](leads.json) preserved. No ready proposals or new experiments. Final editorial audit next.

## Round 3 · final handoff under the user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Pass-003](pass-003-verification.json) is the final checkpoint. The [map](../maps/current.json) and [store](state.json) passed validation and match the frozen commentary inputs. The ROM SHA-256 remains unchanged. Evidence supports 131,086 bytes. Only the user-authorized Manual Data fallback covers `[[106249,1],[114712,1]]`. Neither byte has a proven code or data role. The [rejection evidence](redirect/r2-boundaries/review.txt) still supports the [closeout](redirect/r3-closeout/handoff.md). The tested return paths select the previous byte and the checksum scan excludes the latch boundary. No new [leads](leads.json) or changes to execution coverage.

[Commentary](../commentary/handoff.md) complete across all 1,049 records and 1,429 distinct units. [Strict editorial audit](../commentary/audit.json) and [independent rebuild](../commentary/verification.json) passed byte for byte. [Reading copy](../commentary/reading-after.asm) refreshed. One confirmed [NES-01](toolkit-issues.md) bug with a full-button-array workaround. No blockers.

[Archive options](../archive-options.json) retain the exception, the verified [game profile](gameplay.md#release-and-controls) and all three rounds of conclusions. Omission is limited to six redundant copies of phase instructions. No archive execution, publication or cleanup. Free space 21 GiB, scratch 6.4 MiB.
