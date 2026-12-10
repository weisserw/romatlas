# Round 1 — disassembly handoff

Game: Felix the Cat (U), NES, MMC3, 128 KiB PRG / 128 KiB CHR (see analysis/gameplay.md).

## Scope
One disassembly pass: verified baseline created; static discovery from vectors and
entry contracts; broad gameplay via $0033 round-select RAM shortcut (rounds 1-1..9-3),
title/intro, attract demo; range-filtered ROM read tracing for data evidence.

## Checkpoint
- pass-001: maps/pass-001.json (identical to maps/current.json), generated/pass-001,
  analysis/pass-001-verification.json — ok true, **byte_identical true**.
- Internal store analysis/state.json. Baseline: maps/baseline.json (verified).

## Classification
ROM classification: 74.58% (195530 / 262160 bytes classified; 66630 bytes unknown).
Per-bank table in analysis/progress.md (Round 1). Status: **incomplete**.

## Findings
- PRG mode 0 throughout; $C000=bank 14, $E000=bank 15. $2B = switchable pair
  (R6=$2B, R7=$2B+1 via $C90C); select stubs $C9C1..$C9EB for banks 0..12.
- Vectors: NMI $C0C0, RESET $FFD0 (-> $C010), IRQ $C189 (all bank 14/15).
- Main loop dispatches game mode $28 through GameModeTable $C26E (8 entries).
- Objects: type $0600,x / state $0616,x; ObjTypeTable $A82C (bank 13, 48 x 4 bytes)
  -> per-type handler lists (bank 12 $8000-$80xx, $8C0F, $8F9A, $907B-$90F5; bank 14
  $C9F5, $DEDC-$DEEA) -> JMP ($0002) at $E17C. Handlers added as Static code.
- Sound engine in bank 0 (via $FF04/$FF1A, JMP ($00F0)/($00F6)).
- Demo mode: $E4=1 after ~2000 idle title frames; bank-4 $8202 replays input.
- RAM: $33 round index (0..22 = 1-1..9-3), $28 game mode, $2D pad state.

## Leads
- Consumed: L001 (attract demo) — verified, observed.
- Produced: L002 bosses (needs position RAM), L003 ending (modes 4-7 / completion
  path), L004 unreferenced fixed-bank fragments, L005 bank-0 sound tables, L006
  level data banks 1-11, L007 bank 13, L008 verify static bank-12 handlers,
  L009 ObjTypeTable field roles (deferred). Details: analysis/leads.json.

## Unresolved questions
- Can banks 1,3,5,6,7,9,11 (no code ever executed, no code-like control flow into them)
  be classified as generic data by a bank-wide structural argument (consumers via
  $2B pair selection only as data windows) rather than read coverage? Not attempted.
- Format/extent of level data and of observed-data runs (only read bytes + <=4-byte gaps).
- Which mode/flag triggers the ending; $33=23 is not it.

## Deferred work
- Read-trace the demo input stream (bank 4), music changes (bank 0), deeper stage
  scrolling and bosses (needs X/scroll RAM contract).
- Static-only code (8813 bytes) lacks execution evidence; reachability unclaimed.

## Artifacts
- analysis/investigation.md, analysis/scenarios.json, analysis/leads.json,
  analysis/gameplay.md, analysis/toolkit-issues.md (TK-001..TK-003; none blocking).
- traces/round-01/: coverage dumps cov_a..cov_f.json, read aggregates, data_reads.json,
  pre_round.snapshot.json (same-build), tools/ (traversal and annotation scripts).
