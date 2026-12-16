# Round 2 redirect handoff (attempt r2-a)

Input: checkpoint **pass-002** (map sha256 2c4a12c2...7de6, byte-identical) + round-2 commentary
(commentary/verification.json byte-identical). Map, ROM, source, state and binary unchanged by this phase.
Classification: 262159 / 262160 bytes (100.00% rounded); 1 B unknown (bank 2 $8E6E, physical 20094).
Proposed classification bytes this redirect: **0**. Research dir: `analysis/redirect/r2-a/`.

**Recommendation: next: disassembly round 3** for L-RD2-001 (provenance promotion of 72 Static code regions,
3562 B, no count change) and L-RD2-002 commentary corrections, then commentary/final audit. On classification,
the 1-byte residual has no remaining method. Expect it to be the terminal incomplete residual (rejection review below).

## Scope
Leads L-R2-001/002/003, L-C2-001/002, L-R1-009 (and L-RD1-004 history), and broad progression (remaining bosses,
ending). L-R1-008 deferred (see below). Free disk ~1.9 GB throughout. Scratch pruned to 1.5 MB.
Two cited snapshots were moved to analysis/snapshots/ (r2a_round6_*). Emulator relay was stopped at the end.

## Findings
1. **$8E6E residual (L-R2-001)**: new exhaustive reference scan (`refscan.py`, output `refscan-8e6e.out`,
   ledger `unknown-ledger.json`). No code reference, pointer-table word, RTS-trick word, immediate pair, branch,
   indexed operand, duplicate code copy or recorded fetch. The word hits are inside tile-index runs. The bank 12
   immediate pair is bank 12's own table base. Every other RTS-RTS pair in classified code has a referenced
   second RTS (b1 $AAEA, b7 $AFE4, b15 $EC6C/$EC85). That makes $8E6E unique, but it is not evidence of a role.
2. **Boss spawn contract (L-R2-003 resolved, corrected premise)**: ScanNewColumn matches when the record column
   equals Layer_MapCol+16 exactly. Records behind the target are skipped, and the pointer advances before the row
   test, so a record whose row fails is consumed. Earlier jumps (boss_col-10..-5) had already passed the record.
   Working jumps: A col 141 + `$78=$0A`; without $78 there is no spawn. F col 238; G col 249. F and G then wait in
   state 1 until Layer0_MapCol >= $100. All seven bosses have now been spawned.
3. **Boss defeats and natural transitions**: emulating a lethal hit sets Obj_DamageTaken=HP and Obj_Flags|=$16,
   the flags ApplyHitDamage sets for bit7 parts. The game's own BossX_CheckHit/PartDestroyed/End code then runs.
   Results:
   - Round 6: G is destroyed. The player then walks off the right edge (GameLoop_CheckExit $848F), giving
     RoundClearTask, the helicopter and the **ending text**. This needs no register forcing (S21).
   - Rounds 5 and 4: F and E are destroyed, followed by natural walk-off clears to rounds 6 and 5 (S22, S20).
   - Round 3: A is destroyed (mid-round). The round end was not reached (S23).
4. **Round 4 brake (L-R2-002, partial)**: the trigger at $94A0 needs round index 3, player X >= $80,
   scroll-right blocked and FixedScreenMode 0. Writing the brake-start stores ($0600=$FF, $05F2=0, $05F1=$0F)
   lets AutoScroll_Decelerate ($95AF, previously Static) run. It calls EnterFadeToArea, which builds boss E.
   Input during the brake can override the fade state. Reaching the map end by play (train gaps) remains open.
5. **Sound $CC (L-C2-002 resolved)**: `sndwalk.py` walks all 35 SoundTable streams with no anomalies.
   - Any byte $C0-$FF is a command. The data uses only $F0-$FA and $FF.
   - $xB, $xC, $xD and $xE never occur.
   - SndCmd_Halt's RTS exits SoundUpdate itself (entered by BEQ), so the channel is parked rather than "held".
6. **Cheat bit0 (L-R1-009 resolved)**: title seq1 sets $38=$01 and seq2 sets $21 by natural input. With bit0
   set, a hurt landing at energy 0 is survived ($89DC fetched); with it clear, the player dies. A/B test in
   `cheatbit0.py`.
7. **Static-only callers (L-C2-001)**: the same scan found no reference of any kind for the 8 entries. This is a
   reachability question only, so it is deferred.
8. Coverage: 9 new artificial-scenario tags (r2a_*). 72 Static code regions (3562 B) are now fully fetched and
   50 partially. No Data or Unknown region was fetched (`newobs-static.txt`), so there is no conflict with the data
   classification.

## Ready leads
| Lead | Evidence | Recipe | Impact |
|---|---|---|---|
| L-RD2-001 | roots.json r2a_* tags; promote_dry.py / promote-dry.txt (72 FULL) | Add 'r2a_' to ART in analysis/tools/r2_promote_observed.py, --dry, compare, apply, validate, checkpoint pass-003 | 0 B classification; 3562 B Static->Observed (artificial) |
| L-RD2-002 | findings 2-6, sndwalk.out | Commentary corrections, 7 items listed in leads.json | readability only |

Scenario recipes (S19-S24 in analysis/scenarios.json) and scripts live in analysis/redirect/r2-a/:
defeat.py, aimfight.py (aimed-fire attempts, superseded by partkill.py), partkill.py, walk.py, brakeE.py,
g_explore.py, lists.py, cheatbit0.py.

## Deferred / rejected avenues
- Static-only callers (L-C2-001): every static reference form is negative, so only new runtime evidence could
  help. No bytes depend on it.
- L-R1-008 (heuristic data spot-check): no unknown byte depends on it. The r2a runs fetched no Data region, which
  adds negative evidence for embedded code in the visited paths.
- Natural round-4 map end and round-3 end: both are blocked by play difficulty (train gaps; deaths near col 159).
  The artificial alternatives above reached the same transitions. More attempts would mean long input tuning
  with little structural value.
- Bosses B/C/D defeats and round 1/2 clears: not run. The same partkill.py recipe applies (kinds $11.., $33/$34
  families). This was skipped as low value because the ending is now reached.
- Aimed real-shot boss kills (aimfight.py): one gun part fell. In 3000 frames the remaining parts were not
  destroyed, because the boss moves and the platform layout gets in the way. Replaced by the flag-emulation method.

## Rejection review (L-R2-001, bank 2 $8E6E, physical 20094, 1 B)
- **Claim tested**: is the byte code (an unreferenced dead return) or data/filler? Classification needs either
  role with exact 1-byte bounds in context [2,3,14,15].
- **Decisive evidence**:
  - refscan-8e6e.out shows no reference of any kind; the hits are inside data runs or in another bank's window.
  - unknown-ledger.json lists the neighbours: an observed RTS before it and an observed, JMP-targeted routine
    start after it.
  - roots.json has no fetch at 20094.
  - The ROM-wide RTS-RTS comparison is in the ledger.
- **What this rules out**: any referenced code role, any table or pointer role, and a pushed-return entry.
- **What it does not rule out**: dead code (a leftover return like bank 7 ReadDemoInput_Mode2, which here has
  lost its branch) versus a filler byte. Both are equally consistent.
- **Independent constraints combined**: both boundaries are fixed by observed code, so the bounds are exact.
  The role is still undecided. The byte is not a uniform run, a repeated pattern or visibly non-instruction
  content, so the generic-data rule does not apply. evidence-policy.md says a lone unreferenced return opcode
  lacks sufficient structure.
- **Strongest competing interpretation**: dead code, which is what the RTS-RTS idiom elsewhere in the ROM
  suggests. It is not proven, because the other pairs are referenced and this one is not.
- **Outcome**: no supported proposal and no revised test exists without a new evidence class (a fetch or a
  consumer). Retain unknown. This is the terminal residual unless such evidence appears.
