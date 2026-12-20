# Commentary uncertainties after redirect

The [independent bank review](../analysis/redirect/r1-bank/results.md) resolved the four structural questions in the first handoff. RepeatExitStep, PlaceAlternateShip, BeginSpriteSlice and MultiplyBySixteen have coherent static roles. They remain without established incoming edges. CycleObstacle's final drawing jump uses the opcode from bank thirteen and its operand from bank fourteen.

Bank eleven has separate kind, pose, raw sprite and motion directories. The FF-length motion headers need not have three readable lanes. A second short header at $9FA2 and a five-sprite pattern at $86B2 lack their own directory words. Normal selection of these records is unproven. A pose nibble alone does not show that every kind has sixteen independent poses. Other unresolved layout details include unused dictionary quartets, unreferenced table bytes and the precise visual identity of some pieces. Zero runs do not establish space safe for reuse.

The two recording ranges and audio command boundaries are supported by the consumer checks. Bank nine occupies different CPU windows during demo playback and NMI sound. Coverage of the command streams does not establish that the game plays every byte. Likewise, the final fight and ending shortcut confirms the six phases and special-game transition under artificial conditions. It does not demonstrate an unassisted clear or subsequent completion.

Names describe observed or statically inferred behavior. Boss numbering follows stage dispatch. Several fields in the object pool and scene workspaces change roles between encounters. No material classification dispute remains from this review.
