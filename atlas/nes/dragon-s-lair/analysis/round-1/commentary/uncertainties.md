# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- Fixed-bank tables at $8798/$977D/$980E/$989F/$9997/$BE93/$BE9C/$BEC5/$81E2/
  $81EA are linked to bank 6 on the static assumption that the default bank 6
  is mapped (MapBank6 restores it after every temporary switch). Not proven by
  observed data reads.
- DirkControl/DirkHitFlagsB bit meanings beyond the joypad mapping (bits 0-5
  of DirkControl) are mechanical only; they feed the actor state transitions.
- WeaponLevel, SpecialCharges, LevelGoalFlag, the lift mechanism (F447/F487),
  the class-$28/$30 hit handlers and the level-0 "drawbridge" reading are
  tentative interpretations, marked as such in the source.
- Banks 0-2 contents: CHR descriptor evidence for banks 1-4 (VramBlockTable)
  and bank 2 column data; bank 0 as raw sprite tiles is unconfirmed.
- Unknown ranges with code-like decodes and consumer evidence: bank 3
  $8472-$8491, bank 4 $A577-$A59F, fixed $C156-$C15F and $D0DA-$D0F8, bank 5
  $8989-$8A68 (leads L-008..L-011). Commentary does not reclassify them.
