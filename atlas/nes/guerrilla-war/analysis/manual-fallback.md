# Guerrilla War · pass-003 classification exception

The user explicitly authorized generic Data with Manual provenance and unknown meaning for the exact remaining physical ranges in pass-002. The exception waives structural proof for four bytes only. The preflight compared the saved state and current export with pass-002 and computed the complete complement including the iNES header. Decimal offset and length pairs were exactly `[[86577,1],[116600,1],[128732,1],[129240,1]]`.

| Physical offset | PRG bank | CPU alias in reviewed context | Manual region |
| --- | --- | --- | --- |
| 0x15231 | 10 | $9221 | 658 |
| 0x1C778 | 14 | $C768 | 659 |
| 0x1F6DC | 15 | $F6CC | 660 |
| 0x1F8D8 | 15 | $F8C8 | 661 |

The first site uses the PRG windows [10, 11, 14, 15]. The last three use the fixed upper pair [14, 15]. Each byte is the second $60 in a pair. A separate return instruction would be valid, and inter-routine data is equally consistent with known boundaries. The [rejection review](redirect/r02-a/results.md) found transfers to the following routines and no independent entry or spacing rule to settle these four cases. Neither execution nor a padding convention is established.

All 657 earlier regions are unchanged. Structural evidence covers 20,508 code bytes and 241,648 data bytes. The four manual assignments raise mapped data to 241,652 bytes and leave zero unclassified bytes out of 262,160. Byte identity verifies preservation only. The [investigation ledger](investigation.md) records the decision and verification.

## Edition

The [US cartridge record](https://nescartdb.com/profile/view/2892/guerrilla-war) identifies NES-GW-USA, SNK and 1989. The [US game entry](https://www.arcade-history.com/game/55190/guerrilla-war-model-nes-gw-usa) describes cooperative prisoner rescue. See [gameplay notes](gameplay.md) for local edition checks and the limits of the tested routes.
