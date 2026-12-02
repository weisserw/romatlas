# Round 1 redirect handoff (attempt r1-a)

Status: COMPLETED. Input checkpoint pass-001 (maps/current.json == maps/pass-001.json,
unchanged). Map, state, source, ROM and binary untouched; no new checkpoint.
ROM classification: 100.00% (24592 / 24592; 0 unknown). Unknown complement: empty.
Records: analysis/redirect/r1-a/ (static-findings.md, scenario scripts, input logs,
coverage JSON, comparisons, logs, two snapshots, three screenshots).

## Main finding: round-1 "gameplay" was the attract demo
- Toolkit TI-3 (analysis/toolkit-issues.md): NES `emulator.input` ignores the documented
  `button`/`pressed`; it takes `{"port":1,"buttons":[held set]}`. Round 1 sent no input,
  so GameActive ($35) stayed 0 and every "1P game" observation (S3-S5, evidence texts of
  Observed regions, $3E as lives) came from the demo. This also explains L1's failure:
  WaveEndSequence only runs in GameStateUpdate's GameActive branch.
- Natural real game now works: 120f, Start 6f (menu), 60f, Start 6f. Natural scenario A
  (1P game A, 5950 frames, menu/play/pause/bombs/deaths/game over->title) fetched 4668
  instruction starts; scenario B (2P game B via Select x3, 9570 frames: hand-overs,
  P1 GAME OVER screen, natural stargate warp) 4781. Union 4824 starts, every one at a
  static instruction start (0 outside code; no contradiction to the map). Natural A+B
  fully fetch 50 regions now marked Static (1086 bytes) and partially fetch 21 more
  (natural-AB-union-vs-pass-001.txt). Replay is deterministic (replayA.log).

## Gameplay progression (analysis/scenarios.json)
- Visited: real 1P game + natural game over (S9), 2P game B with hand-over and P1 game
  over (S8), wave complete -> "ATTACK WAVE n COMPLETED / BONUS" screen -> next wave (S6,
  artificial), waves 2-5 with tiers 1-3, late terrain from wave 4, bonus ship at 20,000,
  stargate warp, special groups Obj0540 (saucer chasing the ship) / Obj05E0+0600 /
  Obj0620 (S7, artificial; patches recorded in *-inputs-and-patches.json).
- Ending: none exists in code (S10 unavailable; SF-6). Deferred: falling-humanoid catch
  (S11; rare interaction, code already classified).
- Never fetched after all scenarios: 341 instruction starts / 705 bytes
  (never-fetched-after-all-scenarios.txt), mostly explained: RunPpuQueue/Enqueue
  $C016-$C072, islands, ScoreAreaSwap $E897-$E8CB ($A1 invariant 0), IRQ $CA9E,
  SubtractPoints/negative score $C25D/$C2B2-$C302, FallingHumanoid $DFFD-$E028,
  one SFX $F9AB-$F9FF, small branch tails.

## Static findings (static-findings.md)
- SF-1 $C00A extent: 3 records proven by the complete caller domain (immediates
  $F0/$F1/$81 -> nibbles F,0,1; 8 rejected by cmp #$09) plus independent code at $C016.
- SF-2 queue $C016/$C056 and table $C000: no reference of any kind; reachability negative.
- SF-3 $A1: no direct writer produces a nonzero value from 0; $E897-$E8CB unreachable
  (indirect zero-page stores not exhaustively excluded).
- SF-4 islands $C161/$C25D/$CE47/$D6A9/$F8A5/$F8D1: alternate entries, no caller.
- SF-5 $F90A-$F919 (16 bytes incl. $F919) unread; SfxSweepA/B read at index 1..12;
  song 0 never loaded (HighestSetBit 0 -> stop).
- SF-6 no ending/wave cap. Slow timers (11-frame step) confirmed at runtime.

## Leads (analysis/leads.json)
- Consumed/updated: L1-wave-complete -> verified; L2-ppu-task-queue -> closed
  (reachability negative); L3-c00a-extent -> verified; L4-static-islands -> closed.
- Produced (ready):
  - L5-real-game-provenance (high): upgrade Static->Observed for regions fully fetched in
    NATURAL scenarios A+B, split the 21 partial regions at fetched instruction runs, and
    correct round-1 evidence texts ("1P game play" -> attract demo). Recipe in the lead;
    reuse saved coverage (physical offsets) or replay the input logs. Artificial coverage
    must stay evidence-only (not Observed).
  - L6-commentary-corrections (medium): SF-1..SF-6, special-spawn conditions, menu/2P flow,
    demo-vs-game correction, tentative Obj0540 = saucer chaser.

## Classification/structural proposals
None. No byte changes kind; no code/data boundary is contradicted by new evidence. The
only map work proposed is provenance/evidence correction (L5).

## Recommendation
Run another disassembly pass for L5 (provenance/evidence correction, new checkpoint) and
a commentary pass for L6. Not a terminal stop, so no rejection review is required; there
are no rejected structural candidates (unknown complement empty).

## Deferred avenues
- Enemy-group game names (beyond the saucer): needs sprite/CHR correlation per kind;
  readability only. Sound-effect-to-event mapping: per-bit audio capture; readability only.
- Natural wave completion: random input did not finish a wave in 5950/9570 frames;
  the artificial route covers the code; a scripted aiming bot is low value.

## Toolkit
TI-3 added (confirmed bug, input API mismatch). TI-1/TI-2 unchanged (TI-2 slowdown:
~3.4 traced fps dominated this pass's wall time).
