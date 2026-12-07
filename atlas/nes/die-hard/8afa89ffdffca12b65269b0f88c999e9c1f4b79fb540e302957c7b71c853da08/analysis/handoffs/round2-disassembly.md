# Round 2 disassembly handoff (2026-12-06)

## Scope
One disassembly pass applying the round-1 redirect ready leads (analysis/handoffs/round1-redirect.md,
analysis/leads.json, evidence analysis/redirect/r1-a1/). Input checkpoint pass-002 (99.76%, 633 unknown).
analysis/state.json restored via map.load (pre-pass copy: scratch/r2/state.pass-002.backup.json); all
existing classifications preserved except the three explicit edits listed under L1-004/L1-007.
input/game.nes unchanged (sha256 8afa89ff...); toolkit untouched. Scripts/evidence: analysis/evidence/round2/
(apply.py = every annotation with its evidence text; chk_sliver.py; floor30 scripts + screenshot).

## Checkpoint / verification
- Checkpoint pass-003: maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json:
  ok true, byte_identical true, map sha256 b9306eca328f1860e6c424ae6a9e4e140d9977bff7f04451f2b439ba5cfe9731.
- map.validate ok; analysis/state.json saved; maps/current.json exported (same hash as pass-003 map).

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
(Rounded; NOT complete: 1 byte, $C7D0 = file 0x1C7E0, remains unknown.)

## Lead outcomes
| Lead | Outcome | Bytes | Annotation |
|---|---|---|---|
| L1-001 | verified/accepted | 123 | 0x1EF42 Code Static 0.9, CPU $EF32, ctx [-,-,14,15]; decode re-checked (rts-bounded, internal targets on starts, Multiply16 x2, sole LevelSize reader). No caller known; reachability not claimed. |
| L1-002 | verified/accepted | 302 | 8 bank-2 spans Data Static 0.9 (level-0 map, level-0/7 metatile tables; pointer partition + observed data reads, no fetch). |
| L1-003 | verified/accepted except $C7D0 | 206 | Data: $AFDC text 24, $BB3A OAM 39, $8F09 20, $9542 21 music, $FF6B filler 21. Code Static 0.85: 27 dead `jmp` slivers (81 B, each after jmp/rts, target = Code instruction start in same routine) + rts $BC85 (target of jmp $BC7F). |
| L1-003 $C7D0 | rejected (kept unknown) | 1 | Lone rts after RestoreScratch rts $C7CF; no reference of any kind (word, branch, jmp/jsr, RTS-trick). Unreferenced return opcode alone is insufficient (evidence-policy); no pattern basis for data. $ED4B rts;rts precedent is a jump-table target, so not analogous. Retry only with a reference or observed fetch. |
| L1-004 | verified/accepted | 17 (reclassified) | Regions 998/999 Data->Code Static 0.9: $845B noise-stream SkipArgs twin (jmp $83FC), $879B `lda #$01; jmp SndChannelSkipArgs`; ctx [12,13,-,-]. |
| L1-007 | verified/accepted | 1 | 0x1C2F4 Code 1.0 (IRQ vector $FFFE=$C2E4, rti); region 1005 shrunk to 0x1C2F5/214 Data, evidence kept. |
| L1-009 | deferred | - | Optional specific-format refinement; commentary/redirect job, no classification gain. |
| R1-010 | not this phase | - | Commentary naming (EF32 routine, SndNoiseSkipArgs, SndCmdSkip1, IrqHandler, slivers). New regions carry no labels so commentary can name them. |

## Per-bank counts (code / data / unknown bytes)
| Range | Code | Data | Unknown |
|---|---|---|---|
| iNES header | 0 | 16 | 0 |
| PRG 16K bank 0 | 9 | 16375 | 0 |
| PRG 16K bank 1 | 9 | 16375 | 0 |
| PRG 16K bank 2 | 10569 | 5815 | 0 |
| PRG 16K bank 3 | 6511 | 9873 | 0 |
| PRG 16K bank 4 | 4173 | 12211 | 0 |
| PRG 16K bank 5 | 12172 | 4212 | 0 |
| PRG 16K bank 6 | 6318 | 10066 | 0 |
| PRG 16K bank 7 (fixed) | 15270 | 1113 | 1 |
| CHR ROM | 0 | 131072 | 0 |
Code provenance: Observed 16,743 B, Static 38,288 B. Regions: 1055.

## Gameplay
Reused r1-a1 snapshots/routes. New: floor 30 (LevelIndex 1) via snap_game0 + $0497<-0, $049A<-4 (walk-out
from floor 4): "30th" card and floor-30 map rendered, player dies on arrival (artificial entry position) ->
game over. 5467 ROM instruction starts observed, 0 in Data/unknown, $C7D0 not fetched. scenarios.json updated.
Other milestones (floors 4/31-35, roof/finale, blasts, cut-scene, endings, game over) already visited in r1-a1;
no further play attempted since only 1 unknown byte remains and recent scenarios found no Data/unknown fetches.

## Remaining unknowns
- 0x1C7E0 (1 B), CPU $C7D0 fixed bank [-,-,14,15]: byte $60. Code vs data materially ambiguous.

## Deferred / next
- Commentary: R1-010 names for the new code regions; refresh source from pass-003 (commentary/annotation/run.sh).
- Redirect (if wanted): $C7D0 only - needs a reference or an observed fetch (e.g. search indirect jump tables
  resolved at runtime, or a natural floor-30/elevator-A route). Floor-30 proper play needs the elevator-A stop contract.
- L1-009 optional format refinement.
- Toolkit: TK-007 added (analysis.conflicts unsupported on NES). See analysis/toolkit-issues.md (TK-001..TK-007).
