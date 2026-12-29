# Round 2 redirect · pass-002

[Disassembly](../../d2/handoff.md) and [commentary](../../c2/handoff.md) complete. Internal state and [map](../../../maps/pass-002.json) SHA-256 `39f476e27d55910e373f2a3be14f08f049345a023746c0daf87225e87bcafbb1`. Sorted physical intervals cover [0,262160) exactly, unknown complement `[]`. Disassembly accepted one user-authorized Manual Data byte in addition to 262159 evidence-backed bytes. Redirect proposed and changed zero bytes.

[Region 619](../../../commentary/source/game.asm#L11304) covers [126918,126919), fixed PRG 15 $EFB6 under [12,13,14,15]. The [audit](../r1/audit.log) and [rejection review](../r1/review.md) still apply. The four-bit indices bound the two schedules before $60. Known calls enter at $EFB7. Neither the neighboring layout nor comparisons with other return hooks discriminate a literal from a standalone RTS. No reachability claim follows.

[Lead history](../../leads.json) retains r1-efb6 as blocked pending an independent address producer or slot contract. The [remaining questions](../../../commentary/uncertainties.md) provide no new ROM origin for the RAM jump, complete extra dispatch word or revised physical boundary. Ready leads `[]`. No new experiments or gameplay research per user direction. Next step is coordinator editorial audit and verification.
