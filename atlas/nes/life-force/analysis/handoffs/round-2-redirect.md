# Round 2 redirect handoff

**Input:** checkpoint pass-002, commentary gate met. ROM, map, state, commentary source and toolkit were not changed.
**Result:** no proposals and no ready leads. The ROM stays incomplete by two bytes.

## Residual ledger
131086 / 131088 bytes classified.

| File offset | CPU | Value | Left neighbour | Right neighbour | Disposition |
|---|---|---|---|---|---|
| 82480 | 5:8220 | $60 | `JMP $E3B8` (821D) | AnimateWalker (8221), live | unknown; probably a leftover RTS |
| 126845 | 7:EF6D | $60 | `RTS` (EF6C) | AddSmallScore (EF6E), uncalled, falls into live code | unknown; probably a leftover RTS |

## Rejection review
Full version: [R2-A1](../redirect/R2-A1-residual-review/README.md).

**Claim tested, for each byte:** one-byte code region, RTS. Reachability is not claimed.
**Decisive evidence:** exact instruction boundaries on both sides, and no branch, call, pointer or operand that names the byte. This rules out every known entry and reader. It does not rule out a leftover instruction or a stray byte, which is the strongest competing reading.

- **5:8220, insufficient.** It could be left from `JSR $E3B8 / RTS` shortened to `JMP $E3B8`. But no other JMP in the ROM left an RTS behind, and neither neighbour needs this one.
- **7:EF6D, insufficient, but the stronger case.** Three returns elsewhere belong to the routine that follows them; 7:DF8D is one. AddScore could once have exited through EF6D in the same way. Its present guard, a branch over an RTS, occurs in 25 places, so it shows no sign of an edit. An emptied routine would fit equally well.
- **Generic data, unsupported for both.** A single $60 between two routines is neither a pattern nor visibly non-instruction content.
- **The rejection holds, with two corrections.** The value $60 is real evidence and makes RTS much the likeliest reading. And unshortened `JSR / RTS` pairs do exist in the ROM. Neither point ties a byte to a routine, and the policy says an unreferenced return opcode is not enough on its own.

## Other avenue checked
**7:C3C3, two players** ([R2-A2](../redirect/R2-A2-two-player-rank/README.md)): confirmed. The firepower rank rises by 1 when player 1 has a missile; player 2's missile never counts. Auxiliary emulator, patched state.

## Commentary corrections (all optional)
| Place | Exact wording |
|---|---|
| ram.inc, `FirepowerRank` | `; recounted each frame from options, strong weapons and player 1's missiles` |
| bank7.asm, `@checkMissile` in PlayerActive | `; tests player 1's missile level for either player, so player 2's missiles never count (confirmed in a two-player run)` |
| bank7.asm, above `ClearObject_return` (7:DF8D) | `; Only ScrollMap below returns through here.` |
| bank5.asm, above `SetFlyingEyeSprite_return` (5:9F61) | `; Only SteerBossEye below returns through here.` |
| bank6.asm, above `FireDragonHunt_return` (6:A2FB) | `; Only BendFireDragon below returns through here.` |
| uncertainties.md, "Mechanics clear, intention unclear" | `7:C3C3 PlayerActive tests player 1's missile level for both players. Perhaps "MissileLevel" was written for "MissileLevel,x".` |

The comments at `LoneRts5` and `LoneRts7` are correct as they stand.

## Why this ends the search
- **The two bytes:** the missing fact is a tie to a routine. Only another revision of the game could supply it, and none is available here. More searches or counts in this ROM would not change the answer.
- **Gameplay:** every milestone in scenarios.json is visited: all six stages and bosses, loops 2 and 3, the endings, game over and continue, two players. Most visits used patched state.
- **Remaining questions in uncertainties.md:** they concern what the authors intended or official names, which the ROM does not record.

No new toolkit issues; TI-1 and TI-2 stand. The final editorial audit has not been run.
