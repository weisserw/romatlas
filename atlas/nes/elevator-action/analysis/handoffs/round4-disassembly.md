# Round 4 disassembly handoff

- Checkpoint: round4-pass-001 (maps/round4-pass-001.json, generated/round4-pass-001, analysis/round4-pass-001-verification.json:
  ok, byte_identical true, map sha256 2f2a8aa3...629b). State analysis/state.json (839 regions, 225 labelled); maps/current.json
  exported; map.validate ok. Pre-pass backups: analysis/round4/state-before-round4.json, analysis/round4/leads-before.json.
  Input: round3-commentary-001 (map = round3-pass-001, e525d5c3...bfa3).
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Code 19329 (Observed 17948, Static 1381), Data 13583, Image 8064.
- Per bank (per byte): header data 16; PRG0 code 3493 (obs 3232 / static 261) / data 4699; PRG1 code 3629 (obs 3469 / static 160) / data 4563;
  PRG2 code 6705 (obs 6096 / static 609) / data 1487; PRG3 code 5502 (obs 5151 / static 351) / data 2690; CHR image 8064 / data 128.
  0 unknown everywhere. Code/data totals per bank are unchanged from round 3; only the provenance moved.
- Tools: analysis/round4/ (daemon.py/cl.py socket /tmp/ea_b72c_r4d.sock, util.py, r4_provenance.py, r4_provenance_result.json).
- commentary/ was not touched.

## Lead outcomes
- R5-L1 verified. analysis/round4/r4_provenance.py read all 17 traces/redirect-r3-a1/cov_*.json: 5636 ROM opcode offsets, 0 not at an
  instruction start (checkcov.py on maps/current.json also gave [] and 0 observed inside remaining Static code). 39 Static regions were
  split into observed and unobserved runs. 346 instructions / 828 bytes went Static->Observed. All of them are artificial (RAM-patched).
  Each region's evidence names the scenario and patch and says that natural reachability is not claimed. Unobserved sub-runs keep their
  Static evidence plus a split note.
- R5-L2 not consumed (commentary-only); still ready for the commentary worker.

## For the commentary worker: label / region changes to adapt to
Re-prepare from round4-pass-001 and re-apply commentary/tools/ann/ (annotate.py). Kinds, extents of code vs data, and labels did not
change. Only provenance changed, through new region starts inside existing Static code regions (all Code, no new labels; label/comment
stays on the first piece). The new region boundaries:
$9B47 split at $9B4B; $9BAC whole region; $9BDD split at $9BFD; $9C8A whole region; $C12F whole region; $CADD split at $CAE4/$CAEC; $D3AD whole region; $D97F whole region; $DA6D whole region; $DAC8 whole region; $DD74 whole region; $DF39 whole region; $E0B1 whole region; $E1B1 whole region; $E1E1 whole region; $E22F whole region; $E23A split at $E244/$E24E/$E297/$E29D; $E97C whole region; $E987 whole region; $E9BC whole region; $E9D8 whole region; $E9F9 split at $EA0C/$EA0F/$EA2E/$EA31/$EA36/$EA3C/$EA41/$EA44/$EA4C/$EA4F/$EA54/$EA57; $EAAA whole region; $EACC split at $EAD1/$EAD6; $EB38 whole region; $EB4F split at $EB54/$EB5F/$EB8A/$EB8F; $EBF0 split at $EBF3; $EC00 whole region; $EC08 split at $EC0E/$EC11; $EC2C whole region; $EC3F whole region; $ECAB split at $ED07/$ED0A; $ED3C whole region; $EE0B whole region; $EE3D split at $EE6D/$EE70/$EE88/$EE93/$EEDA/$EEDF/$EEF2; $F04D split at $F05D/$F068; $F14A whole region; $F18C whole region; $F1BB whole region.
Update any "Static"/"not observed" wording for: EnemyFallShaft/EnemyCrushed (), SetEnemyCarAnim Alt/SetEnemyHopAnim/EnemyHop (),
EnemyWait (), PlayerCrushed (), TaskEntry_10 posed-target hit boxes (), EnemyStairs end (), AlignWithCar edge part
(BDD-BFC; interior BFD-C41 still Static), EnemyCheckShaft board (), @ActionJump (), CheckCarArrivedBelow carry (BAC).
Say "executed in an artificial (RAM-patched) scenario", not "reachable". Also apply R5-L2 (a)-(e).

## Gameplay
Not driven this pass. The handoff said no further driving unless substantial gains were evident. Remaining Static code (1381 B in
about 152 regions, mostly 1-3 byte branch stubs) needs specific state contracts (see round3-redirect.md residuals), not more random play.

## Unresolved / next
- Static code 1381 B: AlignWithCar interior $9BFD-$9C41/$9C44 (e6 negative), door-state bullet tests $D4EC/$D385, 2P alone remainder
  $BC1F/$BC6A, PlayLife $BED4/$C0A2, CarPositionClass $9946-$99B6, sound $F7B0/$F9EB, short branch stubs. These are redirect work if wanted.
- Generic data remainders unchanged: $D270-$D275, $E676, $F2EC-$F2FB, $F34A-$F357, $F378-$F385, $F394-$F4BC. EnemyActionTable end is
  adjacency-only.
- R1-L1 CHR-resident routine still blocked (TI-004).
- Toolkit: no new issues found this pass (TI-001..TI-007 unchanged; analysis/toolkit-issues.md).
