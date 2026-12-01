# Round 2 redirect handoff (Cowboy Kid, NES MMC3) - attempt r02-a

Status: COMPLETE. Progression frontier closed: final boss, last boss and ending/credits were
visited using artificial shortcuts. No correction leads. There is no classification work.

## Scope and checkpoint
- Input checkpoint pass-002 (100% classified, 0 unknown). Commentary gate met
  (round-02-commentary.md, audit ok).
- Research is in analysis/redirect/r02-a/: gameplay-r02a.md (contracts, experiment table,
  coverage), tools/, scratch/ (frames, coverage JSON, 3 kept snapshots, 23 MB),
  leads.before.json and scenarios.before.json.
- No map, state, source, ROM or toolkit change. input/game.nes is unchanged. The configured binary was
  used through run.py serve. All servers I started are stopped. Disk is about 2.0 GB free.

## Findings
1. **Corrected premise (reopens L004).** r01-a's final-room snapshot had PauseFlag=1 because
   Start had paused the game. It is not an event gate. r01-a E6 sent input while the game was paused.
2. **Final-room boss contract.** AreaA8ExitCheck (24:$817B) sets BossPhase 1 once a player is
   at page 6 with X>=$3A in entry $A8. After an unpause and a walk right, the boss started
   naturally (FinalBossInit/Place, HP $48). Defeat used a shortcut ($0700=1, $0479=$F0) ->
   BossPhase $F0 and $0159. A key spawned (Stage8EntryEvents). Picking it up and pressing Up at
   door 3 led into the stage-8 building (entry $A9). Doors open by standing on the exit cell
   and pressing Up. Locked doors use ItemCount ($06A2) as a key count.
3. **Last boss (Boss8) contract.** Area kind 7 is the boss arena ($2D, $3C, $51, $88).
   Stage 8 area $88 (entry $BA) runs script $0A (dialogue, then a pitfall to $B5/$86). With
   SeqTimer bit 4 set ("pitfall off") it runs script $0B (dialogue, then EvtCmd_DE -> fight).
   Both visits were reached with the door-transition warp ($E6=$3A $E9=$BA $E5=1 $81=4).
4. **Ending.** After the Boss8 defeat shortcut ($06FE=1, $0479=$F0, $0491=1): BossFightCleared
   (stage 7) -> entry $FE (area $41) -> entry $FC (area $AC). The sunset ending, the credits and
   "the END / PRESENTED BY ROMSTAR" then play. The screen stayed static up to 9000 frames.
5. **Q4 confirmed (artificial).** With the timer at 0:01, CheckStageTimeUp ran $F17C, then
   $8075 (bank 28, pair $0E) = JT_GameOver, and the title screen appeared.
   **Q5 resolved (static).** $0139 is a 2-bit frame phase counter that UpdatePlayers
   (31:$EFC8) increments and masks with &3. Its bit 0 alternates the enemy AI slots.
6. **Classification check.** The coverage replay executed 13458 unique ROM offsets (8849 new).
   None is outside a Code region. The three confidence-0.6 stubs were not executed, so there is
   no new evidence either way. 219 Static code regions gained observed execution in these
   artificial scenarios.

## Leads (analysis/leads.json)
- Ready:
  - **L012** commentary facts: $0139, ItemCount key use, kind-7 arenas, the SeqTimer
    bit-4 pitfall flag, the ending entry chain, and Q4/Q5 resolved. Commentary only.
  - **L013** (optional) provenance/evidence note for the 219 Static regions with observed
    artificial execution (scratch/cov2.json).
- Updated: **L004** is verified (final boss, Boss8 and ending visited; S20-S23).
- Deferred: **L011** real boss arenas for stages 2-7 and the natural pitfall-off trigger.
- Correction leads: none. No observed execution and no static evidence contradicts the map.

## Rejected / deferred avenues
- **Stage 2-7 bosses in their real arenas.** One warp (RB2: $E9=$3D with a guessed $E6=0)
  hung in GameState 4. The missing fact is the arena entry-point id. L011 has the recipe:
  read the flags of the exit record naming $3D/$52/$68 with tools/exits.py. Boss AI was
  already exercised in r01-a (S16).
- **Fighting the bosses without the HP shortcut.** Not pursued. The final-room boss is
  vulnerable only while MoveScript<4, and 1200 frames of B taps did no damage. Damage and
  defeat code paths were reached by the shortcut, which is enough for coverage.
- **Low-confidence stubs.** There is still no reader and no executor. The competing "padding"
  interpretation is not supported or refuted by the new runs. The round-2 acceptance stands.
  No new method beyond a caller search, which r01-a already did, is available.

## Recommendation
No disassembly cycle is needed for classification (0 unknown; no correction leads). If
desired, run a short commentary pass for L012 (and optional L013 bookkeeping). After that,
final verification/acceptance. L011 is optional gameplay coverage only.
