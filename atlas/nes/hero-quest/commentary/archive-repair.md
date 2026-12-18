# HeroQuest archive repair

The archive recipe failed at the first equipment name. The annotated listing used quoted ASCII operands absent from the generated baseline. The recipe cannot represent these new string literals as baseline references.

Only the spelling of 46 text operands in game.asm changed. Each entry now uses hexadecimal ASCII bytes on its original line with its original zero terminator. Labels, explanatory comments, review locations and table boundaries are unchanged. The original listing and pre-repair audit, verification and reading copy are preserved locally in analysis/archive-repair-backups/.

| Table | Source lines | Physical file offset (decimal) | Bytes |
| --- | --- | ---: | ---: |
| EquipmentNames | 161–173 | 299 | 126 |
| ActorAndObjectNames | 17889–17919 | 129357 | 230 |
| PlayerNames | 17949–17950 | 130554 | 16 |

The range review decoded every changed row and compared it with both the prior text and the original image, including the padded status choice and all terminators. All 372 bytes matched. No other lines changed. The [strict audit](audit.json) accepted 521 regions and 974 units and rebuilt all 131,088 bytes identically. No review credit, classification or frozen inputs changed.

The [pass-002 limitations](uncertainties.md) still apply. The two manual data bytes at physical offsets 34210 and 116872 remain unexplained. The [publication research](../analysis/gameplay.md#publication-status) and [developer’s project list](https://shrigley.com/source_code_archive/) identify an unreleased NES game. The existing prototype profile therefore omits a US retail year.

The disposable hero-quest archive probe used the configured release binary and the full document selection from archive-options.json. It returned true for ok, exact_source, byte_identical and editorial_complete, with no pending review reasons. This verifies restoration against the local ROM. The real atlas destination was left untouched.
