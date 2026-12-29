# Round 1 coordinator decision

Pass-001 remains structurally incomplete. The [redirect plan](redirect/r1-palette/plan.md) and [rejection review](redirect/r1-palette/review.md) concern the sole gap, physical [0x1C48A, 0x1C48B), fixed PRG bank 14 at CPU $C47A. I reproduced the [local results](redirect/r1-palette/results.txt) with the [checker](redirect/r1-palette/check.py) and inspected the selector, loader returns and competing exit patterns in the [assembly](../commentary/source/game.asm). The internal map and checkpoint have SHA-256 8d763694439007d5d0ac8eee7d5591632f2bedccd54f83248fd3f6bd7d0b1807.

The caller enters ChooseStageColors by JSR. A zero, positive, $FF or other negative mode dispatches by tail jump. The override for the last case only changes which loader returns. LoadBaseColors and LoadAlternateColors share a return, and LoadDarkColors and LoadExtraColors return directly too. The branch at $C46D targets the jump at $C477. The one at $C472 goes back to $C468. Neither leaves a fifth case or a stack obligation for $C47A.

The other fifteen mapped JMPs immediately followed by $60 have branch targets at the return. This supports those returns individually. It does not establish a convention of redundant returns after unconditional transfers. A separate stub or vestigial return remains plausible here, but neither the four split dispatch scans nor the stacked return and alias checks supply an independent contract. The apparent branch at $A476 is in bank 13. An artificial call could only demonstrate the opcode's effect.

The two consecutive 16-entry arrays start at $C47B and $C48B. Neither unsigned index reaches backwards, and the stage records and component pointers supply no spanning structure. The $60 has no repeated or aligned data pattern of its own. Even the weaker generic non-code claim would require distinguishing a spare data byte from the plausible return. This uncertainty is confined to one byte. A separate data consumer or a comparable redundant exit with independent structural evidence would change the decision.

No ready lead or supported discriminating test survives. [Gameplay routes](scenarios.json) include visits across all sixteen playable indices, defeat and victory, including debugger-assisted transitions. Replay of the same paths cannot distinguish the alternatives. No new round is warranted on this evidence. The [lead history](leads.json) records zero proposals, changes and acceptances. See [progress](progress.md) for verification and [commentary](../commentary/progress.md) for readability.

## Correction to the historical redirect review

At stage index 16, StageCards[16] shares CardTracks[0] and supplies **card ID 7**. TAY then indexes CardTracks[7], which contains **track 0**. The review's “track 7” conflates index and value. The overlap still demonstrates adjacent table reuse via forward indexing. It supplies no backward index into the palette gap.

## Round 2 final decision under the user exception

Pass-002 has full map coverage. Of 393,232 bytes, 393,231 retain their prior structural evidence. The entire pass-001 complement was `[[115850,1]]` in decimal offset and length, physical [0x1C48A,0x1C48B). The user explicitly waived structural proof only for that byte. Region 989 records generic Data with Manual provenance and unknown meaning. Fixed bank 14 at $C47A contains $60. A return remains plausible for the reasons above. The exception changes neither execution evidence nor the prior inference.

All 988 earlier regions remain identical. The [review inventory](../commentary/review.json) matches the new map at every physical span. The [strict audit](../commentary/audit.json) and [checkpoint](pass-002-verification.json) passed with byte-identical rebuilds. No pending editorial work or actionable leads remain. The [archive selections](../archive-options.json) preserve both rounds of conclusions. Only duplicate round-one instructions were marked for omission.
