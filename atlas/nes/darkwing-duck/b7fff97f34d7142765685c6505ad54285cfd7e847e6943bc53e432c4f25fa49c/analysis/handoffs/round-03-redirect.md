# Round 3 - redirect handoff (attempt r03-redirect-a)

## Scope and checkpoint
- Input checkpoint: pass-003. 100.00% classified, 0 unknown bytes, byte-identical. The unknown-complement ledger is empty.
- Input questions came from commentary/uncertainties.md:
  - Q2: SndReadByte's writes to $8000/$8001.
  - Ending actor identities.
  - The TimerHudTemplate header.
  - The natural route into the boss sections.
  - Callers for L-018 and $F68F.
- Records are in analysis/redirect/r03-redirect-a/: findings.json, proposals.json (empty), evidence/ and tools/.
- I started a serve process for this attempt and then stopped it. Scratch files were deleted.
- input/game.nes, analysis/state.json and maps/current.json have the same sha256 before and after.
- The toolkit, maps and commentary source were not touched.

## Findings
1. **Q2 sound high-window path.** SndReadByte_HighWindow ($8047-$806B, 16K bank 3) is never needed by this ROM's sound data. Its $8000/$8001 writes are MMC3-style; on this MMC1 board they would be serial-port writes.
   - Static: all 62 non-null header pointers are in $8C0B-$B3DD.
   - Static: walking all 60 music tracks and following 239 loop/jump targets stays within $8C14-$AF10. No target is >= $C000.
   - Runtime: a traced sweep of all 64 ids (30 frames each) fetched SndReadByte but never the high-window path. The round-1 and r02 runs never fetched it either.
   - Limit: sound-effect script jump targets were not statically parsed; only the sweep covers them.
   - Evidence: evidence/sndwalk.json, evidence/n7-sound-sweep.json.
2. **Natural boss-room route.** The route is now known statically.
   - Each stage has a per-screen flags table ($DF70/$DF80). When the player touches a collision class-5 tile, ProbeTileCollision_SectionWarp ($EBC8) stores flags & $1F into both SectionWarp and SectionId.
   - The $Cx screens of each stage carry two sections:
     - An odd section: a mid-stage area change. It targets the same or an adjacent screen and changes the music.
     - An even section, $02 + 2k: the boss room.
   - Stage 3 has only $08.
   - Experiment N5/N6 (stage 0):
     - Setup (artificial): I placed the player on screen $31 (flag $C2) using LoadSection's own loader.
     - With ordinary inputs, the game itself set SectionWarp = SectionId = $02 at X=212. ProbeTileCollision_SectionWarp was fetched.
     - It then loaded section $02 with the boss objects $50/$51/$52.
   - The only other writers of a nonzero SectionWarp are the door objects and the timed-room controller. Both need TimedRoomFlag, which stayed 0 here.
   - Evidence: evidence/screen-flag-sections.json, evidence/n5-n6-boss-entry.log, evidence/n6-boss-room-entered.png.
3. **TimerHudTemplate header.** TimerHud ($05E8) is a RAM metasprite frame.
   - Bank-5 frame-set A entry $FB points to $05E8, and the timed-room controller's animation $3E uses frame $FB.
   - Frame format:
     - byte 0 = sprite count - 1 (5, so 6 sprites);
     - byte 1 = sprite-offset layout id ($7E: four sprites in a row at Y-8, two below);
     - then (tile, attribute) pairs: $7C, $B4, $B5, $B6 for the 4-tile TIME label, then $73 and $70 for the digits.
   - So bytes 0-3 are the count-1, the layout id, the first label tile and its attribute.
   - HudSprites $05B0 (frame $1F) and $05C2 (frame $9C) use the same format.
4. **Ending actors.** I captured the ending visually (artificial run, from the r02 snapshot).
   - Slot 1, animation $2F: a caped duck rider on a purple motorcycle. It becomes $B3 (bike tipped up) in phase 2.
   - Slot 2, animation $AE: a small grey object entering from the left.
   - Slot 4, animation $C6: grey road-dash sprites wrapping across the road.
   - Slot 5, animation $C5: behind the background and not visible.
   - Slot 3, animation $B4: the rider thrown up and to the left across the moon.
   - Then 'THE END' appears.
   - The names are tentative (probably the hero on his motorcycle). No in-game text names the actors.
   - Evidence: evidence/n8-*.png, evidence/n8-ending.log.
5. **Callers for L-018 / $F68F.** I ran an independent pointer-encoding scan (little- and big-endian, entry and entry-1 for RTS dispatch). Every hit is one of:
   - a coincidental byte pair in generic data that no indirect-jump code reads;
   - an operand coincidence inside code;
   - a JMP to a different target.
   No caller was found, which confirms r02. Evidence: evidence/ptrscan.json.
6. **Misleading label.** SectionWarpTbl_E593 is actually the per-section sprite-palette id that LoadSection passes to LoadSpritePalette.

## Proposed commentary corrections (editorial; no classification change)
- **Q2:** state that the high-window path is not used by this data set (static walk plus sweep). Keep the MMC1 serial-write remark.
- **Screen flags / sections:** document the bit-7 $Cx screens, the odd/even section pairs, and the class-5 warp. Mark the meaning of the $41/$42 flags (on vertical-scroll screens) as not established.
- **TimerHudTemplate, TimerHud and HudSprites:** describe the RAM metasprite frame format. This resolves the "bytes 0-3" uncertainty.
- **EndingScene:** add the visual actor descriptions, marked tentative.
- **Rename:** SectionWarpTbl_E593 becomes SectionSpritePalTbl (or similar).

## Lead IDs
- Produced: none.
- Updated: L-005, L-018, L-019 (attempt records).
- Ready: none.
- analysis/scenarios.json: added S19 (natural warp into the boss room), S20 (sound sweep) and S21 (ending actors).

## Terminal review (compact, evidence-policy.md)
None of the findings changes code-versus-data or boundaries, so there is no ready lead.

The weakest remaining claims, checked again:
- **$F68F-$F694 (Code, 0.6).**
  - Decisive evidence: the carry/control contract (r02), and the fact that no pointer, branch or fetch reaches it. This round's encoding scan is also negative.
  - What it rules out: an ordinary direct or table caller.
  - Competing reading: data. It has no consumer and sits between an RTS and a code entry.
  - A test that could change this would need a caller or consumer. None exists in the classified program, and broad, boss and ending runs never fetch it.
  - Verdict: the inference is sufficient for code at 0.6. Reachability stays unknown.
- **L-018 routines.** These are complete contracts and sibling idioms. Two independent caller scans found nothing, so this is a reachability gap, not a structural one.
- **SndReadByte_HighWindow.** This is Static code reached by a conditional branch from observed code. The data never selects that branch, but the code is still structurally valid. Its classification is correct and only its natural use is absent.
- **L-008 generic data.** The r02 conflict scan found no code evidence. Its premises have not changed, so I reused it.

Residual questions are semantic only: actor names, the meaning of the $41/$42 flags, and sound-effect script jump targets. None of them has a credible prospect of changing the classification. Gameplay has already reached the bosses, the ending and the terminal screen, and now also a natural boss-door warp.

## Recommendation
Proceed to final acceptance: the editorial audit, which should apply the commentary corrections above, then the archive options. No further disassembly, commentary or redirect cycle is needed. No blockers.
