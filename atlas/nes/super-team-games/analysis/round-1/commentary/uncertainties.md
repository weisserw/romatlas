# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 redirect questions. Check if a separate calling contract justifies the two bytes between PrepareStride and MoveStride at physical $1FB1. The latter uses Y for zero and negative actions only. Check encoded return destinations for the isolated byte at physical $7708, distinguishing it from the neighboring exit and branch target. See analysis/investigation.md. Neither interval has been reclassified.

The two intervals appear at source/game.asm lines 4378 and 10112. The loop at MoveStride can change speed and reload Y itself only after its first lookup. A proposed second entry should explain its first index and why it could bypass clearing the motion flag. DriveRacer at line 10100 returns after forcing contacts, and its nonzero branch enters DriveActive at 10121. Check any candidate alternate caller against both paths. No further structural questions arose.

Object roles, jump and balance interpretations follow field updates, sprite and collision consumers. Exact event identities for some subphases, individual pose and music IDs, the short tag after task limits and the prefix before CompositeDirectory remain uncertain. Tournament advancement and real mat behavior were read statically. The controller limitation is tracked as NES-01.
