# Round 4: redirect handoff (attempt r04-a)

Input checkpoint: pass-004 (byte_identical true; ROM classification 100.00%,
262160/262160, 0 unknown). Inputs: round-04 commentary handoff,
commentary/uncertainties.md, leads.json, scenarios.json, round-03 redirect handoff.
- Research dir: analysis/redirect/r04-a/ (tools/, evidence/, leads.before.json,
  scenarios.before.json). Scratch (~7 MB of coverage and store copies) was deleted after
  the summaries were promoted to evidence/.
- Map, state, source, ROM (sha256 0a20d72e...) and binary were not touched. Each emulator
  run used its own copy of the store. No servers are left running.

## Result
- Two ready leads, both **low priority with 0 bytes and no code/data boundary change**:
  - **L032** fixes a commentary error and resolves a role.
  - **L033** covers the map label and evidence notes.
- Proposed bytes: 0. Accepted bytes are unchanged (262160 classified, 0 unknown).

## (a) Bosses of worlds 4-8 (S011 visited, S012 attempted)
- **Method:** the r03-a route `boss_visit.py tgt`. It patches $0033 = tgt-1, then sets
  $040C=3 in the last round of a world. The last-round indices came from RoundInfoTable
  (raw bytes listed in L032).
  - This round's tgt values: 11 (4-3), 14 (5-3), 16 (6-2) and 18 (7-2).
  - The S010 "x-3 round" rule applies only to worlds with three rounds. Worlds 6-8 have
    only 2/2/1 rounds, so the rule here is "the last round of the world".

| World | RoundIndex | Boss state | Handler | HP | Bonus digit |
|---|---|---|---|---|---|
| 4 | 11 | 6 | BossFlyer (underwater arena) | 40 | $C9 |
| 5 | 14 | 7 | BossHopper | 40 | $CB |
| 6 | 16 | 8 | BossFlyer | 40 | $CD |
| 7 | 18 | 9 | BossHopper | 40 | $CF |

- The rule state = world nibble + 3 now holds for worlds 1-7 and 9.
- **New artificial-only fetches of Static code** (evidence/boss_w4_8_cov_summary.json):
  - World 4/6 debris shots: Obj08_Spin (bank 12 $9364), SpawnProjectile_Debris ($A0D9),
    LaunchDebris ($DEF6) and the Sfx18 tail.
  - World 5 only: the BossFireControl_Attacking state-7 walk ($A770-$A78A), plus
    BossWalkRight/Left and BossHitWallLeft/Right ($A673-).
  - World 7: BossArenaHelper_Run painted 4 cells with tiles $70/$71/$78/$79. Its visible
    effect was not isolated, because the camera moved between the screenshots.
- **0 fetches in Data regions** in all runs.
- **Not fetched:** none of the 13 code regions with confidence < 0.8, nor $977A, nor
  BossReverseX $A66B.
  - BossReverseX's siblings at $A673+ were fetched in world 5. This makes the
    "unreferenced head" reading stronger, but it is still not proof.
- **World 8 was not reached.**
  - $0033=18 first plays a story scene (mode 8), which Start skips. After that, 8-1 has no
    arena exit, so $040C=3 does nothing there.
  - A bounded play of 8-1 (1500 frames, about 12 minutes of wall time with the trace on)
    showed no boss, and it was stopped.
  - The world-8 boss is state 10, BossHopper_Run, a handler already run for worlds 1/5/7.
  - Missing fact: the length of 8-1, or an arena-entry contract for a level without
    sub-areas. The value is low.

## (b) RoundInfoTable bit 7 (L032, static)
- **The flag's only consumer** is RoundStartMode $F3E3 (phys 0x1F3F3, `BD 09 E5 10`,
  LDA $E509,X / BPL). Flagged rounds start with a 250 time limit instead of 200.
- **Every other read masks bit 7 off.** A ROM operand scan found 21 indexed reads of $E509:
  - 19 are followed by AND #$0F, #$70 or #$7F;
  - 1 is PHA followed by AND #$0F;
  - 1 is the BPL above.
- **Flagged rounds:** indices 10, 11, 13, 15, 17 and 22, which are rounds 4-2, 4-3, 5-2,
  6-1, **7-1** and 9-3.
- **Commentary error:** the source says "6-1, 6-3", but round 6-3 does not exist. Its text
  also calls the bit's meaning "not established".

## (c) Map label misnomer (L033)
- Region 0x106C0 still has the label StatusBarTemplate. Its evidence text already admits
  this is not a status bar, and the source uses BossBonusDisplayTemplate.
- The portable map is a deliverable, so its label should agree with the source. This is a
  one-label map.annotate edit; L033 also carries the StateList_Type27 note update.

## Rejection review (remaining doubts)
- **Premises are unchanged from r03-a**, except that four more artificial arena runs found
  0 Data fetches and did not reach any doubted region. The r03-a review is reused:
  - **Lone RTS bytes (code 0.6, L027).** Exact-boundary placement, no reference and no data
    reader. The four new runs executed the surrounding boss code (for example $A531-$A56A
    in worlds 4/6) without reaching them. Reclassifying would not move any decode
    boundary.
  - **$977A, $A66B, $8568, the SFX triples $9652/$97F8, $CE01, $FA61 (code 0.7-0.8).**
    Each has a routine contract that matches referenced siblings, and none has a pointer
    or word reference.
    - The only open question is natural reachability.
    - New: $A66B's siblings were fetched in world 5, but the head itself was not.
    - No selector or caller exists to trace.
  - **Bank 12 $8D1F (0.75) and bank 1 $BFA7 (0.8 data).** The extents were confirmed in
    r02-a, and nothing new was found.
- **What changed:** worlds 4-7 have now been visited (artificially), and a comment error
  plus a role (bit 7) were found statically. None of this touches a code/data boundary.

## Deferred
- **World 8 boss (S012):** see the missing fact above. Its handler is shared.
- **Natural boss defeat:** the setter is known, and the value is low.
- **SFX without callers, BossArenaHelper's visible effect, unused DMC, SndStreamParamDD/E1:**
  readability-tentative only. No discriminating method is known beyond what is recorded.
- **L009:** readability only.

## Recommendation
**Ready leads -> round 5: L032, L033** (commentary and label/evidence only, no structural
change). The coordinator may instead fold them into final acceptance as editorial
corrections. In either case, no further structural changes are expected, and the
remaining doubts are reachability-only.

## Toolkit
No new issues.
