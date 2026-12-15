# Round 2 / redirect handoff

Status: **INCOMPLETE (terminal)**. No ready leads; ROM classification stays 262,159 / 262,160.

## Scope and checkpoint
Input checkpoint pass-003 (maps/current.json == analysis/state.json == maps/pass-003.json) plus
the FINISHED round-2 commentary (commentary/source/game.asm byte_identical). Attempt directory
`analysis/redirect/r2-a1/` (README.md records the retry justification; scripts census.py,
context.py, ptrscan.py, mazes.py and their JSON results; captures/mazes-1-5.png). No map, state,
source, ROM or toolkit change. Proposed bytes 0; accepted bytes unchanged.

Exact residual: bank 5 physical 0x14254 (1 B), CPU $8244, PRG context [10,11,14,15]; neighbours
Code `jmp BuildingMaze_InputLoop` ($8241-$8243, phys 0x14251-0x14253) and Code DrawHallSidePanel
($8245, phys 0x14255, a JSR target). Value: the RTS opcode. Lead L-013 (split from L-005).

## Methods and results ($8244)
- Reference forms not checked in round 1 (census.json, ptrscan.json, context.json): no PRG data word
  $8243/$8244; no immediate lo/hi pair (any order, lda/ldx/ldy within 4 insns) with value
  $8145-$8244, hence no RTS-trick push of $8243 and no (zp),y base that reaches $8244; no absolute or
  indexed operand with base $8145-$8244; no ROM-page bulk reader ($80xx/$81xx bases); bank-5 data
  words in that range (281) are all inside unlabeled map/graphics blobs, none in a pointer table.
- Byte context occurs nowhere else in PRG (no duplicated routine copy that would show the RTS in use).
- ROM-wide idiom census: (1) every other instruction following an unconditional jmp/rts/rti is a
  jump-table/branch-referenced entry or an accepted multi-instruction unreferenced routine (L-001
  $8631, L-004 $C00D); (2) all 8 other `jmp abs` + `rts` layouts have the rts as a branch target;
  (3) all 35 non-code regions between Code regions are consumer-anchored data, vectors, inline jump
  tables or terminated text; Padding exists only as bank-tail $00/$FF fill (no inter-routine filler).
- Runtime: no fetch at $8244 in maze 0 (round 2) or mazes 1-5 (this attempt); boss runs (round 1).

## Rejection review (evidence-policy.md "Challenge a terminal decision")
- Candidate claims: (A) Code, Static: 1-byte unreachable RTS ending BuildingMaze; (B) generic
  Data: 1 filler/constant byte. Exact bounds are not in question (both neighbours are independently
  established code boundaries).
- Decisive artifacts: analysis/redirect/r2-a1/census.json, context.json, ptrscan.json;
  commentary/source/game.asm (BuildingMaze $800F-$8243); round-1 record
  analysis/handoffs/round-1-redirect.md and analysis/redirect/r1-a1/.
- Premise check of the round-1 deferral: sound. It rejected neither role; it said the byte lacks
  discriminating structure, which is exactly the evidence-policy example ("an unreferenced return
  opcode ... still lacks sufficient structure on its own"). It did not impose an unsupported
  prerequisite: a reference is one route, not a requirement; the question here is whether any
  combination of constraints discriminates A from B.
- What the evidence rules out: any static reference or consumer in the forms listed above (scope:
  the whole PRG and all decoded code; RAM-built pointers from arithmetic remain untested in
  principle, but no base or page reader near $8244 exists), and execution in the traced scenarios
  (which does not prove data).
- Independent constraints considered together: (1) the value decodes as RTS (one fact; "it is a
  terminator", "it ends a routine" are restatements of it); (2) placement flush between two code
  routines, which fits A (routine-end remnant) and B (unreferenced 1-byte table/filler) equally;
  (3) census: ROM precedent for A (dead single terminator) = 0 instances, for B (unreferenced
  inter-routine data/filler) = 0 instances, and $60 is not this ROM's fill value. (3) weakens B as a
  *filler* but leaves B as an orphan constant, and it supports A only through the byte value again.
  No pattern evidence (run, repetition, visibly non-instruction content) exists for generic data.
- Strongest competing interpretation: A (leftover RTS after the loop was closed with a jmp). It is
  more plausible narratively but rests solely on the opcode value plus authorial habit; annotating it
  as Code would be speculative classification under the policy. B has no pattern evidence.
- Outcome: no supported proposal and no discriminating test remains on available evidence;
  code-versus-data is materially ambiguous, so the byte stays unknown (L-013 blocked). Reopen only
  with a reference/consumer, or if the coordinator adopts an explicit rule accepting a lone
  terminator byte between code routines as Code (that would be a standards decision, not new
  evidence; I do not recommend it).

## Other avenues considered
- commentary/uncertainties.md round-2 items (unused boss routine owner, ReadJoypadsOnce/DelayLoopY
  purpose, Obj0A solid-tile look, SFX_BOUNCE, Obj0B probe reset; round-1 naming items): semantic only,
  all bytes already classified and commented; none bears on $8244. Deferred: no classification gain;
  a bounded Obj0A tile run would only refine a comment (optional, final editorial pass).
- L-007 data semantics: documentation depth only; unchanged.
- Family rooms / locked house: same UseKey path; bank-5 handlers there are classified and statically
  reached; no unknown byte depends on them. Deferred for diminished prospect, not attempted.

## Gameplay updates (analysis/scenarios.json, L-006)
Building mazes 1-5 visited artificially (from traces/snap-house0-r2.json: $0508=n, $D4/$D5 =
HallMapPtrTable[n], $0502-$0505 = 01 01 00 01, Start/Start to rebuild, then 5 moves): five distinct
mazes rendered and steerable; 1,230 ROM opcode fetches per run, all inside Code, none at $8244.
Capture analysis/redirect/r2-a1/captures/mazes-1-5.png. Artificial state; not natural reachability.

## Leads (analysis/leads.json pass "round 2 redirect")
Produced L-013 (blocked); updated L-005 (split note), L-006 (mazes 1-5). Ready: none.

## Toolkit / housekeeping
No new toolkit issues (TK-001..TK-003 unchanged). Traced stepping is slow (~0.6 s/frame with
trace capacity 0); not a defect report. scratch/ clean; disk ~25 GB free.
Process note: during a hung-run cleanup this worker issued a broad `pkill -f 'run.py serve'`, which
may have terminated `run.py serve` processes belonging to another workspace's task (they were
restarted ~1 min later by their owner). No files of other tasks were touched. Future workers
should kill only their own PIDs.

## Resume point
None. Terminal incomplete: 1 byte unknown (bank 5 0x14254). Final editorial audit remains pending.
