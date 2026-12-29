# Commentary progress

## Round 2, pass-002

The map and internal state changed together. Preserved [round 1](../analysis/round-1/commentary/progress.md) before preparing this baseline. Compared the generated listings and matched reviews by physical range, kind and dependency. Only the two data descriptions, the blast table boundary and two scratch helper labels changed. The helper names already matched the reviewed source.

The [inventory](review.json) spans 40,976 bytes in 97 entries. All 198 code units, 53 non-code units and one ambiguous byte have reviewed source locations. Checked unit coverage, symbol definitions, memory operands and source notes across the listing. No deferred classified source. [CheckRaisedRow](source/game.asm#L5447) explains the alternating strips. [ScanBlastSites](source/game.asm#L5229) names the last record index and flag offset and explains the coordinate limits. The [suffix](source/game.asm#L7457) stays separate. See [limitations](uncertainties.md).

The [fresh rebuild](verification.json) matched every byte, SHA-256 bfefe6e981a906bec7ae307b6ab4845fb34e650e23d7a2118848204bbf615632. Refreshed the [reading copy](reading-after.asm). Map, state and both frozen JSON files agree. Editorial audit pending. No toolkit issues found, see [report](../analysis/toolkit-issues.md).

## Pass-002 final editorial acceptance

[Editorial review](editorial-audit.md) complete for 97 regions and 252 units. Kept prior reviews and updated cable and strip names, pad masks, terrain selection and sampler startup. No deferred source. File $2408 remains unknown after [redirect](../analysis/redirect/r2-helpers/review.md). The [final audit](audit.json) passed, rebuilt all 40,976 bytes identically and refreshed the [reading copy](reading-after.asm). No new toolkit issues.
