# Round 1 disassembly handoff (pass-001)

Status: COMPLETE PASS (easy gains exhausted for this pass); ROM classification INCOMPLETE.

ROM classification: 98.60% (516946 / 524304 bytes classified; 7358 bytes unknown).

## Scope
Fresh workspace: inspect + baseline, gameplay-driven observed coverage, local static
recursive descent with MMC3 bank modelling, dispatch-table recovery, data classification
by structural/pattern evidence. Game: F-117A Stealth Fighter (MicroProse 1992), mapper 4.

## Checkpoint
- Name: pass-001; map maps/pass-001.json; source generated/pass-001;
  report analysis/pass-001-verification.json.
- Verification: ok=true, byte_identical=true (map sha256 fd7f3aa2...fdc4c).
- analysis/state.json saved (2395 regions); maps/current.json exported; map.validate ok.

## Counts
Code 43976 (Observed 17743 / Static 26233), Data 472970 (header 16, CHR 262144, PRG 210810), Unknown 7358.

| Bank | Code | Observed code | Data | Unknown |
| --- | --- | --- | --- | --- |
| PRG 0 | 0 | 0 | 8074 | 118 |
| PRG 1 | 7883 | 870 | 295 | 14 |
| PRG 2 | 152 | 0 | 7419 | 621 |
| PRG 3 | 7153 | 3910 | 1034 | 5 |
| PRG 4 | 0 | 0 | 7318 | 874 |
| PRG 5 | 4543 | 3112 | 3584 | 65 |
| PRG 6 | 0 | 0 | 8149 | 43 |
| PRG 7 | 4233 | 2803 | 3760 | 199 |
| PRG 8 | 0 | 0 | 8040 | 152 |
| PRG 9 | 5115 | 412 | 3073 | 4 |
| PRG 10 | 0 | 0 | 8055 | 137 |
| PRG 11 | 337 | 0 | 7831 | 24 |
| PRG 12 | 0 | 0 | 8155 | 37 |
| PRG 13 | 1260 | 0 | 6909 | 23 |
| PRG 14 | 0 | 0 | 7748 | 444 |
| PRG 15 | 0 | 0 | 7981 | 211 |
| PRG 16 | 0 | 0 | 7933 | 259 |
| PRG 17 | 0 | 0 | 8018 | 174 |
| PRG 18 | 0 | 0 | 8008 | 184 |
| PRG 19 | 0 | 0 | 7982 | 210 |
| PRG 20 | 0 | 0 | 8037 | 155 |
| PRG 21 | 0 | 0 | 7343 | 849 |
| PRG 22 | 0 | 0 | 7911 | 281 |
| PRG 23 | 0 | 0 | 7953 | 239 |
| PRG 24 | 0 | 0 | 7786 | 406 |
| PRG 25 | 0 | 0 | 7974 | 218 |
| PRG 26 | 0 | 0 | 7962 | 230 |
| PRG 27 | 0 | 0 | 7942 | 250 |
| PRG 28 | 0 | 0 | 7931 | 261 |
| PRG 29 | 0 | 0 | 7989 | 203 |
| PRG 30 | 6008 | 3590 | 2046 | 138 |
| PRG 31 | 7292 | 3046 | 570 | 330 |
| CHR 0-31 | 0 | 0 | 262144 | 0 |

## Key structure found
- Fixed banks: 30 at $C000, 31 at $E000 (PRG mode 0). Odd banks 1,3,5,7,9,(11,13) are code at $A000;
  even/high banks mostly data at $8000. Bank setters: $E2E6 (A -> $A000, R7), $E303 (A -> $8000, R6).
- NMI dispatch through JMP ($0043): SetNmiDispatch $E282 / $D15B (X=lo,Y=hi); NmiStateTable $E7BD.
- Labels placed: Reset, NmiHandler, IrqHandler, SetPrgBankA000, SetPrgBank8000, SetNmiDispatch,
  SetNmiDispatchDelayed, ReadJoypads ($DEF2), DispatchD089, NmiStateDispatch, 4 pointer tables, header, vectors.

## Scenarios exercised (analysis/scenarios.json; snapshots analysis/pass-001/snaps/)
Boot, MicroProse logo, hangar intro, title, options menu, theater world map, briefing,
runway takeoff, flight (guns, lock, INS map), dive/auto-landing and rearm.
Not reached: target kill, mission complete/debrief, other theaters (locked), ending.

## Leads
Consumed: none (fresh). Produced: L-001..L-010 (analysis/leads.json):
L-001 bank31 $FE02 code stream entry; L-002 fixed-bank residual stubs ($CExx/$CFxx, dead JMPs);
L-003 verify bank-2 code via observed [2,3] context; L-004 observe static banks 11/13 code;
L-005 RAM routine $078D ROM template; L-006 unknown pockets in data banks (data-read capture);
L-007 progression/theater RAM shortcut; L-008 range-filtered Read capture; L-009 table roles in
code banks 5/7/9; L-010 spot-check static code (inline-data-after-JSR risk).

## Unresolved questions
- Where is the ROM source of RAM code at $078D (may currently be inside generic data)?
- Are the 26 KiB of static-only code all genuine (JSR-return assumption, bank-2 pairing)?
- RAM contract for theater/mission selection to reach later content.

## Deferred work
Semantic roles for generic data (format/consumers), later-game coverage, residual 7358 bytes.

## Toolkit findings (analysis/toolkit-issues.md)
- TK-001 confirmed bug: NES emulator.input ignores documented button/pressed (needs buttons array).
- TK-002 confirmed bug: discover ignores documented `budget` (reads max_instructions).
- TK-003 missing feature: static discovery stops at every JSR on MMC3 (workaround: local traverser).
No blockers.

## Resume notes
Scripts: analysis/pass-001/ (daemon.py drives `run.py serve` over /tmp/romatlas-b8ac.sock;
build2.py -> plan.py -> apply.py rebuilds the region plan from observed-contexts.json).
Scratch dir: scratch/ (disposable).
