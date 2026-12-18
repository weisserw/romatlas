# Round 2 commentary handoff

Status: COMPLETE. Baseline pass-002-final, 1740 of 1740 regions, 505 of 505 code regions. Classification unchanged.

## Changed

- New regions 7:FC00 and 7:FC20 described; SoftReset uses SoftResetWriteTarget.
- R1-L5: all items applied after a check against code and logs. No item was rejected. Two were worded differently:
  - DrawStageMarkers: the byte at index 27 is SfxRequest for player 2, which is $FF while no sound is requested. So the
    stray tile is the normal case, not the exception.
  - WalkAcceleration: only class 17, one of the two ice classes, is absent from the maps; class 18 is kept as ice.
- Editorial reading: corrections are listed in commentary/editorial-audit.md, names in commentary/progress.md.

## Verification

- `apply.py`: no problems. `commentary.py verify`: ok, byte-identical. `commentary.py audit`: ok, 1740 regions,
  1675 units, editorial audit accepted.
- The editorial audit status was set once and survived a later `apply.py` run.

## For the next phase

- New static finding: 3:A5F6 UpdateAnvil stores the player's X high byte in the anvil's slot. The placed anvils do not
  bring it out, so a test needs a patched position. It affects no byte and no boundary.
- Generated descriptions of data sets were only sampled. Creature and frame names are judged from pictures.
- Working files: analysis/tools/commentary/data/*.txt and apply.py. Do not edit commentary/source/game.asm by hand.
- A new `commentary.py prepare` resets the editorial audit.
