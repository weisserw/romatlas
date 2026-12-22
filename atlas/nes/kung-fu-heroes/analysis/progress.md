# Disassembly progress

### Initial state before round 1

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is initialized workspace, no checkpoint or leads. Baseline pending.

## R1 disassembly result

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| Physical unit | Code | Data including padding and graphics | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 6581 | 1611 | 0 |
| PRG 2 | 7918 | 274 | 0 |
| PRG 3 | 3364 | 4828 | 0 |
| CHR 0 through 3 each | 0 | 8192 | 0 |
| Total | 17863 | 47689 | 0 |

98 static regions with evidence in state.json. No incoming leads. No remaining unknown ranges. Structural pass complete subject to review. Reachability, commentary and broader fidelity separate. Baseline verified, then map.validate passed, maps/current.json exported and [pass-001 verification](pass-001-verification.json) byte identical for ../generated/pass-001 from ../maps/pass-001.json. ROM SHA256 58b49cf83a18bc563ed50b06339d17a6f6768dd555860d6f4f68a2b7a71af9a6. Map SHA256 fbdd939dc9dbc75bd0f0a769168b983d78e044cc288dd15e1de5cd17d6e4dcf0.

[Scenarios](scenarios.json) include 1-1 natural play (1458 distinct traced instructions), forced mid/late stages and ending (446 and 255 distinct offsets in selected late and ending windows). All sampled coverage matched static boundaries, zero additional code bytes. [Toolkit issues](toolkit-issues.md) records NES-01 input mismatch. Use buttons arrays. Next review the structural edge cases in [investigation](investigation.md) and annotate source behavior.

## R1 commentary active

Input pass-001. No ready leads. Review static boundaries during source work.

## R1 commentary → redirect active

Pass-001 unchanged. [Commentary handoff](../commentary/progress.md) covers 98 regions and 600 units with [byte-identical verification](../commentary/verification.json) and refreshed reading copy. No formal lead IDs consumed or created. Redirect to check [uncertainties](../commentary/uncertainties.md), static tails and broad progression. Editorial acceptance pending.

## R1 redirect → final editorial review

Pass-001 unchanged. 17,863 code + 47,689 other, unknown complement empty. No new proposed or accepted bytes or lead IDs. [Findings](redirect/r1/findings.md) include verified directory and row ranges for editorial incorporation. [Tests](scenarios.json) reached timed bonus and warp via RAM entry, and ordinary field updates after both. All 2,373 distinct sampled instruction offsets agree with accepted boundaries. [NES-01](toolkit-issues.md) suspected singular input issue remains nonblocking with complete buttons arrays. No new toolkit findings. Prior verification remains applicable, final editorial and rebuild gates pending.

## Round 1 terminal handoff · whole ROM

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](pass-001-verification.json) remains current. The configured release binary validated both the internal store and portable map. Both files match the frozen commentary inputs and the checkpoint map. Independent interval checks confirmed 17,863 code, 22,818 data, 16,384 image, 8,471 padding and 16 text bytes. All 98 regions carry Static evidence. [Redirect findings](redirect/r1/findings.md) support the exceptional branch, skipped fragments, room boundaries and dispatch interpretations. [Lead history](leads.json) has no incoming, added, updated or outstanding IDs.

[Editorial acceptance](../commentary/editorial-audit.md) incorporated the new evidence. [Final audit](../commentary/audit.json) and [verification](../commentary/verification.json) passed byte for byte. Verified that the 622 reviewed units cover the physical image exactly and the [reading copy](../commentary/reading-after.asm) contains the current [assembly](../commentary/source/game.asm). [Uncertainties](../commentary/uncertainties.md) remain about natural entry, actor identities and subformats. [Scenarios](scenarios.json) distinguish regular play from edited states. [NES-01](toolkit-issues.md) remains a suspected input issue with a working full-button-array workaround.

The document selection in ../archive-options.json retains both redirect records in addition to the standard documents. All 12 Markdown paths accounted for. No disposable Markdown required omission. No archive, cleanup or publication performed.
