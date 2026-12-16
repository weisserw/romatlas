# Investigation ledger

## Round 1 disassembly (checkpoint pass-001)

Reviewed: whole PRG via static descent + observed coverage; CHR/header/vectors structurally.

Findings
- Bank model: PRG mode 0 only (all $8000 selects are $86/$87 or CHR regs $80-$85); pairs switched
  by $C336/$C379/$E06B (retry loop on $06FC NMI collision). Fixed-bank routines that clobber the pair
  computed transitively (sa2.clobbers).
- Dispatch mechanisms: inline word tables after JSR $F73E (index $0300,x-1; 19 tables, unused slots
  point at $C000 which holds $FF fill); JMP ($0134) dispatch sites (15 examined, 10 tables accepted by adjacency rule:
  last word ends at lowest handler); task trampolines $CAC0/$CAC9/$CAD2/$CADB (title/main/round
  clear/death in bank 0 at $8000/$8030/$8182/$81B1).
- Code bytes doubling as data: bank10/11/8/9 "JSR $FDF3 / BPL +6" where the BPL bytes are also entry 0-1
  of an 8-byte table read by LDA $xxxx,Y (e.g. bank11 $A63B). Classified as code (observed) with the
  table remainder as data.
- Always-taken branch into data: bank2 $95EA BPL followed by word table at $95EC (static sweep rolled
  back; left as data/unknown, lead L-R1-005).
- Hidden round-select cheat (bank6 $8DD2, sequences at $8E2A) found statically and confirmed with
  natural input (see gameplay.md).

Attempted / outcomes
- RAM patches of candidate round variables ($47,$75,$7C,$7E,$84,$8B,$8E,$91,$152 and $05C4 at title
  or intro): rejected (no effect; $05C4 is overwritten by the title/round-select flow). Superseded by
  the natural cheat.
- Ending: player Y patch ($0374/$0375=1) rejected (no effect); register entry at $CAD2 from bank-0
  player update ($8482, task 0) worked (artificial) -> full ending + THE END.
- Game over: $05C1=0 then PC=$CADB at $8482 (artificial) -> GAME OVER and continue menu.
- ROM data-read streaming: abandoned (61 MB for 5 frames; TK-003).

Remaining unknowns: 62 ranges / 1652 bytes (analysis/round1-unknown-ranges.json), see L-R1-001.
Uncertainty: generic data regions with confidence 0.6-0.7 are heuristic (L-R1-008); Static code
regions are not execution-proven; 33 promoted routines have no known caller (L-R1-007).

## Round 2 disassembly (checkpoint pass-002)

Applied redirect r1-a proposals (L-RD1-001/002/003) after spot checks; 1651 B newly classified, 52 B code->data
corrected. Remaining unknown: bank2 $8E6E (1 B lone RTS; re-checked relative branches: none target it - the $8EC7
hit is the high byte of JMP $9049; kept unknown, L-R2-001 blocked pending new evidence).

Attempts / outcomes
- Boss B (L-RD1-004): column jump 118-126 spawns boss B (redirect's 110 was blocked) -> verified, traced (r2_bossB).
- Boss E: route found statically - round index 3 auto-scroll end (bank0 $95E3) -> EnterFadeToArea $8B98 -> state $20
  ($85CD) -> MapCol $1F0, JMP $8306 -> JSR $FE9D. Artificial $0300=$20/$0422=0 spawns boss E -> verified (r2_bossE).
  Natural walk dies near MapCol 64-76 (L-R2-002).
- Bosses A/F/G: column jumps and $78 guesses failed (L-R2-003, redirect: row/scroll contract).
- $38 bit0 cheat: RAM test inconclusive (L-R1-009 stays ready).
Uncertainty: Static code without callers (G3/G5, 286 B) is a structural claim; heuristic Data (L-R1-008) unchanged.

## Round 3 disassembly (checkpoint pass-003)

No classification change; remaining unknown is bank 2 $8E6E (1 B, physical 20094; L-R2-001, accepted residual, no fetch in new trace).
- L-RD2-001 (verified): 72 Static code regions (3562 B) promoted to Observed. Each region's start CPU view matches a recorded fetch.
  At least one instruction start per region was fetched only in artificial-state scenarios (r2a_*), and the evidence says so.
  50 partially fetched regions stay Static, unsplit: the unfetched starts are untaken paths inside one routine, not exact new
  boundaries. The list is in analysis/scratch/r3-promote-dry.txt.
- S25 round-3 clear (artificial): column jump past A to 228 alone pins the player at X=248. AtRightScreenEdge $9633 blocks
  while ProgressFlags $05CB==0. With $05CB=1 (boss A controller-end store) the player walks off, then RoundClearTask and the
  round 4 intro follow. Tag r3_round3clear: 2 more Static regions (bank2 phys 20293/22 B, bank0 phys 440/3 B) promoted
  (artificial). No Data/Unknown region was fetched.
- Open: natural round 3/4 progression by play (L-R2-002); 50 partial Static regions are structural claims only.

## Round 4 disassembly (checkpoint pass-004)

No classification change; remaining unknown is bank 2 $8E6E (1 B, physical 20094; L-R2-001, accepted residual; no new traces).
- L-RD3-001 (verified): 38 Static code regions (2325 B; banks 0,1,6,10,11,14,15) promoted to Observed from the r3a_* boss
  B/C/D kill and round 1/2 clear traces. Dry run reproduced r3-a/promote-dry.txt NEWFULL set exactly; ctx check passed for all.
  Fetches occurred only in artificial-state scenarios (S26-S28); natural reachability not established. Lists:
  analysis/round-4/promote-dry.txt, promote-apply.txt.
- Open: L-RD3-002 (commentary), L-R2-002 / L-C2-001 / L-R1-008 deferred (reachability/quality only, no byte dependency).

## Round 5 disassembly (checkpoint pass-005)

Independent review of L-RD4-001 (bank 2 $8E6E, physical 20094, 1 B, proposed Static Code). Decision: **REJECT**.
- Claim checked: Code (duplicate RTS) with exact bounds 20094 len 1, context [2,3,14,15]; reachability not claimed.
- Supporting constraints from r4-a: exact bounds between observed RTS (20093) and observed JMP target (20095); ROM
  fill is $FF; no 1-byte/uniform inter-routine island; 0 NOPs; RTS-RTS idiom elsewhere.
- Discriminating check (new, narrow; analysis/round-5/rtspair-branch.py/.out): the other four RTS-RTS pairs
  (bank1 $AAE9/$AAEA, bank7 $AFE3/$AFE4, bank15 $EC6B/$EC6C, $EC84/$EC85) each have a branch to the **second** RTS,
  so their duplicate return is a branch landing. Here the BNE at $8E5F (D0 0C) targets $8E6D, the **first** RTS,
  and no branch, word, immediate pair, computed vector or fetch reaches $8E6E (r2-a refscan, r4-a hiconst,
  observed/roots.json). The idiom therefore does not match and counts against, not for, the proposal.
- What the remaining constraints achieve: they exclude padding in this ROM's style and visible patch residue.
  They do not exclude an orphan/leftover non-code byte (one byte gives no pattern to test, and "no analogue"
  is not a counterexample). Nothing positively ties the byte to control flow. This is the case named at
  evidence-policy.md:77 (an unreferenced return opcode lacks sufficient structure on its own). Code versus data
  remains materially ambiguous, so the byte stays Unknown. Generic Data is also unsupported (no pattern, a single
  byte that decodes as an instruction).
- Result: no map change; pass-005 byte-identical to pass-004. Terminal residual: 1 B. Reopen only with a new evidence
  class (fetch at 20094, a real consumer/reference, or positive control-flow structure).


## Round 6 — user-authorized manual fallback for the residual byte (2026-11-30)

- The user explicitly authorized a batch-only exception for at most 10 residual unclassified bytes. Verified complement
  before editing: exactly 1 byte, physical offset 20094 (PRG bank 2, CPU $8E6E).
- That byte is now a 1-byte region of kind **Data, provenance Manual** (region 1709, no label), described as generic data
  of unknown meaning. This is a user-directed fallback, **not** an observed or statically proven data role. The
  evidential conclusion above is unchanged: code versus data at $8E6E remains materially ambiguous, and the round-5
  rejection of L-RD4-001 stands. No new research was performed; no ROM bytes were modified.
- Reopen conditions for an evidence-backed classification are unchanged (observed fetch at 20094, a real consumer or
  reference, or positive control-flow structure).
- Final split: 262160/262160 bytes in the map; 262159 evidence-backed; 1 byte Manual fallback.
