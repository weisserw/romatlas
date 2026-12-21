# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 — pass-003

Reviewed all 1,308 records and 2,226 units, including 21,230 instructions in 45,545 code bytes and 216,607 other classified bytes. The eight remaining single bytes have boundary notes. No classified readability work deferred. Final editorial acceptance pending.

Preserved [Round 1](../analysis/round-1/commentary/progress.md) before preparing the changed baseline. Matched all 1,064 previously classified entries by physical start, length and phase evidence, including their views. Reused the reviewed routine names, summaries, operand conventions and in-line notes with corrected dependencies. Recomputed spans at new entry points and replaced the old gap notes. Map and state match the new frozen copies.

Examples in source/game.asm include the wrapping cell cache at 3766, weighted password fields at 5590, decimal borrowing with rollback at 13721, ten-point action dispatch at 21731, spawn layouts at 24788, audio jump at 26238 and saved actor slot at 27679. Two older projectile helpers use target X with camera Y. Names now describe their top-edge placement. New split vectors distinguish handler bytes from the ordinary RAM aliases. See [uncertainties](uncertainties.md).

Fresh [verification](verification.json) passed byte-identically with game.asm SHA256 da7e944632be4201b5d01762bc82349aa935df5aaae9377ba2811b088648aab9. Refreshed [reading copy](reading-after.asm). [Checks](../analysis/checkc2.py) verified source inclusion, continuous spans, unit coverage, review fields and operand and symbol scans. Edit scripts are historical and specific to this baseline.
