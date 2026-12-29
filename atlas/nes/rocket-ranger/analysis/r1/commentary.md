# Round 1 commentary handoff

[Progress](../../commentary/progress.md) covers all source from pass-001. [Verification](../../commentary/verification.json) is byte-identical. [Reading copy](../../commentary/reading-after.asm) refreshed. See [limitations](../../commentary/uncertainties.md) and [disassembly evidence](handoff.md). No editorial audit. The map still leaves 13 bytes unknown.

## Redirect questions

Physical offsets include the header. Lower-window pair 9 has PRG context [18,19,30,31], pair 10 [20,21,30,31], pair 11 [22,23,30,31]. Fixed entries use [null,null,30,31].

* [Raid result](../../commentary/source/game.asm#L6322), $25E09..$25E10 inclusive. ReadRaidInput tests ResultTimer and branches to ProcessRaid or jumps to ResolveRaid. The skipped bytes could clear Pad and test A with both outcomes reaching ProcessRaid. Compare pad suppression and end-countdown handling in Guard and Boss, including whether A, X and the flags survive to SteerRaider. Check any embedded pointers and alternate return contracts before inferring a skipped input path.
* [Airship](../../commentary/source/game.asm#L6040), $25693. Compare the two signed eight-entry arrays with the exact mask in TryDebrisBurst. FlashAirshipHazard begins one byte afterward. Test whether the separator belongs to a local data convention or an isolated return.
* [Boxing](../../commentary/source/game.asm#L8231), $280DE, and [ordinary outcome](../../commentary/source/game.asm#L15783), $3EC65. Both follow returns. Compare repeated epilogues and the small fixed-bank data group. Check whether an indexed read, branch or altered stacked return actually distinguishes the extra byte from data.
* [Boss](../../commentary/source/game.asm#L10034), $2ED00, and [loss timer](../../commentary/source/game.asm#L10994), $3C1B0. Each follows a jump with a live handler beginning one byte later. Compare homologous dead trailers and exact local skip destinations. A plausible RTS alone does not resolve those competing layouts.
