# Round 1 disassembly handoff

- Scope: fresh workspace; baseline created; one disassembly pass (static discovery from
  vectors + natural traced gameplay + RAM-shortcut scenarios). Game: Defender II (HAL
  America 1988), NROM-128, all PRG code in CPU view $C000-$FFFF, prg_banks [0,1,0,1].
- Checkpoint: pass-001 -> maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json (ok, byte_identical true). Internal store:
  analysis/state.json; export maps/current.json (map.validate ok).
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).
  Per-bank counts: analysis/progress.md (Round 1).
- Region inventory: 215 regions; Code 11311 (98 Observed runs, 117 Static incl.
  data), Data 2763, Text 70, Padding 2256, Image 8192. No labels except INesHeader,
  Vectors, ChrRom; code regions are split by natural execution status, not by routine.

## Findings
- Static discovery is clean (0 diagnostics apart from jmp ($0002) at $C052);
  natural coverage (3679 instruction starts) is a strict subset of static code.
- Key RAM: $19/$1A held buttons, $1B/$1C new presses, $3E lives, $32 player,
  $5A/$5C/$5E per-player wave counters, enemy slots $0400+$20n / $0560+$20n
  ($F4 = empty), $EE wave-complete timer. See analysis/gameplay.md.
- Data map (evidence in region records): $C000 dispatch words, $C00A PPU digit
  descriptors, $C647 developer ASCII string, $C68D-$C982 mixed tables (PPU stream
  pointers, object init records for $C603, velocity/threshold tables, attract input
  script $C903), $DA30 table, $EA0A-$EF48 PPU update streams, $F800 APU period/length
  tables, $F90A SFX tables, $FB8E/$FD32 small tables, $FE59-$FFED music data, $FF padding
  runs, vectors.

## Leads (analysis/leads.json)
- Produced: L1-wave-complete, L2-ppu-task-queue, L3-c00a-extent, L4-static-islands. Consumed: none.

## Unresolved questions / deferred work
- Commentary: no routine labels/comments yet; large generic data blocks
  ($C68D-$C982, $FE59-$FFED, $EA0A-$EF48) could be split into named tables.
- Reachability (not classification) of $C016/$C056 queue, $C000 table and islands
  $C161 $C25D $CE47 $D6A9 $F8A5 $F8D1.
- Wave-complete/later waves not reached (S6/S7 in analysis/scenarios.json); 2-player unconfirmed.
- Artifacts: analysis/scenarios.json, analysis/round1/ (input log + scenario scripts),
  analysis/investigation.md, analysis/toolkit-issues.md (TI-1, TI-2; no blockers).
- Scratch traces/snapshots were in /tmp/ra-dbc6 (local, removed at phase end); replay
  from analysis/round1/natural-inputs.json if needed.
