# Round 1 redirect handoff (attempt r1-a)

Status: COMPLETE (redirect pass). Recommendation: **another disassembly round with ready leads L-011, L-012, L-014..L-020**
(plus Observed-provenance upgrades from L-004/L-010 evidence). No map, source, ROM or toolkit change was made.

## Scope / inputs
- Checkpoint: maps/pass-001.json (sha fd7f3aa2...fdc4c) = maps/current.json; 7,358 unknown bytes in 660 ranges.
- Inputs: round-1 disassembly and commentary handoffs, analysis/leads.json L-001..L-013, commentary/source/game.asm,
  commentary/uncertainties.md, pass-001 observed contexts and snapshots.
- Evidence directory: analysis/redirect/r1-a/ (static-findings.json, unknown-ledger.json, consumers.txt, dupscan.*,
  pockets.json, observed-r1a.json, frames/, snaps/, inputs.log, scripts util.py/xref.py/dupscan.py/consumers.py/
  pockets.py/ledger.py/covan.py/g.py/step.py/ending2.py/theatre.py, own daemon on /tmp/romatlas-b8ac-r1a.sock).

## Avenues investigated
1. **L-001 bank 31 $FE02 "code stream"** -> resolved. $FE00-$FE8F is a stale copy of $FD70-$FDFF; the 7 differing
   bytes are all operands shifted +4 (JSR $EC23->$EC27, $EC2D->$EC31, NMI job $E803->$E807, ZP $0A/$0B->$0E/$0F).
   $EC27 and $E807 are mid-instruction in this build, the copy starts mid-instruction, no references -> leftover
   image, data. $FE90-$FEEF = noisy F0/BE fill. Same pattern found in bank 7 $BD84-$BDE3 (copy of $BD24-$BD83,
   ZP +4, self-relative JMP +$60). -> **L-014** (336 bytes).
2. **L-002 fixed-bank residuals** -> split. JumpTableD089 is complete (PlaySound rejects Y>=$79 -> 61 entries);
   $CE41/$CE48/$CE4F/$CEE9 and $CFA5-$CFBA are unreferenced stubs with the exact handler shape -> **L-015** (code, 56).
   $EBE3/$EC04 nametable-fill / attribute-upload siblings of UploadNametablePage, divide-by-10 at $D9CD, dead
   quadrant case bank 5 $A942, dead JMPs $E131/$E206/$E24B -> **L-016** (code 118 + 1 data byte).
   $DF83/$DFBD noisy fill -> **L-017** (36).
3. **Consumer-indexed tables** (L-011, L-012 re-checked; new consumers.txt cross-reference) -> L-012 whole
   17 bytes end at observed code $F0F4 (the "$F0F4-$F103" remainder was a CPU/physical mix-up). New tails ->
   **L-018** (rank thresholds bank1 $BF86-$BF93, bank-5 pointer tables $B014/$B01C, $A8A0,X, B07_MissileLoadout
   = 9 stages x 2, bank-7 $B8E7/$B8EF, bank-13 $B5A0/$B5C1).
4. **Data-bank pockets (L-006)** -> bank-level control contract (static-findings F11): no code in banks
   0,4,6,8,10,12,14-29; JSR/JMP into $8000-$9FFF only from banks 2/3; indirect vectors loaded with fixed/code-bank
   immediates; $A000 immediates are odd code banks (even/high banks only via MapSoundBanks for reads); 18,890 r1-a
   and 13,059 pass-001 observed instruction contexts never fetch there. -> **L-019** (~6.5 KiB incl. bank-2 data
   area, 41 noisy-fill pockets = 812 bytes). Code-bank pockets inside data areas -> **L-020** (175 bytes).
5. **L-005 RAM routine $078D** -> rejected: no RAM-target JSR/JMP in classified code, no non-ROM instruction fetch
   in any r1-a run, $0780/$07A0 are TargetRecord/SoundChannels; the cited $E513 is a PPU write sequence.
6. **Gameplay (L-007)** -> RAM contracts found in source and used (scenarios.json, gameplay.md):
   BriefingTargets $04A2-$04A9 = 0 + landing => FlightResult $80; ActivePilot+10/+11/+12 ($0170-$0172) stage /
   progress / theatre; ending needs stage 8 and SortieScore >= $0145.
7. **Static-code verification (L-004/L-010)**: the new runs fetched 3,800+ previously static-only instruction
   starts (bank 9: 1372, 31: 793, 30: 595, 1: 358, 7: 303, 13: 259, 11: 133, 3: 30), all inside Code regions; no
   execution outside Code. Keys (offset|cpu|context) in observed-r1a.json (artificial-state scenarios).

## Gameplay milestones newly reached (artificial RAM patches; observed execution, not natural reachability)
Mission complete -> bank-13 film screen -> debriefing map/score -> promotion -> save-code screen -> menu;
campaign ending (bank 11 parade, "MAJ. BILL") and Medal of Honor screen; second theatre (stage 3, theatre 12)
briefing and flight; fuel exhaustion (attempted). Snapshots: analysis/redirect/r1-a/snaps/*.snap.

## Ready leads (analysis/leads.json; exact ranges per lead; per-range dispositions in unknown-ledger.json)
| Lead | Role | Bytes |
| --- | --- | --- |
| L-014 | stale build remnants + fill (bank 31 $FE00-$FEEF, bank 7 $BD84-$BDE3) | 336 |
| L-015 | unreferenced sound stubs, bank 30 (code) | 56 |
| L-016 | unreferenced routines / dead blocks (code) + $D9CC data | 119 |
| L-017 | bank-30 noisy fill | 36 |
| L-011 / L-012 / L-018 | consumer-indexed table bytes | 55 / 17 / 22 |
| L-019 | data-bank and bank-2 data-area pockets (control contract) | 6,542 |
| L-020 | code-bank pockets inside data areas | 175 |
All 7,358 unknown bytes have a ledger disposition. If all are accepted, classification reaches 100%; L-019 needs
per-pocket boundary review (neighbours Data, no targets), not new experiments.

## Rejected / superseded
L-005 rejected (above). L-001, L-002, L-006 superseded by L-014..L-020. L-007 verified. L-004/L-010 partially
verified (Observed upgrade possible). L-013 (CPU views for data labels / TK-004) unchanged, ready.

## Deferred
- L-003 bank-2 $967F (B02_RaiseAlert) execution: no alert was raised in r1-a runs; recipe: in flight set
  AlertLevel $26 near threshold $27, or approach SAM sites. Low value (code already classified).
- Shot-down / crash / captured outcomes (FlightResult 1/2/>2): recipe in scenarios.json; deferred because the
  bank-13 code is already classified and partly observed; useful only for commentary meanings.
- Special password strings at $9AFB/$9B03: bank not determined (bank 4 candidate); not needed (RAM patch used).

## Toolkit
New TK-005 (run_until throughput ~14k ops/s, impractical for watchpoints) in analysis/toolkit-issues.md.
TK-001..TK-004 still apply (inputs use the `buttons` array; frame stepping limited to ~20 frames per call by the
1M-operation cap).
