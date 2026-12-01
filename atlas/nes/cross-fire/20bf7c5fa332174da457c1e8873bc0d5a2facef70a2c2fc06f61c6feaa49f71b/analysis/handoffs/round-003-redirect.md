# Round 3 redirect handoff (attempt r3-a)

Input: checkpoint **pass-003** (map sha256 236e9f85...9fba, byte-identical) and the round-3 commentary
(commentary/verification.json, byte-identical). This phase did not change the map, ROM, source, state or binary.
input/game.nes sha256 is unchanged.

Classification: 262159 / 262160 bytes. The 1 unknown byte is bank 2 $8E6E (physical 20094).
Proposed classification bytes this redirect: **0**. Research dir: `analysis/redirect/r3-a/`.

**Recommendation: next: disassembly round 4.**
- L-RD3-001: provenance promotion of 38 Static code regions (2325 B) to Observed. Artificial scenarios; no count change.
- L-RD3-002: commentary update. The boss C/D exit question is now answered.
- After that, expect the outcome to be terminal incomplete with the accepted 1-byte $8E6E residual (review below).

## Scope
- Commentary questions 1 and 2:
  - boss C/D exit flag;
  - L-R2-002 reachability.
- Unvisited gameplay milestones in analysis/scenarios.json.
- A new-evidence check of $8E6E (L-R2-001) and of the 8 static-only routines (L-C2-001).
- Stale lead L-R1-004.
- L-R1-008 status.
- The r2-a $8E6E reference scan was not repeated. Its premises are unchanged and there is no corrected inference.

Relay: analysis/tools/rpcd.py, started and then stopped at the end. All runs were bounded:
- 300–4400 frames per run;
- traces Instruction/ControlFlow/BankSwitch only;
- traces cleared after each roots dump.

Disk free: ~1.9 GB throughout.
- Probe snapshots and pictures were pruned.
- Two snapshots were kept, in analysis/snapshots/ (r3a_*).

## Findings
1. **Boss C/D exit (answered).** Method: bosskill.py, which reuses the partkill.py lethal-hit emulation after the
   battle has started.
   - **Boss C** (S26): the battle ends (FixedScreenMode 130 -> 0) and scrolling resumes, but **ProgressFlags $05CB
     stays 0**.
   - **Boss D** (S27, same round index 1):
     - $05CB=1 at +120f.
     - The map ends at column 272.
     - The player walks off at X=256, the round clears, and round index 2 gameplay starts.
   - So the round-2 exit is opened by boss D. This matches the static reading: BossD_Init clears ProgressFlags and
     BossD_End sets it.
   - Logs: bossC_kill.log, bossD_kill.log.
2. **Round 1 clear (new milestone, S28).**
   - Boss B is destroyed and $05CB=1 at +120f.
   - Natural walking reaches the map end at column 240.
   - The player walks off, the helicopter pickup scene plays, and round index 1 starts.
   - Log: bossB_kill.log.
   - Every round clear (1–6) and the ending have now been visited. Rounds 1, 2, 4, 5 and 6 are artificial boss kills
     with a natural walk-off. Round 3 is an artificial flag store (S25).
   - Pitfall: pressing Start during the walk pauses the game. An early probe stalled at column 211 for that reason.
3. **$8E6E (L-R2-001), new-evidence check only.**
   - The three new traces added 1675 root keys. None is a fetch at physical 20094.
   - No Data or Unknown region was fetched anywhere (newobs.txt lists only Code/Static regions).
   - No new evidence class, so the byte is not reopened.
4. **L-C2-001.** None of the 8 static-only entries was fetched in the new traces. No byte impact. Still deferred.
5. **Provenance (L-RD3-001).** promote_dry.py compares roots before and after this attempt (roots.before.json).
   - 38 Static code regions became fully fetched at their own CPU view, 2325 B in total, with ctx_ok for all.
   - They are in banks 0, 1, 6, 10, 11, 14 and 15: the boss B/C/D defeat, end and part code, and the round 1/2
     clear paths.
   - 20 more regions are newly partial and stay Static.
6. **S10 two-player: unavailable.**
   - ReadJoypads ($C34E) stores pad 2 in $32, but the source has no reader of $32.
   - The title offers no 2-player mode.
   - The cheat sequences were already resolved (S04, S24).
7. **L-R1-004** was a stale "ready" lead from round 1. FarJumpPair0 $F6BD, its return word and its stub are all
   classified, so the lead is marked superseded.

## Ready leads
| Lead | Evidence | Recipe | Impact |
|---|---|---|---|
| L-RD3-001 | r3-a/promote-dry.txt (NEWFULL lines), newobs.txt, tags r3a_bossC_kill, r3a_bossD_kill_r2clear, r3a_bossB_kill_r1clear | Copy analysis/tools/r3_promote_observed.py to r4_*. Change the evidence prefix to "Round 4 (L-RD3-001)" and cite S14–S28 in the artificial note. Run --dry and compare the (offset, length) set with the 38 NEWFULL lines. Then apply, map.validate, write checkpoint pass-004 and verify. | 0 B classification; 2325 B Static->Observed (artificial; natural reachability not established) |
| L-RD3-002 | bossC/D/B_kill.log, S26–S28 | Commentary: replace the "boss C… probably because boss D follows (not tested)" uncertainty with the tested result. Optionally note the round 1/2 map-end columns 240/272. | readability only |

Script reuse: `bosskill.py <snapshot|roundsel> <col> <kinds_hex_csv> <walk_frames> <tag|-> [export]` and
`jumpwalk.py`. The boss part kind lists come from KindInitTable and BossC_PartList (+0 C, +$10 D).

## Deferred / rejected avenues
- **L-R2-002: natural round-4 train-gap traversal and the natural round-3 end.** These are reachability questions
  only, with no byte dependency.
  - The artificial paths (S20 brake/boss E, S25 round-3 exit) already exercise the same code.
  - Natural success would need long input tuning (deaths at the train gaps and near column 159), which falls under
    the excluded "difficult manual play" category.
  - Deferred. Reason: diminishing prospects; the code is already covered.
- **L-C2-001.** Every static reference form is negative (r2-a refscan). The new traces covered every round clear
  and fetched none of the entries. No method remains short of untargeted play, and no bytes depend on it.
- **L-R1-008.** Every new trace fetched no Data region. No unknown byte depends on it. This is a quality check for
  the final audit, not a redirect avenue.
- **Natural (unaided) boss kills.** r2-a's aimfight.py failed in 3000 frames. The game's own defeat, end and
  round-clear code is now observed for all seven bosses, so this adds nothing structural.

## Rejection review (L-R2-001, bank 2 $8E6E, physical 20094, 1 B). Reaffirmed, not repeated
- **Claim:** code (a dead return) versus data/filler, with exact 1-byte bounds in context [2,3,14,15].
- **Decisive artifacts:**
  - analysis/redirect/r2-a/refscan-8e6e.out: no code, pointer, RTS-trick, immediate-pair, branch or indexed
    reference.
  - analysis/redirect/r2-a/unknown-ledger.json: the neighbours are an observed RTS and an observed, JMP-targeted
    routine start, so the bounds are exact.
  - analysis/observed/roots.json, now including the r3a_* tags: no fetch at 20094.
- **What it rules out:** every referenced code, table or pointer role.
- **What it leaves open:** an unreferenced dead return versus a filler byte. evidence-policy.md: a lone unreferenced
  return opcode lacks sufficient structure. A single byte is not a uniform run or a pattern.
- **Change this round:** none. The new gameplay coverage (round 1/2 clears and boss B/C/D defeats) adds negative
  fetch evidence only.
- **Outcome:** retain unknown. This is the accepted terminal residual unless a fetch or a consumer appears.

## Unvisited gameplay milestones (review)
Every scenario is now **visited** or explicitly closed:
- S01–S09 and S13–S28 are visited.
- S11 and S12 are superseded (by S15/S28 and S19/S21).
- S17 (natural round-4 end) is attempted and deferred, as in L-R2-002.
- S10 (two-player) is unavailable: the game is single-player.

Milestones reached:
- every round intro;
- all seven bosses spawned and defeated;
- all six round clears;
- the ending text, THE END and the return to title;
- game over/continue.

No practical shortcut remains for an unvisited later-game milestone.

## Artifacts
analysis/redirect/r3-a/:
- scripts: bosskill.py, jumpwalk.py, probe.py, promote_dry.py;
- logs: bossC_kill.log, bossD_kill.log, bossB_kill.log;
- outputs: newobs.txt, promote-dry.txt;
- before-copies: leads.before.json, scenarios.before.json, roots.before.json.

Snapshots: analysis/snapshots/r3a_round2_afterC_artificial.snap.json and r3a_round3_after_r2clear_artificial.snap.json.

Toolkit: no new issues.
