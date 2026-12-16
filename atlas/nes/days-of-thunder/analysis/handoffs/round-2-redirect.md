# Round 2 — redirect handoff (attempt r2-a1)

- Scope: the last unknown byte (L-009, 7:$B912), plus gameplay-breadth review (time trial L-007/S-011,
  natural finish, ending) and the open commentary items.
- Input checkpoint: **pass-002** (verified; map/source/state unchanged by this phase).
- ROM classification: 100.00% rounded (393231 / 393232; 1 unknown byte: physical 63778, bank 7 CPU $B912).
- Proposed: 1 B Code (Static, conf 0.6). Accepted: none yet (disassembly must review).
- Research dir: analysis/redirect/r2-a1/ (tools/, proposal.json, watch_b912.json, timetrial*.json,
  tt_finish.json, frames/, timetrial_start.json snapshot).

## Unknown complement ledger
| Physical | Bank/CPU | Neighbours | Disposition |
|---|---|---|---|
| 63778 (1 B, $60) | 7 / $B912, prg_banks [14,7,-,15] | Code $B8C6-$B911 (PitStateCrewWalk selected arm, ends RTS) / Code $B913 (PitStateCrewWalk_auto_walk) | **ready proposal L-009** (Code, Static 0.6, reachability none known) |

## Findings — L-009 ($B912), reopened
Pre-retry record: prior claim "code vs data undecidable, no reference"; prior method exact-target
reference search (r1-a1 refs.py, round-2 decode). Changed facts:
1. **Corrected premise.** Commentary/handoffs said "next routine starts at $B913". It does not: the
   handler's first instruction, BEQ at $B8CA, targets $B913, so $B913 is the auto-walk arm of the same
   routine PitStateCrewWalk. $B912 lies inside one routine's span, between the selected arm's terminal
   RTS ($B911, also the BEQ join target) and that routine's own branch target.
2. **No consumer, by a wider scan.** tools/idxscan.py decodes all 13,924 mapped Code instructions and
   checks abs/ind exact plus abs,X/abs,Y bases within 255 below $B912/$B911 (and $9912 alias): no
   hit in a bank-7 context (hits are only same-bank tables in banks 2/10/13/14, already classified).
   tools/immscan.py: no pointer word $B911/$B912 except the known in-code false hit; no #$B9 pointer
   build in bank-7 code; the nearby pointer consumer (PlayDmcSample, $B809 descriptor) reads 5 bytes.
3. **Runtime watch** (artificial pit S-008 crew window, Fetch+Read filter on 63770..63790;
   watch_b912.json): all 1055 reads of $B912 occur exactly 1 cycle after the RTS opcode read at
   $B911, which is the 6502 RTS dummy read of PC+1. No other read and no opcode fetch.
4. Not alignment fill ($B913 is odd); not a uniform run or bank tail.
Proposal: Code, Static, conf 0.6, optional label PitStateCrewWalk_dead_rts; comment "redundant RTS,
unreferenced; statically unreachable; not observed executed". Do not mark it Observed or claim natural use.
Recipe: analysis/redirect/r2-a1/proposal.json (verification steps in leads.json L-009). If the reviewer
rejects it, keep it Unknown, because a data claim is weaker than the code claim.

### Rejection review (in case disassembly rejects, and for coordinator inspection)
- Candidate claim: 1-byte Code (RTS) at physical 63778, bank 7 at $A000.
- Decisive prior evidence: absence of exact-target references (r1-a1 refs.py; round-2 decode).
  That rules out a *reachable* entry. It does not rule out structural code, because policy separates
  structure from reachability.
- Constraints considered together: enclosed in a routine span (BEQ $B913 at $B8CA); no data consumer
  (static scan + runtime watch); complete official 1-byte terminator ending at the next code;
  alignment excluded; the value matches the duplicated-return idiom.
- Strongest competing interpretation: one unconsumed data/pad byte. No consumer, alignment or
  table structure supports it.
- Remaining weakness: an unreferenced RTS is weak evidence by itself (evidence-policy). The proposal
  rests on the combination above. If that combination is judged insufficient, the byte stays Unknown
  and the review is terminal for it. No further runtime test can tell dead code from dead data.

## Gameplay breadth
- **S-011 time trial: visited (artificial).** The trigger was read from source (CheckPoorPerformance:
  PoorPerformanceLimits[RaceNumber] < PerformanceA and < PerformanceB). Recipe: race_over.json;
  $02B0=$0F, $02B5=$10, laps $12; press A every 200 frames. This produced the sponsor telegram, then the TIME TRIAL preview, then a
  solo run (RaceNumber 9, prg_banks (14,9|8,12,15)). Patching $0463=4/$058F=$54 led to the PASSED telegram,
  after which the series continued to race 1. L-007 is now verified. Snapshot: r2-a1/timetrial_start.json.
- Deferred: S-013 time-trial failure branch (documented statically; optional), S-012 natural
  unpatched race finish (long manual drive; same race-over path already covered). The ending (S-009)
  was already visited.
- Bank 6 is still never sampled mapped, including during the time trial. It is fully classified
  statically, so this is a gameplay-only question.

## Deferred (with reasons)
- Uncalled helpers 7:$BFB8, 10:$B81E and others (round-2 list): reachability-only. They are
  already classified and no unknown bytes depend on them. No caller exists in decoded code; the
  only remaining method would be an arbitrary state search, which the prompt rules out.
- 15:$F3A9 purpose and the crew role per action: semantic commentary only (already classified). Left to
  commentary uncertainties, with no structural question attached.
- Toolkit: no new issues. Note: Fetch+Read range filter still slows the run heavily (TI-003 known).
  The full watch run hit the 600 s background limit. Its partial stream (~2600 frames) was enough.

## Recommendation
**New cycle (small):** disassembly reviews and, if accepted, applies the L-009 proposal (1 B). Then
commentary updates the $B912 note and the stale "next routine" wording. If L-009 is rejected,
the ROM work is terminal-incomplete with the review above.
