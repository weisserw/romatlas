# Round 3 redirect handoff (attempt r3-a)

Status: COMPLETE. Recommendation: TERMINATE redirect cycling and proceed to final editorial audit /
acceptance. No structural (classification/bounds/bank) avenue remains; three low-priority text/evidence
leads are ready and fit inside the editorial audit (no disassembly cycle needed).
Input checkpoint: pass-003 (maps/current.json == maps/pass-003.json, sha256 5d50f0ad..., verified
byte-identical) + round-3 commentary (game.asm sha256 a1054152...). Classification 100.00%
(262160/262160; Code 34252 = Observed 25413 / Static 8839, Data 95506, Padding 1330, CHR 131072);
unknown complement empty (re-summed). Proposed vs accepted bytes: 0 classification changes proposed.
No map/state/source/ROM/toolkit edits. Record: analysis/redirect/r3-a/notes.md; tools r3-a/tools/;
evidence r3-a/evidence/. r1-a and r2-a reused by reference.

## Findings
1. Sfx effect 2 / SfxSweepDown $92FB (commentary optional check 1). Script $912B = [$92D0,60]
   [$92E6,120][$92FB,stop]; SfxTick is NMI-driven, so step 3 needs ~182 frames. Only starter:
   ShowYardMarkerSprites (jsr PlaySfx at $AAC6; all PlaySfx sites use immediates; Sfx_Chain only
   chains to effect 3). Its NmiCountdown-paced sweep is fixed at ~154 frames (A/B shortens) and ends
   with PlaySfx 0. Natural no-patch/no-input run from duel_start.snap (sfx2.py, sfx2b.py): step 2 at
   frame 61, replaced at frame 154, $92FB never ran. Structure unchanged (supported handler). -> R3-1.
2. Behavior ids $8D-$96 (optional check 2), new method: interpreter PC-advance contract.
   Script_RotateFacing ($F1) exits only to Script_MoveLiteral_Skip25 (after AdvanceScriptPc), so
   $F1 is terminal; id $8C (F2|F4 40 EE|F3 00|F1) parks there and cannot fall into $8D. With r2-a's
   writer domain, $8D-$96 have no entry (RAM corruption excluded). RunRobotScript header "each command
   is 3 bytes" is inexact (fetch 3, advance 1-3, $F1 none). -> R3-2. Field +3 watch not run (could
   only add a negative observation to a complete writer domain).
3. 40 unlabeled map Data regions still carry pass-001 "role/format not further resolved" evidence;
   all 40 have commentary dnotes/labels (e.g. OffenseFormations, MessageTexts, YardMarkerChars).
   Map/sharing-deliverable lag only. -> R3-3.

## Ready leads (analysis/leads.json; all low, text/evidence-only, no kind/bound change)
- R3-1 commentary: SfxSweepDown / ShowYardMarkerSprites / uncertainties (effect 2 cut off).
- R3-2 commentary: BehaviorScripts note + uncertainties ($F1 terminal, no fall-through); RunRobotScript
  command-length wording.
- R3-3 editorial audit: align 40 map Data labels/evidence with the commentary via map.annotate (same
  bounds/kind/provenance), validate, export, verify byte-identical.

## Compact rejection review (evidence-policy.md)
Full text with links: analysis/redirect/r3-a/notes.md "Rejection review". Summary:
- "A Static island (22 regions/743 B) is data": decisive r2-a static-islands.txt +
  control-edge-conflicts.txt (empty); rules out any reader/control edge into them; combined with
  calling conventions of Observed helpers and no table pattern. Competing "leftover data that decodes"
  has no reader. Static code stands; reachability unresolved, not dead.
- "$92FB reached in play": ruled out for the only starter (static timing + r3-a logs); structure
  unaffected.
- "Ids $8D-$96 reachable": writers (r2-a Q2) and fall-through (r3-a Q2) ruled out; Data unaffected.
- "Screen tables / bank 5 $A749 tail / bank 11 $BCED fill have a consumer": only direct/immediate
  references ruled out (r2-a datarefs.py); a computed reference is untested but cannot change the
  already generic-data role -> no useful revised test.
- "More gameplay would change classification": all milestones visited or unavailable (scenarios.json;
  ending unavailable by code, r2-a Q5); play would only change provenance (TK-002 trace speed).
No rejection rests on an unsupported prerequisite or an overbroad counterexample; classification is
complete with evidence independently of these reachability/semantic questions.

## What remains for final acceptance (workflow.md / goal.md)
- commentary/review.json: 1314/1314 regions reviewed; editorial_audit status "pending" -> run the
  final editorial audit (naming/comment gaps, consistency) and apply R3-1, R3-2 (commentary) and
  R3-3 (map labels/evidence) there.
- Known editorial issues: 5 explained numeric operands (round-3 commentary); tentative meanings
  (play-book kinds, GetPlaySelectMode, SideIsB, OfferRobotUpgrade sides) must keep explicit uncertainty.
- Then fresh byte-identical verification and refreshed reading copy; final checkpoint.
- Honest residuals to report: 8839 B Static-only code (8096 statically connected + 743 B unreferenced
  islands), natural reachability not claimed for RAM-patched observations; no full compatibility claim.

## Housekeeping
Scenarios: +2 entries (yard-marker sweep visited; later-game review deferred - nothing left).
Toolkit: no new issues (TK-001..TK-003). Server/daemon stopped; scratch /root/r3a_scratch removed.
