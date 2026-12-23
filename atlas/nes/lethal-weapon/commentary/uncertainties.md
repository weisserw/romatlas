# Commentary uncertainties

Meanings that were investigated and remain open or inferred. Addresses are CPU addresses in PRG bank 7
unless noted. None of these affects the classification of a byte.

## Inferences, marked as such in the source
- UnusedAttackLo/Hi ($CF60): no instruction can reach the table. That it held a second attack choice is a guess.
- UnusedStepTable ($D80E): its values equal the resting picture of object types 0-7, which the code now
  computes. That this was its purpose is a guess; nothing reads it.
- StaleEmptyText (bank 3, $B3D5): a lone end mark, probably the empty caption of the older text set.
- StaleSfxTracks (bank 4, $A000): effect tracks nothing refers to, probably from an older version.
- PlayerShootFall and PlayerThrowFall repeat their attack's sound on landing. The behaviour is certain; that
  it is a slip is a guess.
- The bomb actor may be the bomb-disposal scene described for the game. Its effects on health, score and the
  switching interval are established.
- UpdateChannelSound loops forever on a negative note. The present instruments cannot produce one, as it would take a
  note above 115. Whether the loop is a deliberate trap is not known.
- The envelope dispatch sends the sustain stage to the release code. The behaviour is certain; that it is a mistake is
  a guess.
- Player state 8 (stunned) has a handler, but only enemies are put into that state.

## Code without a caller
Routines named *Unreferenced have no call, jump, branch, table entry or fall-through leading to them in any
bank. PlayerAltKickUnreferenced is named only by the unreachable table UnusedAttackLo. The original purpose of
the debug routines among them is not recorded in the ROM. The Stale* routines are leftover copies.

## Variables without a reader or writer
- TickDivider ($07), UnusedStackMark ($2F) and UnusedResetMark ($30) are written but no reader was found.
- SpriteCount ($2E) is read only by an uncalled routine.

## Limits of the names
- Sound effects and songs are named after the event that requests them, not after how they sound.
- Actor and boss types are numbered by role; characters were not identified.
- Named constants cover states, types, flags, record fields and layout. The plain numbers that remain are
  arithmetic, masks used once, and distances explained in a nearby comment.
