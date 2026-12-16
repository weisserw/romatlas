# Round 1 commentary handoff

Status: COMPLETED (current-source readability for all classified source). Final
editorial audit not run (reserved for final acceptance; review.json editorial_audit
= pending).

- Input checkpoint: pass-001 (maps/current.json == maps/pass-001.json, sha256 e5f45237...5705).
  Commentary prepared with `python3 /root/romatlas/scripts/commentary.py prepare`
  (frozen before/, baseline.json, phase1-state.json in commentary/).
- Buildable source: commentary/source/game.asm (ca65; single file, 8201 lines).
- Reading copy: commentary/reading-after.asm (refreshed with `commentary.py read`).
- Verification: `commentary.py verify` -> ok, byte_identical true
  (commentary/verification.json).
- How it was made: commentary/tools/ (apply.py + ann/*.txt) applied labels, equates,
  operand symbols and comments to before/game.asm; each batch was assembled and
  byte-compared. source/game.asm is now the maintained artifact.

## Covered scope
All 215 scaffold entries (header, PRG $C000-$FFFF code/data/text/padding, vectors,
CHR note) reviewed; 447 review units. 414 global labels (all jsr/jmp targets), 425
local branch labels, 223 equates (RAM map, hardware registers, OBJ_* record fields,
SLOT_EMPTY); no raw numeric memory operands remain. Tables emitted as named
.incbin slices or .word lists (task handlers, stream pointers, vectors).

## Readability assessment
Routine-level explanations exist for every routine and table: frame structure
(Reset/MainLoop/NMI/GameStateUpdate/GameplayFrame), PPU stream format and buffer,
ScreenSetup commands 1-12, BCD scoring, timers, joypad filter, RNG, object record
layout and shared mover/drawer/collision, spawning/materialise, enemy kinds,
stargate warp, smart bomb, wave-end and game-over sequences, scanner, sound driver
structure and music format. Weaker spots (acceptable, candidates for the final
editorial pass): individual sound-effect routines and enemy-kind velocity helpers
are described at routine level only; 60 branch labels remain mechanical
(@loopN/@skipN).

## Examples
- RunPpuQueue ($C016): jmp (Tmp2) dispatcher with pushed return #>(RunPpuQueue-1).
- PpuStreamRecord/PpuWriteStream ($C0DE/$C120): stream format documented once; all
  stream starts in $EA0A-$EF48 named (PlayfieldStream, TitleStreamA/B, ...).
- MoveObjects/AddXWithSectorWrap ($E6F8/$E76B): status 0-4 = world sector.
- PlaySound ($CE5B): sound number -> request bit in $FF/$FE/$FD.

## Unresolved meanings (see commentary/uncertainties.md)
Enemy group identities for Obj0540, Obj05E0/0600, Obj0620, $0560/$05A0 records;
Var34/36/37/39/3C/0104 partly; ScoreAreaState only set by static code; sound effect
identities; $F90A-$F918 unread bytes; $0100=$0F at reset.

## Structural questions for redirect (evidence-policy: structure vs reachability)
1. Reachability only: RunPpuQueue/EnqueuePpuTask and table $C000 have no observed
   caller; a bounded trace search for writes to $0300-$032D would settle it.
2. ScoreAreaSwap ($E888) static branch $E897 and ScoreAreaState: is any writer of $A1
   reachable (none found statically)?
3. Runtime check of the slow-timer reading: patch $EE=$20 during play and step ~400
   frames to observe WaveEndSequence (lead L1); round 1's stall may have been paused
   or the explosion path skipping TickTimers.
4. Song 0 header ($FE5D) and $F90A-$F918: confirm no reader (data classification
   unaffected).

## Remaining gaps
None in readability scope. Classification remains 100% (unchanged). Corrections
appended to analysis/gameplay.md. No new toolkit issues found (commentary.py
prepare/verify/read worked as documented).
