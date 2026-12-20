# Round 1 redirect handoff (attempt r001-a)

- Input: checkpoint pass-001 (262154/262160 classified; 6 unknown bytes), commentary round 1 (accepted).
  Map, ROM, source and binary unchanged; research only. Records: analysis/redirect/r001-a/
  (findings.txt, modewrites.py/.txt, tabletail.py/.txt, play4.py/.json/.log, play5.py/.json/.log).
- Scope: the 6 unknown bytes (L-002), orphan routines (L-001), main modes 4/6-12 and the ending trigger
  (L-005/L-009), level-select code (L-006), DebugFlags (L-008), gameplay milestones (death, game over, modes
  6/8, boss fight, island clear to ending).

## Findings
- L-002 (ready, split a-d). The $60 bytes are not padding (ROM padding is $FF):
  - a) 12:$A016, 14:$C08A, 15:$FFDB: each code bank's export jmp block ends with one RTS. In banks 10/11/13
    unused export slots jump to that RTS (already Code). Banks 12/14/15 use all slots, so the stub is
    unreferenced. Data banks 6-8 follow the same template with a $00 null record. Proposal: Code (RTS), Static.
  - b) 15:$FFDC: a second RTS after the bank-15 stub. Proposed Code with lower confidence.
  - c) 14:$CBCE: 18 of 19 handler tables are followed directly by code that the table references,
    three of them by a lone-RTS no-op handler. AreaScrollHandlers is the only exception: an
    unreferenced RTS follows it. Proposed Code (orphaned no-op handler).
  - d) 15:$F65E: the only runtime read is the RTS dummy read of PC+1. The instruction at $F65D is
    fetched at cycle N and $F65E is read at N+1. The evidence is weak, so the reviewer may keep it unknown.
- L-009 verified: bank-10 mode handlers use `jmp $A006+3*mode`. Mode 12 → $A02A is slot 12, past the
  table's 10 slots, and lands in TitleHandlers data. Nothing stores 11 or 12 to MainMode. All 102 producing sites store
  immediates 0..10, and AdvanceMainMode has no caller. Current Code/Data classifications are correct.
- L-005 verified: natural ending trigger is 15:$F6F8 GameplayIslandClear (IslandIndex 8 → mode 3). Observed via
  artificial preconditions (S12). Modes 6/7/8 visited (S7-S10). Mode 6 is a boss-skip offer room.
- L-006 verified: Down,Up,Left,Right,B,A,B,A on the title menu opens STAGE SELECT using controller input only (S5).
- L-008 verified (semantic): the only $07DA store writes 0; nothing writes $A001.
- L-001 deferred: no references of any form, and the routines were not fetched in 5 new scenarios. The
  Code classification stands on the routines' contracts; reachability is unknown.
- Gameplay checklist (analysis/scenarios.json): S5, S6, S7-S10 and S12 visited; S11 boss fight attempted. The
  boss was not defeated by play: held B for 900 frames only drained energy.

## Ready leads for the next disassembly pass
- L-002 (a-d; 4-6 bytes; ROM classification reaches 100% if all are accepted).
- L-010 (commentary only: mode 6 and mode 8 identities).

## Deferred / rejected avenues
- L-003/L-004/L-007: banks 0-9 are already classified Data, so these are semantic sub-labels only with no
  code-vs-data question. Deferred to later refinement.
- L-001 callers: no reference or RAM vector producer exists. The next method would be exhaustive play,
  which is not justified.
- Natural boss defeat: needs boss HP/weapon contracts. Skipped because the post-boss path (S12) already
  covers the transition.

## Recommendation
Another disassembly cycle to review and apply L-002, then commentary with L-010, then redirect. Not terminal.
