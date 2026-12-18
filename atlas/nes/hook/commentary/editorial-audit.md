# Editorial audit

Round 2, baseline pass-002-final. Result: passed, with the open points below.

## Scope

- Read once from top to bottom in a compact rendering of the source: all 505 code routines and the comments of
  individually described data, RAM and constants.
- Not read one by one: members of generated data sets (sprite frames, sound patterns, wave records, pictures and the
  like). Two members per set were read. The rest share the same template and numbers from the pointer tables.
- No new play. Statements about runtime behavior rest on the round 1 redirect logs.

## Checks

- Header against code for every routine, inner notes against the instruction below them.
- Names that no longer fit, the same thing called by two names, claims stronger than their evidence.
- Raw immediates in comparisons and bit operations were listed and gone through. Two with a known role were named.
  The others are timers, positions, loop limits and masks.
- `apply.py` reports no problems; `commentary.py verify` and `audit` are ok and the build is byte-identical.

## Found and corrected, beyond lead R1-L5

- Wrong: InitGhost "first rises" (it stays, then leaves); UpdateShot "knocks back"; health bar scale (a segment is 16
  points); LeftSpeedReached "at one pixel" (only above); ball and chain "falls off when he leaps" (turning jump, hit from
  behind or defeat); the two turning jumps "exchange sides"; the end of the placement lists (both bytes count, one for
  each scan); HUD note about StageEndDelay; a claim about HudItemSprites that nothing supports.
- Two notes stood above the wrong instruction (UpdateGhost, UpdateBallThrower).
- Stale names: ship tables that hold whales, walking frames that show Peter looking around, vague global labels.
- "Punch", "blade" and "food" used for things named differently elsewhere.
- Some notes that only repeated the routine header were removed.
- New finding: UpdateAnvil stores the player's X high byte in the wrong slot. Static evidence only.

## Remaining

- Creature names, the reason for the ship sway and the reason for the zero byte at 7:FC20 are inferences and worded so.
- Frame names were not compared with play.
- A few long data-move routines (sprite drawers, uploads) are explained at the first of their kind, not in each copy.
- See uncertainties.md for everything else.
