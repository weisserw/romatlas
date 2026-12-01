# Round 2 disassembly handoff

- Scope: one disassembly pass consuming ready redirect leads L001, L002a, L004, L005 (L008 left to
  commentary). Input pass-001 (state.json restored, byte-identical). No gameplay this pass (redirect
  r1-a1 already reached natural level-1 clear, failure, ending and title return; no lead needed new runtime).
- Method: deterministic rebuild by analysis/tools/annotate.py: regions_data.py extended (round-1 copy at
  analysis/evidence/round-002/regions_data.round1.py) + scratch/observed.json = r1-a1 observed_merged.json
  (kept at analysis/evidence/round-002/observed.json; copy back to scratch/ before re-running).
  242 regions, 0 rejected, validate ok. Diff vs pass-001: +11 bytes, 626 bytes Code Static->Observed, nothing lost.
- Checkpoint: `pass-002` (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json);
  verify ok, byte_identical true, map sha256 779fda29782a5309f8c024d2c385a64a31726e940f70e65087786f4fe84d21bb.
  analysis/state.json == maps/current.json.

ROM classification: 100.00% (98318 / 98320 bytes classified; 2 bytes unknown).

- Per bank (classified/unknown): header 16/0; PRG0-2 8192/0; PRG3 8191/1; PRG4-6 8192/0; PRG7 8191/1; CHR 32768/0.
  Kinds: Code 9442 (Observed 7840 / Static 1602), Data 34127, Padding 21981, Image 32768.
- Status: incomplete (2 unknown: $AEA2 file 0x6EB2, $F858 file 0xF868; round-1 rejection review stands).

## Leads
- Consumed/verified: L001 (+7 Code/Observed), L002a (+4 Data PadMarkerSprite), L004 (provenance), L005 (split).
- Not retried/blocked: L002b ($AEA2), L003 ($F858). Deferred: L008 (commentary). Produced: none.

## Changed regions (commentary carry-over)
- file 0x700F-0x7164 (342 bytes, $AFFF-$B154) is now one Code/Observed region: former Static region
  0x7135 ($B125-$B14D, SessionEnd tail) became Observed and absorbed the new $B14E-$B154 code
  (SetStateFromA continuation: sta GameState / lda #0 / sta SessionFlags / rts).
  Commentary should add the SetStateFromA label at $B14E and the L008 corrections.
- New data labels (bank 3): MoveListPtr $ABED-$AC06, RoutineCounts $AC07-$AC12, MoveList_L0..L11
  $AC13/$AC15/$AC18/$AC1B/$AC1E/$AC24/$AC2B/$AC38/$AC49/$AC4E/$AC57/$AC64 (to $AC74), unlabeled
  $AAF6-$ABEC and $AC75-$AC86; PadMarkerSprite $AE9E-$AEA1.
- Code regions re-split by provenance where r1-a1 observed starts were added (Static->Observed only,
  no boundary/instruction changes): offsets listed in analysis/redirect/r1-a1/cmp_static.out.

## Deferred
- Static code 1602 bytes (incl. caller-less $FD41/$F99A/$FA5B): reachability unresolved.
- L005 optional sub-structure: sound data, Pose_Table end, bank 4/5 graphics.
- Observed-code evidence string in annotate.py still cites analysis/scenarios.json generically; the merged
  set also includes r1-a1 coverage (exp1.py scenarios).
- Toolkit: no new toolkit issues found (analysis/toolkit-issues.md TK-001..TK-004).
- Servers stopped; scratch keeps only observed.json (pipeline input) and serve.stderr.
