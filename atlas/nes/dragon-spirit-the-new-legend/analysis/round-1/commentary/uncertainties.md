# Commentary uncertainties (round 1)

- Object-script opcodes: 256 primary + 54 extended handlers decoded from ObjOpTableLo/Hi and
  ObjOpXTableLo/Hi (bank 15). ~45 have a stated purpose; the rest are mechanical summaries
  or lie in unknown bytes (analysis/commentary-table-targets.json).
- Main states $0A-$0F, $13-$22: screen roles (area end, ending, credits, game over) are
  inferred from the layouts/objects they set up, not from runtime observation.
- PlayerPower ($4C), PlayerSpeedOfs ($4F), PlayerShotBoost ($52), ContinueCount ($4E),
  AreaVariant ($1B), AreaRow/AreaSubIndex ($48/$49), Split* ($0323-$0329), ObjFlags ($07B9)
  and several object arrays ($06C9, $06DD, $0769, $077D, $07A5) are tentative or unknown.
- DragonHP ($53) nibble interpretation (max/current) is from Player_RefillHP and the damage
  path in bank 13; consistent but not runtime-checked.
- ResetStub/PRG mode: assumes the MMC3 powers up with bank 15 at $E000; the stub writes 0 to
  $8000 before jumping to $C000.
- Bank 1 text/layout records are read through the $8000 window at $8990 (= bank offset $0990);
  their format is unresolved (lead L001).
- Unknown code-like gaps reached by tail jumps from classified code (e.g. $C521 arctangent,
  $F25E spawn exit, $BAD6 collision tail, $AE09 score sprites) are named only by reference.
