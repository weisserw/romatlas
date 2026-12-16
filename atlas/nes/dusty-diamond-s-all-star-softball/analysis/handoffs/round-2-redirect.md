# Round 2 redirect handoff (attempt analysis/redirect/r2-b3)

- Input checkpoint: pass-002 (maps/current.json == maps/pass-002.json), commentary round 2 complete.
  ROM classification: 100.00% (262160 / 262160; 0 unknown). Redirect changed only research/lead
  records (analysis/leads.json, investigation.md, progress.md, this file); map/state/source/
  commentary/ROM untouched. Servers stopped. Round-1 attempt r1-a7 untouched.
- Proposed: 1 correction (1 byte Data->Code, L-015) + 2 Data->Data type/extent refinements
  (L-016 192 B, L-017 968 B). Accepted bytes: none yet (disassembly review pending).

## Methods
- Whole-map consistency audit (analysis/redirect/r2-b3/audit.py -> audit.txt) against all saved
  observed traces (traces/pass-001/obs_*.json.gz, traces/pass-002/obs_hr_seed1.json.gz; 17,542 fetched
  offsets, 18,809 edges): fetched offsets not at Code instruction starts 0; fetched starts in
  Static/non-Observed regions 0; observed edges into non-starts 0; static jsr/jmp/branch targets
  off instruction starts 1 (the known $9B99->$9B2E); maximal Code runs with non-terminal end 0;
  unofficial opcodes/BRK in Code 0; abs/indexed data reads (same bank or fixed) into Code 0.
  5 Observed regions not in saved traces are backed by r1-a7 e1/e2.json (checked).
- Symbolic .word targets in the reading copy (wordrefs.py): 305 refs/34 tables; only
  SceneFrameTable entry 0 (SceneFrame_None) lands in a non-Code region.
- E1 (natural, analysis/redirect/r2-b3/e1_scene0.py, e1.json): title snapshot idle 810 frames ->
  attract demo, press A (demo exit sets SceneId=0) traced 40 frames; power-on reset traced 30
  frames (SceneId 0 for 5 frames). 0x1D790 not fetched in either: SceneId=0 coincides with NMI off
  (MainLoop @buildScene) or the main loop disables NMI before the next NMI.
- E2 (ARTIFICIAL, e2_scene0_art.py, e2.json): title snapshot, RAM write $29=0, 2 frames traced ->
  0x1D790 fetched twice (coverage context artificial=true); consumer mechanics confirmed.

## Ready leads (details/recipes in analysis/leads.json)
| Lead | Range (phys) | Bank ctx | Proposal |
|---|---|---|---|
| L-015 (high) | split region 1498 0x1D770+33 -> Data 0x1D770+32 `SceneFrameTable` + Code 0x1D790+1 `SceneFrame_None` ($D780) | fixed [_,_,14,15] | Data->Code 1 B. Observed (artificial E2) or Static; natural reachability unobserved |
| L-016 (low) | 0x4C09+48 HitPowerTable, 0x4C39+16 HitPowerRowPtrs, 0x4C49+128 HitPowerRows (replaces 1385/1581/1386) | [2,3,14,15] | Data->Data typed; extent proven: HitPowerRow domain 0..7 (RatingSpreadTable values), stride-16 pointer tiling, ends at code 0x4CC9 |
| L-017 (low) | 0x145E2+48, 0x14612+384, 0x15F96+44, 0x15FC2+352, 0x161CB+140 (inside 1464/1467/1468) | [10,11,14,15] | Data->Data pointer tables; batgraph.py asserts closures; B_L1/C_L1 extents rely on first-target closure - check writer domains or keep generic |

## Rejected / deferred
- L-018 rejected ($9B99 beq -> $9B2E): $9B2C is an observed jmp instruction start (boundary fixed
  by fetches); $9B2E would decode as unofficial TAS $6038,y (SP := A&X) -> destructive, not code.
  The only caller (Fielder_S3_Running, jsr at 0x10BA2; the only $9B95 word in bank 4) returns when
  DeferredRequest=3 before dispatching, and $A9 cannot change in between (NMI-context code), so the
  branch is latent. Original off-by-one (slot 4 lacks its own sec/rts). Keep as emitted.
- Static-only code without known caller (item 4), reassessed, no reversion to unknown proposed:
  Seq1 handlers 1-8 and FormationStep9/Handler9 are named by immediate stores in accepted setup
  code (structural pointer references, same contract as observed handlers 0/9); scene $0F RTS is
  SceneFrameTable entry 15 (same reasoning as L-015); *_Unref routines are complete rts/jmp
  routines with coherent contracts and no conflicting data reader (audit f). 9 lone RTS bytes
  (L-013, conf 0.6) are the weakest: 7 after terminal jmp before accepted code, 2 between jmp
  ($0000) and a dispatch table whose base excludes them; no reader names them; generic data would
  be equally unsupported, so retaining is acceptable (revisit if a reader appears).
- MoveSpeedTable: already exact (32 B bounded by accepted code at 0x115E5); no change.
- L-006 gameplay milestones: deferred - no open structural question needs one now.
- L-005 remaining generic data: valid as generic; further typing is semantic, low value.

## Compact rejection review
- Claim "$D780 is data": decisive evidence = SceneFrameTable consumer (jmp (JumpVector), 16
  entries, entries 1-15 code) + E2 fetch; rules out data reading of 0x1D790; competing reading
  (table tail byte) has no consumer -> corrected via L-015.
- Claim "$9B2E boundary misclassified": decisive = observed fetch of jmp at $9B2C; rules out any
  instruction start at $9B2E in executed paths; caller guard makes the branch latent -> rejected.
- Claim "lone RTS / _Unref should be unknown": decisive = no reader/pointer (audit f/wordrefs),
  coherent routine contracts; strongest competitor generic data has no support -> retained.
- No residual unknown bytes; no further revised test survives.

## Recommendation
Run one short disassembly round to review/apply L-015 (correction) and, at the reviewer's
discretion, L-016/L-017 (typing only), then a commentary refresh of the affected markers/notes
(uncertainties 1, 3, 5) and final acceptance. If the coordinator prefers to skip type refinements,
L-015 alone still justifies the round (classification correctness).
