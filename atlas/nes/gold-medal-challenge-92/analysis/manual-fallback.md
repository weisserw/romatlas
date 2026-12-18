# Pass-004 manual classification exception

The user authorized generic Data with Manual provenance for the exact remaining physical range `[[130159,1]]` (decimal offset and length, including the header). The pass-003 store, export and checkpoint each had this single gap. It spans file [$1FC6F,$1FC70) in fixed PRG bank 15 at CPU $FC5F with the upper two slots mapped to banks 14 and 15.

The [prior review](redirect/r3-fixed/findings.md) still applies. RunTasks ends with a jump into HideUnusedSprites. That loop returns directly to the caller. ClearTasks starts one byte later with its own entry. The intervening byte can encode RTS, but there is no independent entry contract or consistent pattern that would distinguish a separate or vestigial return from a spare byte. Its meaning and reachability remain unknown.

The supported annotation added region 3420 at confidence zero. Removing that record and reversing the next-ID increment reproduces the entire prior map. Of 262,160 mapped bytes, 254,882 have Static provenance, 7,277 Observed and one Manual. The [current map](../maps/current.json) has SHA-256 4d7928490ff99ab8ae63ea878860ecd259fce547b564bc38e1f5e30fa84c4957. The checkpoint rebuild matched the original image byte for byte. Neither map coverage nor rebuild fidelity resolves the structural question.
