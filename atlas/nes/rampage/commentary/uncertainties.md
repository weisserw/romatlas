# Commentary uncertainties

## Day loop boundary

The user authorized generic Manual Data solely for physical `[[115214,1]]` at file $1C20E, PRG 14, CPU $C1FE in slots [–,–,14,15]. See [game.asm](source/game.asm#L28271). Reset enters by jump, the module frames have been consumed and FinishMap jumps back to DispatchDayMode. ResetSession has an independent caller at line 28079. The [prior checks](../analysis/redirect/r1-contracts/review.md) leave a detached RTS and a separator indistinguishable. This fallback establishes neither execution nor a data format.

The [five resolved intervals](../analysis/progress.md) have static roles. The lone zero has no established command or record meaning. No caller is assumed for the bypass, first-player jump, strip return or three NOPs. The NOPs have no established timing purpose.

The playfield, player, collision and audio descriptions use record access, callers and dispatch tables. The exact artwork and game-world identity of many actor forms, individual item rewards, sound effects and scenery patches are unresolved. Sprite groups and actions are named for the movement, timing, flags or rendering they implement. Names such as shooter and carrier describe the observed algorithm and do not identify a particular enemy model. Zero page has substantial reuse. Several pointer and arithmetic pairs are named for one major use, with local aliases for unrelated uses such as title counters, energy segments and collapse results. The code for a command or object does not imply that ordinary play selects every ID. Banked labels and View constants retain separate file and CPU interpretations.
