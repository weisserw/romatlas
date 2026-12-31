# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · disassembly pass-001 · incomplete

ROM classification: 88.68% (232496 / 262160 bytes classified; 29664 bytes unknown).

Internal map has 30723 code and 201773 data bytes. All 1293 regions have structural evidence. Observed PRG instruction spans cover 15775 bytes, including artificial runs. Structural coverage excludes 96 unknown intervals in [physical half-open residuals](round1/residual.json). Commentary and editorial review pending.

Verified [baseline](baseline-verification.json), internal validation and [pass-001](pass-001-verification.json) byte-identical after export to [current map](../maps/current.json). [Source](../generated/pass-001/game.asm). No incoming leads. [Scenarios](scenarios.json) cover natural title and driving, assisted six-stage survey, boss branches, game over, Hyper Tennis and the ending cockpit. [Toolkit issues](toolkit-issues.md) records one missing feature NES-01, no confirmed or suspected bugs. RAM uploads use explicit Data containers with execution notes. [Evidence and next questions](round1/method.md).

| 8 KiB unit | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG00 | 0 | 8192 | 8192 | 0 |
| PRG01 | 3251 | 4886 | 8137 | 55 |
| PRG02 | 420 | 6102 | 6522 | 1670 |
| PRG03 | 2912 | 5279 | 8191 | 1 |
| PRG04 | 1752 | 4719 | 6471 | 1721 |
| PRG05 | 590 | 7602 | 8192 | 0 |
| PRG06 | 2279 | 5913 | 8192 | 0 |
| PRG07 | 0 | 7460 | 7460 | 732 |
| PRG08 | 974 | 4476 | 5450 | 2742 |
| PRG09 | 0 | 8192 | 8192 | 0 |
| PRG10 | 3624 | 198 | 3822 | 4370 |
| PRG11 | 853 | 0 | 853 | 7339 |
| PRG12 | 5295 | 211 | 5506 | 2686 |
| PRG13 | 853 | 84 | 937 | 7255 |
| PRG14 | 6071 | 1687 | 7758 | 434 |
| PRG15 | 1849 | 5684 | 7533 | 659 |
| CHR00 | 0 | 8192 | 8192 | 0 |
| CHR01 | 0 | 8192 | 8192 | 0 |
| CHR02 | 0 | 8192 | 8192 | 0 |
| CHR03 | 0 | 8192 | 8192 | 0 |
| CHR04 | 0 | 8192 | 8192 | 0 |
| CHR05 | 0 | 8192 | 8192 | 0 |
| CHR06 | 0 | 8192 | 8192 | 0 |
| CHR07 | 0 | 8192 | 8192 | 0 |
| CHR08 | 0 | 8192 | 8192 | 0 |
| CHR09 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 8192 | 0 |
| CHR13 | 0 | 8192 | 8192 | 0 |
| CHR14 | 0 | 8192 | 8192 | 0 |
| CHR15 | 0 | 8192 | 8192 | 0 |

## Round 2 · disassembly pass-002 · incomplete

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Internal map has 53996 code and 208160 data bytes. All 1570 regions have structural evidence. Observed PRG instruction spans cover 16051 bytes, including artificial runs. Structural coverage excludes 4 unknown intervals in [physical half-open residuals](round2/residual.json). Commentary refresh and editorial review pending.

Internal validation passed. [Pass-002](pass-002-verification.json) rebuilt byte-identically. [Exact map](../maps/pass-002.json) and [source](../generated/pass-002/game.asm). [Leads](leads.json) verified R1-actors +24243, R1-routes +3444, R1-fixed +1396, R1-copies +577 and R1-screen correcting three bytes from code to data. [Independent checks and handoff](round2/method.md) include the static PRG07 copy contexts and unresolved return candidates. [Scenarios](scenarios.json) reused six stages, bosses, bonus, credits, reel and pause, with 276 newly observed PRG bytes from natural pause. No replay or new edits required. [Toolkit issues](toolkit-issues.md) unchanged, one missing feature NES-01, no confirmed or suspected bugs or blockers.

| 8 KiB unit | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG00 | 0 | 8192 | 8192 | 0 |
| PRG01 | 3304 | 4888 | 8192 | 0 |
| PRG02 | 1747 | 6445 | 8192 | 0 |
| PRG03 | 2912 | 5279 | 8191 | 1 |
| PRG04 | 2602 | 5588 | 8190 | 2 |
| PRG05 | 590 | 7602 | 8192 | 0 |
| PRG06 | 2279 | 5913 | 8192 | 0 |
| PRG07 | 504 | 7688 | 8192 | 0 |
| PRG08 | 2709 | 5483 | 8192 | 0 |
| PRG09 | 0 | 8192 | 8192 | 0 |
| PRG10 | 6971 | 1221 | 8192 | 0 |
| PRG11 | 7741 | 451 | 8192 | 0 |
| PRG12 | 7215 | 976 | 8191 | 1 |
| PRG13 | 6484 | 1708 | 8192 | 0 |
| PRG14 | 6476 | 1716 | 8192 | 0 |
| PRG15 | 2462 | 5730 | 8192 | 0 |
| CHR00 | 0 | 8192 | 8192 | 0 |
| CHR01 | 0 | 8192 | 8192 | 0 |
| CHR02 | 0 | 8192 | 8192 | 0 |
| CHR03 | 0 | 8192 | 8192 | 0 |
| CHR04 | 0 | 8192 | 8192 | 0 |
| CHR05 | 0 | 8192 | 8192 | 0 |
| CHR06 | 0 | 8192 | 8192 | 0 |
| CHR07 | 0 | 8192 | 8192 | 0 |
| CHR08 | 0 | 8192 | 8192 | 0 |
| CHR09 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 8192 | 0 |
| CHR13 | 0 | 8192 | 8192 | 0 |
| CHR14 | 0 | 8192 | 8192 | 0 |
| CHR15 | 0 | 8192 | 8192 | 0 |

## Redirect-002

[Plan](redirect/r2/plan.md), [findings and rejection review](redirect/r2/review.md) and [primary comparison](redirect/r2/results.txt) close the four one-byte questions for pass-002 without new proposals. See [coordinator review](progress.md). Physical offsets 29180, 36641, 38907 and 99454 remain unknown. Reopen for a specific selector, consumer or independently supported routine-ending convention.

## Round 3 · disassembly pass-003 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Independently computed the physical complement of pass-002 by byte coverage and sorted intervals. It matched the authorized decimal offset/length pairs exactly, `[[29180,1],[36641,1],[38907,1],[99454,1]]` (PRG03:$B1EC, PRG04:$AF11, PRG04:$B7EB, PRG12:$846E). The user waived structural proof only for these four bytes. Applied four unlabeled generic Data regions via map.annotate, Manual provenance, confidence 0.0 for unresolved structure. Each isolated $60 may be RTS or non-code. The [prior rejection review](redirect/r2/review.md) remains applicable. Meaning and reachability remain unknown. No new research, gameplay or lead changes. [Lead history](leads.json) has no ready leads.

All 1,570 earlier regions preserved exactly. Only the four additions and next ID changed. Of 53,996 code and 208,164 data bytes, 262,156 retain structural evidence and four rely on authorization. All 1,574 regions annotated. Observed PRG spans remain 16,051 bytes including assisted runs. Loaded and validated internal state, saved and exported identical maps, passed stock validation and [byte-identical verification](pass-003-verification.json). [Map](../maps/pass-003.json) SHA-256 `fd3d4525a2458aa7f008e2bbb46b99fbb114a6c3b1be2ced158f39fae864f2db`. [Generated source](../generated/pass-003/game.asm) ready for commentary refresh and editorial review. [Toolkit issues](toolkit-issues.md) unchanged, NES-01 missing feature only, no blockers.

| 8 KiB unit | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG00 | 0 | 8192 | 8192 | 0 |
| PRG01 | 3304 | 4888 | 8192 | 0 |
| PRG02 | 1747 | 6445 | 8192 | 0 |
| PRG03 | 2912 | 5280 | 8192 | 0 |
| PRG04 | 2602 | 5590 | 8192 | 0 |
| PRG05 | 590 | 7602 | 8192 | 0 |
| PRG06 | 2279 | 5913 | 8192 | 0 |
| PRG07 | 504 | 7688 | 8192 | 0 |
| PRG08 | 2709 | 5483 | 8192 | 0 |
| PRG09 | 0 | 8192 | 8192 | 0 |
| PRG10 | 6971 | 1221 | 8192 | 0 |
| PRG11 | 7741 | 451 | 8192 | 0 |
| PRG12 | 7215 | 977 | 8192 | 0 |
| PRG13 | 6484 | 1708 | 8192 | 0 |
| PRG14 | 6476 | 1716 | 8192 | 0 |
| PRG15 | 2462 | 5730 | 8192 | 0 |
| CHR00 | 0 | 8192 | 8192 | 0 |
| CHR01 | 0 | 8192 | 8192 | 0 |
| CHR02 | 0 | 8192 | 8192 | 0 |
| CHR03 | 0 | 8192 | 8192 | 0 |
| CHR04 | 0 | 8192 | 8192 | 0 |
| CHR05 | 0 | 8192 | 8192 | 0 |
| CHR06 | 0 | 8192 | 8192 | 0 |
| CHR07 | 0 | 8192 | 8192 | 0 |
| CHR08 | 0 | 8192 | 8192 | 0 |
| CHR09 | 0 | 8192 | 8192 | 0 |
| CHR10 | 0 | 8192 | 8192 | 0 |
| CHR11 | 0 | 8192 | 8192 | 0 |
| CHR12 | 0 | 8192 | 8192 | 0 |
| CHR13 | 0 | 8192 | 8192 | 0 |
| CHR14 | 0 | 8192 | 8192 | 0 |
| CHR15 | 0 | 8192 | 8192 | 0 |
