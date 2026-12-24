# Round 1 redirect handoff

**Status:** finished. **Input:** `maps/pass-003.json` with the round 1 commentary. ROM, map, `analysis/state.json` and `commentary/` were not changed.
**Classification:** 100.00%, 0 unknown bytes, before and after. No proposal changes a byte between code and data.
**Attempt directory:** `analysis/redirect/r1a/`.

## Outcome
- **No code/data decision failed.** Two borders between Data regions are not exact: 30:$DFD5 (RD-004) and the start of the leftovers in banks 5 and 8 (RD-005).
- CM-001, CM-002 and CM-003 are confirmed. CM-003 had a wrong file offset; the lead is corrected and a third case (18:$AA8C) added.
- The defeat sequences of all six open bosses now complete, by real hits.
- With controller input only: Gamm's opening stage played to its exit; the last Easy boss (stage $1A, reached by password 40N6) beaten in both forms, after which the Easy ending ran by itself. Both recordings were replayed from their start snapshot without the search (at the end of `natural.py` and `natural_boss.py`); `r1a/replay.py` does this on its own.

## Proposals (exact text in `analysis/leads.json`)
| ID | Range | Changes | Basis |
|---|---|---|---|
| CM-001 | 24:$9A19, 53 bytes | label, evidence | observed, controller input only |
| CM-002 | 20:$8509 and $85B9 | two labels, evidence | code; reach measured in the emulator (artificial state) |
| CM-003 | 23:$AE7D, 23:$AED4, 18:$AA8C | evidence | code |
| RD-001 | 28:$9822, 12 bytes | label, evidence; commentary name | code |
| RD-002 | 28:$984B, 5 bytes | label, evidence, confidence | code |
| RD-003 | 30:$DFDA, 38 bytes | evidence; commentary operands | code |
| RD-004 | 30:$DE24, 438 bytes | **merges two Data regions** | bytes identical |
| RD-005 | banks 5, 8, 10-15 leftovers | evidence; optional Data/Data border | statistics and table use |
| RD-006 | `EX_DUEL_SCENE` | comment | code, all stores checked |
| RD-007 | object $35, 24:$814C | comment; symbol rule | observed (artificial entry) |
| RD-008 | objects $38, $06, $74 | comment | code, all create calls and lists checked |
| RD-009 | 30:$D155 and MapNode $11 | comments | observed (artificial entry) and code |
| RD-010 | $AED2/$AFA2, 25:$B503, 22:$BAEA | commentary symbols | observed bank context, code |
| RD-011 | 24:$8373 | comment ("last stage" is stage $14) | code |
| RD-012 | two boss descriptions | comments | observed |

CM-001 to CM-003 and RD-001 to RD-005 touch the map (evidence, labels, one merge). RD-001, RD-003 and RD-006 to RD-012 touch commentary.

## Gameplay
Recipes: `analysis/scenarios.json`. Boss rooms and stage $15 were entered artificially; `natural-*` entries used the controller only. The runs add 244 observed opcode starts (13,005 in total, `r1a/observed.json`), none in conflict with the static trace.

## Rejection review
| Claim | Decisive evidence | What it rules out | Strongest rival reading | Conclusion |
|---|---|---|---|---|
| Leftovers in banks 5, 8, 10-15 are data | Same noise fills the unused ends of proven tables, starting right after the last used record; statistics equal random bits | Code, a parsed format, plain fill | Compressed or encrypted data | Such data would not have 17-25% or 70% set bits, nor continue inside other tables. Data stands. Origin cannot be recovered from the ROM |
| Bank 16 and 25 copies are code | Byte-identical to live code; $B503 is an instruction start and the end marker of bank 25's object pointers | Chance match, a start inside an instruction | "Data, because never run" | Execution is not needed for the role. No traced bank write maps them for execution |
| Bank 28 and 30 leftovers are code | Rebuilt loop head hits the branch target; six addresses share one offset ($1E0E) | Data that happens to decode | None left with support | Stands |
| Jump-table ends | 1,132 entries are all instruction starts; code follows each table at once | A longer table, a gap | A table whose last entries are never selected | That affects use, not code/data or borders |
| Routines without a caller | No reference at any alignment, no pushed address, no fall-through | A missed ordinary caller | Data | Complete routines between classified neighbours. Reachability stays open, the role does not |
| Object $38 is never created | All lists and create calls resolved; raw byte search | A missed placement or constant | A number computed at run time | Every computed number has a known range without $38 |

## Still open
- Origin of the noise blocks and purpose of routines without a caller: the ROM holds no further evidence.
- 32 CHR pages not seen fetched; no effect on their classification.
- Not played by controller: the other stages and bosses, the duel, the Normal ending. The search method works, but one boss took about 1.5 hours.

## Recommendation
One short disassembly pass for the label, evidence and merge proposals, then a commentary pass for the text changes, then **final acceptance**. No further search round: no remaining question has a promising method.

## Toolkit
No new issue.
