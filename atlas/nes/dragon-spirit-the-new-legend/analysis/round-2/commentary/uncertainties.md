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

# Round 2 additions / revisions

- Round-1 items resolved by pass-003: the arctangent code ($C521 Atan_Octant), spawn exit
  ($F25E ObjSpawn_Abort), $BAD6 (Col_DeleteObject), $AE09 (DrawScoreSprites) and all opcode
  handlers are now classified and documented.
- PlayerEffect 1-32 (bank 11): mechanics exact; 'power-up item' role inferred from the effects
  and the drop chain (Obj_PickDrop -> SpawnDrop sets ObjLink -> op $95), scripts not traced.
  Player_StateEvent event numbers 0-7 have no established game meaning.
- PlayerState values: $80 hit recoil, $84 death animation, $88/$A0/$A4 post-death, $90-$9C and
  $A8-$B0 scripted flights, $B4-$BC area-end fade are from static reading; which dragon forms
  the normal states ($04-$30, $18 special-cased) represent is unknown.
- Object type $1D as a common start-up script for spawned bullets/spreads (SpawnAllocSlot
  stores the type script as return pointer) is a static hypothesis.
- PPU command $16 (digit ruler) and the debug routine Debug_Pad2Controls look like
  development leftovers; reachability of the debug routine is unknown (no reference).
- Probable original bugs (documented, not changed): op $31 adds a stale Temp0 ($54) to
  ObjYHi; ops $E7/$E8 read their operand via (ScriptOffset),y; sound command $F8 spins
  forever on operands other than $FF/$FE.
- Unattributed data: $D2DE-$D308 (43 B) and $D4C9-$D4DE (22 B) have no identified reader;
  parts of bank-13 $AF63-$B38C between labelled tables are reached only through immediate
  bases ($B017, $B0B7, $B215, $B2CD) and are not split per record.
- L012 (4 B Unknown) unchanged: bank 13 $B618-$B61A and bank 14 $C15C.
