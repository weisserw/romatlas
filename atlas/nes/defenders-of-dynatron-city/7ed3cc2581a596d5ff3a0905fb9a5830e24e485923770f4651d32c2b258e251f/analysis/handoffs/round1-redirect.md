# Round 1 redirect handoff (attempt analysis/redirect/r1-redirect-a)

## Scope
Input checkpoint pass-001 (94.91%, 13354 unknown; map unchanged by this phase). Started from the
commentary handoff questions 1-9 and leads L-001..L-007. Two connected avenues: (A) progression RAM
contract (L-005) used to reach unvisited modes under traced artificial states; (B) static review of
commentary questions and cross-bank call targets. No map/source/ROM/toolkit changes.

## Progression RAM contract (found in source, confirmed at runtime)
- CurrentLevel $80 indexes 70 levels; LevelInfoTable bank14 $D609 (hi nibble LevelMode, lo = screens).
  Modes: 0 interiors ($840B), 1 sewer/factory platform levels ($9A88), 2 streets ($8C77), 3 title ($A4FF),
  4 story/newspaper ($B31E), 5 roster ($A913), 6 city map ($A09F, level 8), 7 hero select ($A6CA, level $44).
- Story page Var7F6 $07F6: bit7 + index into $B40E next-level table (03,10,90,28,00,00,1E,02,38,1E) and
  position tables $B418-$B478; $85 = ShowEnding. Recipe: from snap-ch1-start write $80:=1, $07F6:=page,
  press [a] on the page.
- Streets: LevelSection $C0; StageValueA $F4 bit per section 0-7 ($C430 masks), StageValueB $F5 bits 6-7 for
  sections 8-9 and low nibble = enemy quota. Quota 0 + no enemies -> message $0A, level 8 (map), section bit
  set. $F4=$FF & $F5&$C0=$C0 -> CheckStageClear -> level 0 "URGENT MESSAGE ... BLIMP" page -> back on $1E;
  at camera 0 UpdateSplitScroll starts the blimp split-screen scene.
- Doors: exit lists via $D64F/$D695 (4-byte records start col, end col, target|flags, X/8); building entry
  needs the current section cleared, player depth <=1 and [up] (PlayerStreetMove -> CheckLevelExit).

## Gameplay milestones (analysis/scenarios.json S9-S17)
Visited (artificial patches): section clear + city map, building interior $21 (natural door after
patching $F4), interiors $0F/$22 (direct patch; screen black/garbled), sewer level 3 and Proto Cola
factory $10, urgent blimp message, blimp split scene start, ending credits ($85) and post-ending restart,
hero select mode 7, later-chapter streets $28 and $38 (untraced). Not reached: bosses, blimp destruction,
natural chapter completion. Next cheap step if wanted: other pages ($82,$86,$87) and fighting the blimp
from the saved blimp state.

## Findings / ready leads (analysis/leads.json)
- L-008 (high): 2457 unknown bytes executed in 11 traced scenarios (mode 0/1/6/7 handlers, ending,
  stage-clear page, $FA34). Evidence analysis/redirect/r1-redirect-a/evidence/cov-*.json (instruction
  starts with cpu context), union-summary.txt. Recipe: add observed starts, extend with walk2.py.
- L-009 (high): counterexample to phase-1 non-code test - Data region 73724..73743 (bank 8 $9FEC-$9FFF)
  executed; routine $9FAF..$A029 crosses the bank 8/9 boundary (LDA $0123 at $9FFF). ~121 B. Check the
  generator handles an instruction split across physical banks (same at bank 12/13 $9FFE->$A000).
- L-010 (high): $C026-$C06D unrolled VRAM copy, 72 B, observed.
- L-011 (high): bank 13 $A000-$A014 (tail of ScriptTintAndMove), ScriptCmd[87] $A046, ObjDispatch[11] $A5CF
  and following ~207 B; both earlier "rejected" targets now executed. ScriptCmd 98-entry extent proven:
  lo at operand $E809, hi at operand $E86B (= lo+98), $E8CD (= hi+98) is a separately consumed table.
- L-012 (high): IRQ $FE9C + $FF8A-$FF9D, 23 B, observed in blimp scene.
- L-013 (medium): static $BF50-$BF93, $C491-$C4B7 code, $C48B-$C490 data (per-hero max health, indexed by
  hero id $E7), $E9DB-$E9DC CLC/RTS (AnimEndVector modes 3-7; never executed), $E9D8-$E9DA data; plus
  bank 12 JSR-return continuations after JSR $BF50 ($9460-$9573, $958B-$95E7, $998B-$99B8).
- L-014 (medium): bank 5 per-level table interiors, 187 B data; extent from the 70-entry LevelInfoTable
  family (bank 14 $D609/$D64F/$D695/$D6DB, stride 70) and CHR records $BF1E-$BF6E (27 x 3).
- L-015 (medium): bank 1 $BE10-$BFFE code (entries $BE10/$BEC8 after MapPrgBankPair X=0); Data region at
  16304 wrongly includes CLC/RTS branch target $BFA0-$BFA1. ~465 B, static only.
- L-016 (medium): bank 11 $AE5B-$AED9 and $BA8A-$BAED code with explicit bank contracts; table $BAEE len $A8.
Ready-lead ranges contain 5542 of the 13354 unknown bytes (not all will classify; unobserved tails remain
for walker review). Old leads: L-001 superseded, L-002/L-003 partly answered, L-005 verified-partial.

## Rejected / deferred avenues
- L-006 RAM vectors: DeferredJob writers use immediates already in classified code; no new targets - low value.
- L-007 walker stops: addressed only for JSR $BF50 (L-013); a general review needs walker changes by
  disassembly, not new evidence.
- Data banks 0/2/4/6/7 residue (~2.6 KB of 8-60 B islands): no consumer or caller found; needs a revised
  island test in disassembly, not more runtime work.
- Bank 14 $C4E3-$C5BF, $C393-$C3DC, $C86F-$C8BF, bank 15 $E168-$E1A7, bank 5 $BFCA-$BFFF: not examined /
  no reference found this pass; next redirect after L-013 lands.
- Commentary Q9 (RAM overlap $0550/$0461): not structural; no ROM bytes depend on it.
- Untraced later streets: street code mostly classified; tracing them is low yield.

## Unknown complement
analysis/redirect/r1-redirect-a/ledger-unknown-runs.txt (495 runs) and unknown-dispositions.json.

## Redirect status
Not exhausted: productive avenues remain (blimp fight/boss scenes, pages $82/$86/$87, type-12 object for
bank 1, SplitMode non-$A0 for bank 11 $AE5B), but the ready batch should go to disassembly first. No
terminal rejection review needed (non-terminal handoff).

## Tools
analysis/redirect/r1-redirect-a/: x.py (helpers), batch1.py/batch2.py (scenarios), cov.py, union.py,
d65.py (bank-aware decoder), unk.py. Daemon analysis/tools/daemon.py; traced play runs ~1-3 fps.
