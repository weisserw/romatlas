# Round 2 redirect handoff (attempt r2-a1) - ONE READY LEAD (low priority)

- Input checkpoint: pass-003 (maps/pass-003.json == maps/current.json, map sha256 b9306eca...9731;
  262159/262160 classified, 1 unknown byte). Commentary gate complete (round2-commentary.md).
- Research only: analysis/state.json, maps/current.json, input/game.nes unchanged
  (analysis/redirect/r2-a1/protected.sha256 re-checked OK); toolkit untouched. Emulator ran on a
  scratch store copy (scratch/r2a1-store.json) via analysis/redirect/r2-a1/daemon.py (stopped).
- Attempt dir: analysis/redirect/r2-a1/ (rtspairs.py/.json, unknown-ledger.json, floor30_elevator.py,
  cov_e30_summary.json, shots/, snap_floor30.json, update_records.py, *.before.json).

## Exact unknown complement
| File | CPU / bank | Byte | Neighbours | Disposition |
|---|---|---|---|---|
| 0x1C7E0 (1 B) | $C7D0, fixed bank 7, prg_banks [-,-,14,15] | $60 | Code Observed rts $C7CF (RestoreScratch) / Code Observed $C7D1 (Far_UpdatePlayer) | L2-001: propose Code Static (unreachable rts); terminal unknown if rejected |

## Finding 1: $C7D0 (lead L2-001, ready, low priority)
Target claim: 0x1C7E0 length 1 = Code, Static, `rts` instruction with no known entry; reachability
not claimed. Prior barrier: round-2 disassembly rejected L1-003(f) because an unreferenced return
opcode alone lacks structure and no reference/fetch exists ("retry only with a reference or
fetch"). Changed inference (evidence-policy "newly combined independent constraints"; the
"reference or fetch" condition was a sufficiency judgement, not a falsifying test):
1. Bounds exact: the byte sits between two Observed code regions; nothing else is in question.
2. ROM-wide census of decoded Code `rts` followed by $60 (rtspairs.py -> rtspairs.json): 8 cases.
   6 are rts;rts where the 2nd rts is an independent one-instruction routine referenced only by
   jump-table words (bank 2 $AB08, $AD80, $AD9C; bank 3 $8F6B; fixed $ED4B, $ED88 = null
   handlers, all Code). 1 (0x13A06) is the first Y byte of a 4-byte OAM-record table with code
   readers. $C7D0 is the only case with neither a reference nor a consumer.
3. Data role excluded as far as static evidence reaches: no LE/BE word $C7D0 or $C7CF anywhere in
   PRG (sole D0 C7 hit 0x1F659 = `cpx #$10; bne` operands); no `lda/ldx/ldy #$C7` or `#$CF` in
   any Code (no constructed pointer or RTS-trick push into page $C7); the only abs-indexed reader
   based in $C600-$C7D0 is `lda SfxHoldTimes($C6FD),x` (36 entries; $C721-$C7CF is code, so no
   table can extend to $C7D0); the only observed access is the RTS dummy read of PC+1 at $C7CF.
4. Not fill/alignment: $C7D1 is odd, Far_* stubs are a 14-byte stride with no alignment, no fill
   run; pass-003 has no other <=4-byte non-code island between code regions in PRG.
5. Same-ROM precedent: 27 dead jmp slivers and rts $BC85 (unreachable transfers placed right after
   an unconditional transfer) were accepted as Code Static in pass-003.
Discriminating result for review: the census and exclusions are reproducible statically
(`python3 analysis/redirect/r2-a1/rtspairs.py`, ~1 s). Recipe: map.annotate 0x1C7E0 len 1 Code
Static conf ~0.6, CPU $C7D0, prg_banks [null,null,14,15]; checkpoint pass-004; verify
byte-identical; commentary swaps the "Unknown" note for an "unreachable rts" note. If rejected,
do NOT annotate as data; record the counter-argument and stop terminally incomplete at 1 byte.

### Compact rejection review (for the coordinator if L2-001 is rejected)
- Candidate claim: 0x1C7E0/1, fixed bank, Code Static unreachable rts (or else generic data).
- Decisive prior evidence: round2-disassembly.md lead table + leads.json L1-003 attempt 2: no
  reference of any kind; evidence-policy "unreferenced return opcode ... lacks sufficient structure
  on its own". What it rules out: a reachability claim and a code claim resting on decoding alone.
  It does not falsify a code role; no test contradicted it.
- Independent constraints considered together: items 1-5 above (bounds, census, data-role
  exclusion, no fill/alignment, sliver precedent).
- Strongest competing interpretation: a single stray non-instruction byte (deleted-data remnant or
  assembler-inserted byte) with value $60. Supported by no consumer, no pattern, no alignment.
- Outcome: a supported Code proposal (L2-001). If independent review judges these constraints
  insufficient, the remaining reason is specific: with a single byte there is no internal pattern
  that could support data, and no reference/fetch can exist for an orphan byte, so no further
  static or runtime test can discriminate; retain unknown (1 byte) and proceed to final editorial
  audit. Runtime negative result: floor-30 elevator run (7194 instruction starts) and all earlier
  scenarios never fetch $C7D0.

## Finding 2: floor 30 visited with gameplay (scenarios.json updated)
Elevator A stop contract from source (TransitionStateA, bank 6 $AE00): the elevator steps
LevelIndex in TransitionMode's direction and stops when TransitionMask bit (LevelIndex+1) is set.
Recipe: import analysis/redirect/r1-a1/snap_game0.json (floor 32); write $0788<-$04,
$0789<-$FF, $049A<-$02; idle ~600 frames. Result: 32 -> 31 -> 30, MainState 0, health 16, player
placed at the elevator, moved/fired, enemy engaged (shots/e30_*.png). Coverage 7194 ROM
instruction starts, 0 in Data/unknown, 1782 Static-code offsets observed (artificial state,
natural reachability not claimed). Reusable snapshot: analysis/redirect/r2-a1/snap_floor30.json.
All checklist milestones are now visited except the deferred unpatched full playthrough.

## Deferred avenues (reasons)
- L1-009 data-format refinement: every byte in those blocks is classified Data and round-2
  commentary documents formats via readers; splitting/labeling gives no classification/fidelity
  gain. Walkers (r1-a1 sndwalk/textwalk/levelblocks) remain for final editorial use.
- Unused routines (UnusedLevelCellPointer $EF32, SndNoiseSkipArgs, SndCmdSkip1): code role already
  accepted; exhaustive xref/push scans (r1-a1 xrefcheck, r2-a1 rtspairs) found no caller; original
  purpose cannot be recovered statically - semantic question only.
- Story-flag bits ($78-$7D, $0779): meanings beyond ending selection need natural story
  progression; artificial patches show effects but not intent; no classification impact.
- Unpatched full playthrough: not needed; every milestone visited by supported state patches.
- Toolkit: no new issues.

## Cycle recommendation
Another cycle is warranted only for L2-001 (1 byte, low priority): disassembly reviews it; if
accepted -> pass-004 at 100% then commentary note swap and final editorial audit. If rejected ->
terminal incomplete (1 byte) using the rejection review above; proceed to final editorial audit.
