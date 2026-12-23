# Round 1 disassembly handoff (Lethal Weapon, NES, MMC1)

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Checkpoint: maps/round-01.json, generated/round-01, analysis/round-01-verification.json (byte_identical true).
Rebuild the map: tools/annotate.py --apply with a `tools/rpc.py daemon` running.

Kinds: Code 16774, Data 98722, Image 118784, Padding 27300, Text 580 bytes; 587 regions.
Fetch coverage: 6029/7457 mapped instructions (80.9%), 3804 in the unpatched natural-input session.
Tracing was windowed, so unfetched does not mean unexecuted (SwapCharacter visibly ran outside a window).
The only traced fetch that is not a mapped instruction start is $F8FA, the BIT-skip entry inside $F8F9.

## Bank layout (16 KiB PRG banks)
- 0-2: levels 1-3, each 5 metatile arrays x 3 stages and three 240x13 maps.
- 3: screen metatiles and maps, stage text, DrawTextChar $A032.
- 4: sound (music $80A3, SFX $9994). 5: metasprites and animations.
- 6: object extents and the level script (15 parallel arrays x 1042). 7: fixed, all game logic.
- CHR 0-28 tiles; 29-30 old program residue; 31 blank except one byte.

## RAM (from code and patch tests)
- $00-$03 MMC1 shadows (ctrl, chr0, chr1, prg); $05 frame counter; $0A RNG; $15/$1D/$1E pad state; $2D pause.
- $33 game state (table $C4D8); $3D weapon mode (0 hand, 1 gun, 2-4 carried), $3E previous mode.
- $3F/$40 ammo and $41/$42 health per partner; $43 active partner (0 Riggs, 1 Murtaugh).
- $44-$48 temporaries and indirect jumps; $68 level, $69 area; $6F-$8B script array pointers.
- $04C0/$04C1 camera; player $04E3/$04F0 X, $04FD depth, $050A/$0517 height, $053E animation.
- $053F-$0542 enemy slots; $0545+ six object slots; $056C+ object type; $0599 player state; $05C0 active health.
- $05DE script index; $05DF scroll lock; $05E1-$05E4 score; $05ED/$05EE projectile protection.
- $05F1 stage 0-8; $05F3 continue cursor; $05F5 screen id; $05FC script delay; $0659 music, $065A SFX request.

## Mechanics
A script record fires when the camera equals its trigger. Handlers $F073-$F25D spawn enemies, lock/unlock
scroll, spawn items, play music, end the stage ($F226) or the game ($F238). The resting partner regains 1 health
and 1 ammo per 32 frames up to $20 ($C996). Details and sources: gameplay.md.

## Milestones
Visited with RAM patches: all nine stages, three map screens, ending, credits, game over, continue/end.
Stalling enemies were cleared by patch, so bosses were not fought to a natural finish.
Natural play covers boot to an early enemy wave of 1-1 only. Recipes: scenarios.json.

## Open (semantics or reachability; no bytes unknown)
leads.json Q1-Q5. Deferred: clearing a stage naturally, natural boss defeats. Many labels are still
Sub_7_XXXX; naming is commentary work.

## Left behind (cleanup command was denied by the permission system)
- Two idle `tools/rpc.py daemon` sessions with their run.py/romatlas children: PID 2039013 (main, socket
  romatlas-fef1c4be, snapshots title/s0stall/end0-end8/x1/continue) and PID 2041926 (natural, socket fef1-w1).
  Nothing needs them; both may be stopped by PID. Do not match by name: other workspaces may run the same tool.
- scratch/ holds superseded files; cited logs and frames were copied to analysis/evidence/.
