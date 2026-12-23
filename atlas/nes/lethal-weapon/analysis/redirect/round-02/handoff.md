# Redirect round 2 handoff

Checkpoint round-02 is unchanged. Evidence: findings.md in this directory.

## 1. Classification
No change proposed. No byte becomes unknown and no boundary moves.

## 2. Commentary corrections (edit tools/notes/, then tools/check.sh)
| Symbol | Now says | Should say | Evidence |
|---|---|---|---|
| UpdateEnvelope (header, dispatch, @checkRelease note) | stages 2 sustain and 3 release have separate code | Stages 2 and 3 both dispatch to @release (after two shifts A is 0 and carry is set for both). `jmp @sustain` cannot be reached. @sustain runs only by falling through from an instant decay. In stage 2 the timer still holds the sustain time; when it ends, the volume falls one step per release period and the stage number stays 2 until silence. | s3 |
| UpdateEffectEnvelope | "Same stages as UpdateEnvelope" | The same flaw: `bcc @sustain` is never taken. | s3 |
| BlastHeightOffset, BlastXNibble | "at each of its seven positions", "played from the last entry to the first" | Six moves after the starting place, entries 6 to 1. Entry 0 is never read. | s3, exp-checks 1 |
| TurnIntoExplosion | "which can hurt whatever it touches" | Hurts only the other side: enemies if the player owns it, the player if an enemy does. Its first hit turns it into a spark. | s3, exp-checks 2 |
| Reset | "wait three video frames" | Waits for two vertical blanks. | s3 |
| GameNmi | "one or two status-bar items" | Two or three: both gauges, plus portrait, weapon or score in three frames of four. | s3 |
| PlayerMoveDepth | "tests the ground at both feet" | Tests one point four pixels toward the nearer cell edge, then the centre. | s3 |
| StepBoss (inline) | "less than 24 pixels below" | 24 pixels or less below. | s3 |
| DrawMetasprite (@addBase note) | the carry "can only matter for sprites cut off at the bottom" | Add: the pointer is then 255 too low. In play it happens only when Riggs falls into a pit with the gun out (picture $24); the head row is lost for two frames at the bottom edge. | s1 |
| FallIntoPit | "with both down the defeat state begins" | Add: the picture timer is not set and GameState advances at once, so PlayerDefeated advances it again and cuts the fade. In one of 20 timer and frame phases GameState becomes 13, past the table, and the game hangs. | s2 |
| PlayerDefeated | "the stage ends if both are down" | Add: GameState advances in every frame with timer 0, normally twice, so the fade-out is skipped. | s2, exp-checks 3 |
| GameStateHandlerLo | silent on range | Thirteen entries; no range check in either NMI handler. | s2 |
| DEPTH_LIMIT (optional) | "farthest the player can walk" | True as a check, but walls stop the player earlier in every stage. | s4 |
commentary/uncertainties.md: the negative-note loop cannot be entered with the present instruments; its purpose stays open.

## 3. Rejection review of the remaining questions
| Candidate claim | Decisive evidence and what it rules out | Strongest alternative | Why it stops |
|---|---|---|---|
| Q1: an uncalled routine is entered somehow | Byte search of all banks for calls, pointers, split tables, branches and fall-through (round 1). Rules out normal entry. The hang in s2 shows a wild jump is possible, but it goes to $75C4, not to a routine. | They are debug leftovers | Structure as code is settled and does not need a caller. Purpose is not in the ROM. |
| Q2: $CF60 is a second attack choice | No base address reaches it; PlayerStand and PlayerWalk both use $CF56/$CF5B. Rules out a reader, not the old role. | Unfinished table | Its form (five split pointers, valid handlers) supports the type; only the purpose is a guess and is marked so. |
| Q3: $D80E is an old picture table | Values equal max(0, type-2) for all eight types; no reader, also none in the older build | Any table with that ramp | One arithmetic match cannot prove use. Kept as an inference. |
| Order of the old builds | Compared with every bank in round 1 | One or several builds | No date or further copy. |
| TickDivider, $2F, $30 have a reader | No load of them in any bank | Debug counters | Their writes are explained; nothing depends on the purpose. |
| Bomb is the bomb-disposal scene | Effects are established (round 1, b) | Another object with a timer | The ROM has no text that names it. |
| Unfetched instructions hide wrong structure | All have static callers or are byte-matched copies. $8692 is now shown to be unreachable, yet it is a valid part of its routine. | none | More runs add coverage only. |
Reopened premise: "carry holds the low bit of the stage" was true after one shift and wrong after two; hence the envelope finding.
The earlier rejections were read again and stand; none rests only on missing execution.

## 4. Another round
One commentary pass over section 2, then the final audit. No disassembly step and no further redirect round are warranted: the only
lead is closed, no candidate has a new method, and what is left concerns purpose that the ROM does not record.

State left: PIDs 2039013 and 2041926 and scratch/ untouched, nothing started. The main daemon also holds snapshots r2_*; it was
returned to its state at entry (r2_entry). frames/ holds a clipped-fall picture and the black screen after the hang.
