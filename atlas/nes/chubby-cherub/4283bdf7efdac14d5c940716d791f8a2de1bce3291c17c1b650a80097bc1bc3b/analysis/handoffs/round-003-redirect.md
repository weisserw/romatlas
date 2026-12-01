# Round 3 - redirect handoff (attempt r3-a1)

Status: phase COMPLETE (not terminal). One ready lead, commentary-only: L-012. No classification
lead. After L-012 is applied, the rejection review below supports a terminal handoff (classification
100%; remaining work = editorial audit/final acceptance).

## Checkpoint and counts
- Input: pass-003 (maps/pass-003.json sha256 7e3ef8bf...8c0b, byte_identical) + commentary game.asm
  sha256 f2b5ba42...9a7b (round-3 commentary complete). No map/ROM/source/binary change.
- Classification 100%: Code 15837 = Observed 14877 + Static 960; Data 16164; Padding 783; CHR 8192.
  Unknown complement: empty (0 bytes). Proposed bytes: 0. Static residual: 960 bytes in 82 runs
  (unchanged ledger: analysis/redirect/r2-a1/residual_static_after_l010.json, residual.log; pass-003
  counts match).
- Attempt dir analysis/redirect/r3-a1/ (e1..e4 scripts + logs; leads/scenarios .before.json backups).
  Live serve session scratch/rpcd.py (/tmp/ra4283.sock) left running, trace disabled; trace.clear
  was used (live aggregates are not authoritative evidence). Snapshot r3_bonusb exists in that
  session only.

## Findings (artificial routes; bonus B entry by pit fall is an ordinary-play mechanism per source/SC-12, visited here via a PlayerY patch)
F1 Bonus-B overflow items have no visible or gameplay effect. Static: @bonus_b_frame ($844F) calls
   UpdatePowerItem/PlayerCollisions/MoveShot/DrawShot/DrawObjectProjectiles/CheckBonusBGoal only -
   not UpdateItems or CollectItem. Runtime: Items $0300-$034F written only by LoadPageItems stores
   ($A15A/$A16A/$A173/$A17A/$A181) in two full loads (frames 14 and 179 after the pit-fall patch,
   random type bits differ); 60 steady-state frames: 0 reads/writes (control filter $0040-$004F:
   142 events). ITEM_OAM is copied verbatim from layout byte 3, so garbage records hold
   $40/$42/$5A/$A5/$C0 (normally $F0), but UpdateNextItem never runs, item OAM slots 1-10 stay $F0;
   visible bonus-B sprites are BonusBObjects. Next StageRestart rewrites both halves.
   (e1_bonusb_view.log, e2_bonusb_items_access.log, e3_control_timeline.log, e3c_writer_pcs.log)
F2 Life icons: DrawLives draws Lives ($4F) copies of tile $2D (Lives 2 -> 2; patched 4 -> 4 icons on
   screen); Lives decremented per death, game over below 0 -> icons are spare lives. (e4_lives_icons.log,
   scratch/r3_e4_lives4.png)

## Ready lead
- L-012 (commentary, low priority): spec notes for GetItemLayout/ItemPageLists/@bonus_b_frame (F1) and
  DrawLives/StatusRow2 (F2); uncertainties.md updates. Recipe in analysis/leads.json. No map change.

## Rejection review
Residual = 960 Static code bytes (all bytes classified). The only possible map change is provenance
(Static -> Observed); redirect.txt says statically inferred bytes need not and must not be labelled
Observed without fetches. Reviewed against primary artifacts, not prior summaries:
1. Orphans: SceneScriptFrame/SceneScriptStep/SceneStep0-5 $AFE3-$B0C6 (200 B, minus its data tables),
   ObjWanderOrJump $982A-$983E + ObjProbeAbove $9899-$98B2 (47), SfxUnusedCE81 $C9B9-$C9D2 (26),
   SoundUpdateIfDemo $CF1D-$CF20 (4).
   Claim: code role (already accepted). Decisive evidence: own control/data flow - e.g. SceneScriptStep
   clamps SceneStep <6, dispatches through the 6-entry SceneScriptTable $B000 whose entries all land on
   instruction starts in the same block; handlers use PlayerX/PlayerY/PlayerPose/PPU registers
   consistently and end in rts/jmp (game.asm SceneScriptFrame..). Reference audits (r1-a1 F3/F9,
   L-001/L-002/L-006: direct, LE pointer, split immediate, RTS push, six jmp (Temp0) tables) rule out
   any natural entry - they rule out reachability, NOT the code role. Competing interpretation (data
   that decodes) is excluded by the internally consistent jump table + symbol use. Premise checked:
   no requirement of a caller was used to classify; nothing to correct. Only an artificial
   registers.set entry could add provenance, which proves no intended use. Exhausted for the map.
2. LivesEnabled=0 branch $B2AF-$B2B0 (and the $8202-area skip): sole writer TitleLoop $8053 stores $FF
   (game.asm line ~317). Rules out natural execution; code role follows from the surrounding branch
   structure (2-byte ldy #$06 between bne target and fall-through). A RAM patch adds artificial
   provenance only. Exhausted.
3. Rare ordinary-play arms (warm boot $802C, WaitStageEvent arms $818F-$8221, pause $85F7, score
   overflow/extra life $86DD-$874C, BinToBcd carry $855D, clock $A6B6/$A6E4, power drain $A741, 2P/
   game-over/tally variants $B427-$B88A, title input $AF1C, riding $899A, item-touched $9F5C,
   boss-throw geometry $D944-$DAD7, collision corners $D113-$D2CA, music $D063, bonus-B goal $DBA5,
   single rts barriers such as $9FF1/$A098). All are branch arms inside Observed routines with exact
   instruction boundaries fixed by Observed neighbours; no boundary, bank or code-vs-data question is
   open (NROM, single bank context). Strongest alternative (some arm is inline data) is ruled out by
   the decoded branch targets landing on these starts. Recipe if provenance is ever wanted: patch the
   named RAM precondition from s1start with trace on, <=120 frames - yields artificial Observed only,
   no classification/commentary change. Reduced prospects, not a missing fact.
4. Commentary "Still open" after L-012: ScrollStatus intent (only bit0 consumed; mechanics exact),
   projectile lifetime = LoopStageOffset (mechanics exact; "difficulty" is interpretation), enemy
   identities per handler, music/SFX identities. These need knowledge of the designers' intent or
   external game knowledge, not ROM evidence; mechanical descriptions are already complete.
5. Gameplay checklist: SC-01..SC-24; SC-10 ending unavailable (no ending code: StageIndex 12 wraps,
   L-006); SC-15 attempted. No unvisited reachable milestone remains.
Conclusion: no revised inference or test changes classification. Terminal after L-012 is applied.

## Toolkit
No new issues (trace Write events carry no PC; worked around by pairing with Instruction events -
noted, not filed as a bug since the schema does not promise it). Toolkit not modified.
