# Round 2 redirect handoff (attempt r2-a)

Status: COMPLETED. Input checkpoint pass-002 (maps/current.json == analysis/state.json ==
maps/pass-002.json, sha256 f660299080e4b722beb66e4cfb72db4601c43a0cc2bb75548cddfa201e6cfc7c).
Map, state, source, ROM and configured binary untouched; no new checkpoint (research records only).
ROM classification: 100.00% (24592 / 24592; 0 unknown). Unknown complement: empty.
Records: analysis/redirect/r2-a/ (scripts, input logs, coverage, comparisons, logs, one natural
snapshot, one screenshot, static-island-review.md). r1-a untouched. No RAM patches were used:
every runtime result below is natural (controller input only) or read-only inspection.

## Findings
F1 Song 0 at game start - CONFIRMED (commentary question 1). song0.py / song0-result.json:
   after the second Start (frame 186) @song0Reset $FD4D/$FD50 is fetched, then MusicIndex[0]
   ($FE59 = 4) and the song-0 header $FE5D-$FE61 = 0F 71 FE 11 21 are read. Sound $10 = song 0 =
   game-start tune; r1-a SF-5 ("never loaded / stop") is wrong (commentary already corrected).
   The per-frame Read of $FE59 in traces is the `rts` dummy read at $FE58 (fe59.py), not data.
F2 LanderPickup page rule - RESOLVED (question 2). GroundHumanoids = 8 (page,x) pairs in the
   512-px nametable ring; CameraXPage is 0/1. D = humanoid(page 0 promoted to 2 when
   CameraXPage = 1) - camera, in (-256,512). Off-screen lander (status 1-4, RngState >= $A0):
   takes the highest-index humanoid with D high byte 1 (256..511 px, off screen past the right
   edge); D hi 0 (on screen) and $FF (off screen behind) are skipped; removed humanoids (page
   $F4) never match. On-screen lander: humanoid on screen 3-6 px right of the lander X (source
   says 2-6). Quirk: after `bcc @nextHumanoid` the next `sbc CameraX` runs with carry clear.
   Natural runtime (monitor.py over scenario C, RAM polled every frame; natural-C-monitor.json):
   17 abductions, 16 by off-screen landers - every one took exactly the predicted humanoid; the
   1 on-screen pickup had humanoid screen X = lander X + 3. No counterexample.
F3 OBJ_09 = sprite attribute byte - RESOLVED (uncertainty). DrawMetasprite uses only bit 4 of
   OBJ_ATTR (+8) (-> OAM h-flip $40) and then `iny` reads +9: (+9 & $23) = OAM palette bits 0-1
   and priority bit 5. Template values 0-3, AnimateEnemies 2/3 by kind, ship flash 1.
   obj09-oam-check.txt: OAM attributes match on natural snapshots (ship $40, lasers $41, lander $02).
   The DrawMetasprite header comment is wrong (says palette/priority come from OBJ_ATTR).
   OBJ_TILES is stored high byte first (+6 hi, +7 lo).
F4 L7 natural Obj0540 - FOUND (materially different method: tier-3 wave of scenario C with
   reserve ships, frame 7000, instead of the last ship at 14662). Diagnosis first: scenario C
   reached SpawnObj0540 twice ($D583 hits 2) but no WarpState start with slot $0A followed, so
   StartMaterialize refused (explosion/laser busy under the firing bot). AdvanceRng runs in the
   idle loop until NMI, so random draws depend on CPU load and inputs (no exact-attempt replay).
   Route: scenario C inputs to 7000, then passive no-fire drifting (l7search.py); Obj0540 status
   leaves $F4 at ~7900, on screen from ~8088 (small saucer: natural-obj0540-frame8217.png).
   Traced segment 7000-8216 from the untraced natural snapshot (natural-C-frame7000.snap) matched
   all 19 checkpoints; 3713 starts, 0 outside code. Newly natural: region 102 $D86E-$D8AD (all 29
   starts), region 104 $D8AF-$D8C7 (11 of 13; $D8C8/$D8CA = sectors 1-2 VX branch not taken),
   region 247 $D7B4-$D7C0 (all 6; Obj0620 off-screen return). natural-obj0540-vs-pass-002.txt.
   Scenario C also spawned the Obj0620 pair and (tier 3) the Obj05E0/Obj0600 pair naturally.
F5 Other cheap natural tails: menu Up (menuup.py: MenuCursor 0 -> 3; region 238 $D235-$D238) and
   player-2 GAME OVER in 2P game B (r1-a scenario B to 9570 + seeded random play to 10190;
   regions 225 $CBA9, 236 $D16C, 76 $D331-$D347 ScreenGameOverP2). 0 fetches outside code.
F6 Static-code reachability review (static-island-review.md): 631 B = 328 B no static route
   (SF-2/SF-4, sound 1), 65 B invariant-guarded (IRQ, $A1, MutantHoldFlag), 238 B gated tails;
   133 B of the latter now have natural routes (F4/F5). Remaining gated 105 B need rare states
   (wave >= 8 multiplier cap, PPU buffer overflow, side-pair Y wrap, bullet-3 expiry, P2 bombs);
   provenance only, not pursued. None carries a code/data question.
F7 Coarse data blocks: no classification question. $FE59-$FFED splits exactly into MusicIndex
   (04 09 0E 13 -> four 5-byte headers $FE5D-$FE70), MusicHeaders, MusicStreams $FE71-$FFED (first
   stream right after the headers; song 2's stream $FFE5 ends with $00 at $FFED before the $FF
   fill). $C68D-$C982 is split into ~40 consumer/template-bounded tables in the source. Both
   structures are already in commentary/source labels; mirroring them as labelled map sub-regions
   is optional (map labels are null by project convention). Per-song stream bounds would need a
   music-parser simulation; not needed.
F8 Var_BC and $0100 = $0F: no reader found (static; plus a sampled RAM watch, ramwatch.py);
   dispositions unchanged (write-only flag / unexplained reset write). No further method.

## Leads (analysis/leads.json; pass record added)
- Updated: L7-natural-obj0540 deferred -> READY (medium): provenance for regions 102 (Observed),
  104 split at $D8C8 ($D8AF-$D8C7 Observed, $D8C8-$D8CC Static), 247 (Observed); 102 B.
- Produced: L8-natural-provenance-tails READY (low): regions 238, 225, 236, 76 Observed; 31 B.
- Produced: L9-commentary-r2-corrections READY (medium): OBJ_09 -> sprite attribute (rename),
  DrawMetasprite header, OBJ_TILES byte order, LanderPickup rule (3-6 px, page rule), natural
  special-group spawns + saucer screenshot, song-0 confirmation, uncertainties.md update.
- Consumed: none. Prior leads unchanged.

## Structural proposals
None. No kind or code/data boundary changes; L7/L8 are provenance (Static -> Observed, one split at
an instruction boundary) and reuse saved coverage (no replay needed).

## Scenarios (analysis/scenarios.json)
S13 natural Obj0540 -> visited; S11 falling humanoid -> visited (fetched in natural scenario C);
new S14 (menu Up, P2 game over) and S15 (game-start music) visited. Ending: none exists (S10).

## Rejection review (compact; residual open items, for the final-acceptance decision)
- Remaining Static code 631 -> 498 B after L7/L8. Claim needed: code (already accepted).
  Decisive evidence: contiguous decode inside observed routines/alternate entries; 0 natural
  fetches outside static starts in A/B/C + r2-a segments. Rules out: data interpretation. Strongest
  competitor: none found (no trace or reference contradicts the decode). Reachability negatives
  (SF-2/SF-3/SF-4) rest on whole-PRG reference scans and writer domains, retrieved and still valid;
  gated tails are not claimed unreachable. No revised test changes classification.
- Data blocks 202/211: role and exact outer bounds supported by consumers + fill/code neighbours;
  sub-structure documented in source. Competing interpretation (embedded code): no code reference
  into either block, visible record/fill patterns. Nothing further needed.
- Semantic unknowns (Var_BC, $0100, enemy game names, sound identities by ear): no reader or
  independent identification source; mechanical descriptions suffice. No useful revised test.

## Recommendation
One short further cycle, then final acceptance: disassembly applies L7 + L8 (provenance only, new
checkpoint pass-003, byte-identical verify) -> commentary applies L9 (equate rename + comment fixes,
review credit carried) -> brief redirect to confirm nothing new -> final editorial audit and
byte-identical verification. If the coordinator prefers, L9 alone could be folded into the final
editorial audit, but L7/L8 need a map checkpoint. No further research avenue is promising.

## Toolkit
TI-4 added (suspected doc mismatch: trace.query returns only `events`, no total/next_offset; low
impact). TI-1..TI-3 unchanged. Traced stepping ~2-3 fps on the shared single-CPU host (TI-2);
untraced replay with per-frame RAM polling ~4-17 fps.
