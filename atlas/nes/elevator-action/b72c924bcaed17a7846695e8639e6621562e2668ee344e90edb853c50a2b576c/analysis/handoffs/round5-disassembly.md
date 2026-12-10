# Round 5 disassembly handoff

- Checkpoint: round5-pass-001 (maps/round5-pass-001.json, generated/round5-pass-001, analysis/round5-pass-001-verification.json:
  ok, byte_identical true, map sha256 a9a118ab...6401). State analysis/state.json (849 regions, 225 labelled) = maps/current.json;
  map.validate ok. Input round4-commentary-001 (map = round4-pass-001, 2f2a8aa3...629b). Pre-pass backups:
  analysis/round5/state-before-round5.json, analysis/round5/leads-before.json.
- ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown). Code 19329 (Observed 18359, Static 970), Data 13583, Image 8064.
- Per bank (per byte): header data 16; PRG0 code 3493 (obs 3357 / static 136) / data 4699; PRG1 code 3629 (obs 3580 / static 49) / data 4563;
  PRG2 code 6705 (obs 6239 / static 466) / data 1487; PRG3 code 5502 (obs 5183 / static 319) / data 2690; CHR image 8064 / data 128.
  0 unknown everywhere. Code/data extents unchanged; only provenance moved.
- Tool: analysis/round5/r5_provenance.py (self-contained; starts run.py serve, loads state, --apply validates/saves/exports).
  Result: analysis/round5/r5_provenance_result.json. commentary/ was not touched.

## Lead outcomes
- R6-L1 verified. 22 traces/redirect-r4-a1/cov_*.json: 5494 ROM opcode offsets, 0 not at an instruction start of a Code region;
  checkcov.py on the new maps/current.json: [] and 0 observed inside remaining Static code. 27 Static regions split (20 wholly
  observed; the redirect handoff's "13 whole" was an undercount, byte totals agree). 187 instructions / 411 bytes Static->Observed,
  all artificial (RAM-patched); each region's evidence names the r4-a1 scenario(s)/patches and says natural reachability is not claimed.
  Unobserved sub-runs keep their Static evidence plus a split note.
- R6-L2 not consumed (commentary-only); still ready for the commentary worker.

## For the commentary worker: label / region changes to adapt to
Re-prepare from round5-pass-001 and re-apply commentary/tools/ann/. Kinds, code/data extents and labels did not change (225 labels;
the only labelled region touched, DispatchF953_Case4 $F9EB, keeps its label/comment). New region starts inside formerly Static code:
$9967 split at $996B/$9984; $9996 split at $99A0/$99A7; $9BFD split at $9C07/$9C0B (unobserved $9C07-$9C0A = linked-car ElevLink remap);
$BC6A split at $BC95 (unobserved $BC95-$BC9A = P1-alone dec/jmp with lives); $CAE4 split at $CAE9; $D882 split at $D887; $DF52 split at $DF58.
Whole regions now Observed (no new boundaries): $9876, $9932, $9946, $99B4, $9C44, $BC1F, $BED4, $C0A2, $D4EC, $D762, $D7F2, $D824,
$D837, $D859, $D88E, $D8A8, $D937, $E244, $E297, $F9EB.
Update "Static"/"never executed" wording for: CheckPitCrush interior/@Bit0Window and MarkCar ($9BFD/$9C44), PlayerStand crush branch
($D762) and door scan/enter/stay/leave ($D7F2-$D8B2, $D937), TaskEntry_12 in-door bullet window ($D4EC; game.asm line ~8024 says
"never executed"), 2P lives loops ($BC1F/$BC6A), PlayLife restart beside door ($BED4), SentBackUp tail ($C0A2), SndCmdSetSweep
($F9EB), CheckWalkAhead/CarPositionClass ($9932/$9946/$9967/$9996/$99B4), PlayerCrushed/CrushStep pit ($E244/$E297), $CAE4, $DF52, $9876.
Say "executed in an artificial (RAM-patched) scenario", not "reachable". Also apply R6-L2 (a)-(e).

## Gameplay
Not driven this pass (no substantial gains evident; all bytes classified; remaining Static code needs specific state contracts).
analysis/scenarios.json unchanged.

## Unresolved / next
- Static code 970 B in ~142 regions, mostly 1-3 byte branch stubs. Deferred in round4-redirect.md / r4-a1 attempt.json "deferred":
  enemy pit-crush jmps $E8B1/$E974/$EC62, $9C07, $CAE9; $D385; $F7B0; rare branches $EAFD/$EBAC/$E036/$CD4B/$996B/$DCF8/$A2F8.
  Provenance-only, rising cost per byte.
- Generic data remainders unchanged ($D270-$D275, $E676, $F2EC-$F2FB, $F34A-$F357, $F378-$F385, $F394-$F4BC); EnemyActionTable end adjacency-only.
- R1-L1 CHR-resident routine still blocked (TI-004).
- Toolkit: no new issues found this pass (TI-001..TI-007 unchanged; analysis/toolkit-issues.md).
