# Disassembly progress

Baseline created 2026-12-02 (maps/baseline.json, generated/baseline, byte-identical). Round 1 disassembly produced checkpoint pass-001.

## Coordinator log

- Coordinator: goal.md orchestration (unattended). Phase workers launched sequentially via Agent tool.
- Disk note: ~1.8 GB free on / at start (94% used); workers must keep scratch bounded.

### Round 1
- Phase: disassembly (started 2026-12-02). Input checkpoint: none (fresh workspace).
- Phase: disassembly completed (round 1). Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json: ok, byte_identical true, map sha256 e5f45237875c3c57257920ef2ef0a92e122d83fd02706ff5caf9553dd8135705).
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).
- Per bank (classified / unknown): header 16/0 (Data); PRG bank 0 $C000-$DFFF 8192/0 (Code 7326 [Observed 4819, Static 2507], Data 796, Text 70); PRG bank 1 $E000-$FFFF 8192/0 (Code 3985 [Observed 2517, Static 1468], Data 1951, Padding 2256); CHR ROM 8192/0 (Image).
- Execution coverage (separate metric): 3679 instruction starts fetched in natural play (7336 code bytes); +40 starts only under artificial RAM patch.
- Evidence: static discovery from validated vectors with prg_banks [0,1,0,1]; natural traced scenario (analysis/round1/natural-inputs.json); data regions justified by consumers/boundaries (analysis/investigation.md).
- Leads produced: L1-wave-complete, L2-ppu-task-queue, L3-c00a-extent, L4-static-islands (analysis/leads.json). Consumed: none.
- Status: incomplete pending commentary/editorial gates (all bytes structurally classified; readable labels/commentary not yet written). Toolkit: 2 findings (analysis/toolkit-issues.md: TI-1 doc/param mismatch confirmed bug, TI-2 traced-step performance missing feature); no blockers.
- Handoff: analysis/handoffs/round-1-disassembly.md
- Coordinator note: round-1 disassembly worker briefly used /tmp/ra (belonging to an older, apparently stale session from Nov 20-25), overwriting its daemon.py/rpc.py/lib.py and removing its sock file, before switching to /tmp/ra-dbc6 (removed). Recorded for transparency; future workers must use a uniquely named scratch dir.
- Phase: commentary (round 1) started. Input checkpoint: pass-001.
- Phase: commentary (round 1) completed. Prepared commentary/ from pass-001; all 215 scaffold entries reviewed (447 units), source commentary/source/game.asm, reading copy commentary/reading-after.asm; commentary.py verify ok, byte_identical true. Editorial audit pending (final acceptance). Corrections: $3E = sound-$13 divider (lives are $54,x); slow timers $E0-$EF. No new toolkit issues. Handoff: analysis/handoffs/round-1-commentary.md
- Coordinator: commentary gate accepted (verification ok, byte_identical, reading copy refreshed). Phase: redirect (round 1) started; input checkpoint pass-001 + commentary handoff.
- Phase: redirect (round 1, attempt r1-a) completed. Input checkpoint pass-001; map/state/source unchanged, no new checkpoint. ROM classification 100.00% (24592/24592; 0 unknown).
  Main finding: round-1 scenarios had no controller input (toolkit TI-3: NES emulator.input needs {port, buttons[]}); "1P game" evidence was the attract demo. Real natural games (1P A, 2P B) fetched 4824 instruction starts, all at static starts; 50 Static regions (1086 bytes) fully fetched naturally, 21 partially. Artificial: wave complete/bonus screen, waves 2-5 (tier 3), stargate, bonus ship, special groups, game over. No ending in code.
  Leads: L1 verified, L2 closed, L3 verified, L4 closed; produced ready L5-real-game-provenance (disassembly: provenance/evidence correction) and L6-commentary-corrections. No classification change proposals. Handoff: analysis/handoffs/round-1-redirect.md; records analysis/redirect/r1-a/.
- Coordinator: redirect round 1 accepted. Ready leads L5-real-game-provenance, L6-commentary-corrections -> start round 2.

### Round 2
- Phase: disassembly (round 2) started. Input checkpoint pass-001; leads to consume: L5 (and any other ready leads in analysis/leads.json).
- Phase: disassembly (round 2) completed. Checkpoint: pass-002 (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json: ok, byte_identical true, map sha256 f660299080e4b722beb66e4cfb72db4601c43a0cc2bb75548cddfa201e6cfc7c). 256 regions (was 215; splits only).
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).
- Per bank (classified / unknown): header 16/0 (Data Static 16); PRG bank 0 $C000-$DFFF 8192/0 (Code 7326 [Observed 6859, Static 467], Data 796, Text 70); PRG bank 1 $E000-$FFFF 8192/0 (Code 3985 [Observed 3821, Static 164], Data 1951, Padding 2256); CHR ROM 8192/0 (Image 8192).
- Provenance change only (lead L5 verified): Observed code 7336 -> 10680 bytes from NATURAL real-game coverage (redirect A/B + new round-2 scenario C: aiming bot with controller input only, waves 1-6 completed naturally, deterministic traced replay of 15262 frames). 68 Static regions fully upgraded, 15 split at instruction boundaries; 98 round-1 evidence texts corrected (attract demo, TI-3). Artificial coverage kept as evidence notes only. Remaining Static code 631 bytes (analysis/round2/static-code-after-pass-002.txt).
- Leads: consumed L5 (verified); produced L7-natural-obj0540 (deferred, low). L6 left for commentary. Toolkit: no new issues (TI-1..TI-3 unchanged, analysis/toolkit-issues.md). Note: region splits change the generated source layout; commentary/ must be re-aligned to pass-002.
- Status: incomplete (structurally 100% classified; commentary/editorial gates pending). Handoff: analysis/handoffs/round-2-disassembly.md
- Coordinator: round-2 disassembly accepted (pass-002). Phase: commentary (round 2) started; input pass-002 + L6.
- Phase: commentary (round 2) completed. Map changed (pass-001 -> pass-002), so the whole round-1 commentary was preserved at analysis/round-1/commentary/ and a fresh baseline prepared from pass-002 (256 entries). Round-1 annotations re-applied by address (identical apart from split-region headers; byte-identical), review credit carried by physical range; all 256 entries reviewed, 523 units; 0 automatic branch labels left; sound effects and enemy movement helpers explained per routine; L6 applied (lead verified). Correction: song 0 is played (sound $10 = game-start tune; SF-5 said never loaded). commentary.py verify ok, byte_identical true; reading copy commentary/reading-after.asm refreshed. Editorial audit pending. No new toolkit issues. Handoff: analysis/handoffs/round-2-commentary.md
- Coordinator: round-2 commentary gate accepted (verify ok/byte_identical). Phase: redirect (round 2) started.
- Phase: redirect (round 2, attempt r2-a) completed. Input checkpoint pass-002; map/state/source unchanged, no new checkpoint. ROM classification 100.00% (24592/24592; 0 unknown).
  Findings (natural input-only runtime + static): song 0 loaded at game start (confirmed by trace); LanderPickup page rule resolved and matched 17/17 natural abductions; OBJ_09 = sprite attribute byte (palette/priority; DrawMetasprite comment wrong), OBJ_TILES big-endian; natural Obj0540 spawn found (scenario C to frame 7000 + passive play) -> SteerObj0540 body fetched naturally; natural menu Up and P2 game over fetch 4 more Static tails; Static-code reachability review (static-island-review.md); coarse data blocks need no change.
  Leads: L7-natural-obj0540 -> ready (102 B provenance), produced L8-natural-provenance-tails (ready, 31 B provenance) and L9-commentary-r2-corrections (ready). No structural proposals. Toolkit: TI-4 added (trace.query response shape, low impact). Handoff: analysis/handoffs/round-2-redirect.md; records analysis/redirect/r2-a/.
  Recommendation: one short cycle (disassembly L7+L8 -> pass-003; commentary L9; brief redirect), then final acceptance (editorial audit + byte-identical verification).
- Coordinator: round-2 redirect accepted (r2-a). Ready leads L7, L8 (provenance), L9 (commentary) -> round 3.

### Round 3
- Phase: disassembly (round 3) started. Input checkpoint pass-002; leads L7, L8.
- Phase: disassembly (round 3) completed. Checkpoint: pass-003 (maps/pass-003.json == maps/current.json == analysis/state.json, generated/pass-003, analysis/pass-003-verification.json: ok, byte_identical true, map sha256 66faeca33959fae69b289e496054fbe9c7a6beafcd174f063bc3817d18a9ab82). map.validate ok. 259 regions (was 256; region 104 split into 4).
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).
- Per bank (classified / unknown): header 16/0 (Data Static 16); PRG bank 0 $C000-$DFFF 8192/0 (Code 7326 [Observed 6990, Static 336], Data 796, Text 70); PRG bank 1 $E000-$FFFF 8192/0 (Code 3985 [Observed 3821, Static 164], Data 1951, Padding 2256); CHR ROM 8192/0 (Image 8192).
- Provenance change only (leads L7, L8 verified): 131 B Static -> Observed from NATURAL input-only routes, re-verified in round 3 by deterministic replay from power-on (RAM at frame 7000 identical to the r2-a snapshot; traced coverage identical to saved r2-a coverage; 0 fetches outside code). L7: regions 102, 247 and 104 ($D8AF-$D8BB, $D8BE-$D8C7) = 100 B; $D8BC-$D8BD (bottom Y wrap) and $D8C8-$D8CC stay Static (not fetched; r2-a recipe overstated L7 by 2 B). L8: regions 238, 225, 236, 76 = 31 B. Remaining Static code 500 B. Records: analysis/round3/.
- Leads: consumed L7, L8 (verified); none produced. L9 left for commentary. Toolkit: no new issues (TI-1..TI-4 unchanged, analysis/toolkit-issues.md).
- Status: incomplete (structurally 100% classified; commentary must re-align to pass-003 split of region 104 and apply L9; editorial audit pending). Handoff: analysis/handoffs/round-3-disassembly.md
- Coordinator: round-3 disassembly accepted (pass-003). Phase: commentary (round 3) started; input pass-003 + L9.
- Phase: commentary (round 3) completed. Map changed (pass-002 -> pass-003), so the whole round-2 commentary was preserved at analysis/round-2/commentary/ and a fresh baseline prepared from pass-003 (259 entries). Annotations re-applied by address (differences only in region headers and the region-104 split; byte-identical); review credit carried by physical range; 259 entries reviewed, 526 units. L9 applied (lead verified): OBJ_PALETTE/OBJ_FLIP/OBJ_TILES_HI/LO, DrawMetasprite header fixed, LanderPickup rule (3-6 px, off-screen 256-511 px page rule, carry quirk), song-0 trace, natural special spawns, Var_BC/$0100 no reader. Readability sweep added headers for 15 helpers, renamed IncrementField16 -> IncrementTargetX and stale ScannerWork/ScannerDelta -> BurstFrac/BurstDeltas. commentary.py verify ok, byte_identical true; reading copy refreshed. Editorial audit pending. No new toolkit issues. Handoff: analysis/handoffs/round-3-commentary.md
- Coordinator: round-3 commentary gate accepted. Phase: redirect (round 3) started.
- Phase: redirect (round 3, attempt r3-a) completed. Input pass-003 (sha256 66faeca3...ab82), unchanged; ROM unchanged; classification 100.00% (0 unknown). Resolved statically + natural read-only poll: MoveFiringEnemy low-byte sign test (VY only $0040/$FFC0, rule repels shooter from ship row) and mutant OBJ_TARGET_X (no reader; IncrementTargetX effect-free). Lead L10-commentary-r3-corrections ready (low, comment-only). No structural proposal. Compact rejection review in handoff. Recommendation: final acceptance (editorial audit with L10 folded in + byte-identical verification). Handoff: analysis/handoffs/round-3-redirect.md
- Coordinator: round-3 redirect accepted; rejection review inspected (sound: residual Static code is reachability-only, data blocks consumer-bounded, semantic residuals have no reader). Phase: final acceptance (editorial audit + L10 + verification) started on pass-003.

### Final acceptance
- Phase: final acceptance on pass-003 (map sha256 66faeca3...ab82, unchanged; ROM unchanged). L10 applied (MoveFiringEnemies rule: shooters repelled from the ship's row, low-byte sign exact; mutant OBJ_TARGET_X has no reader; MutantHoldFlag dead path annotated) and marked verified; uncertainties.md updated. Editorial audit recorded (commentary/review.json editorial_audit reviewed, 6 findings; commentary/editorial-audit.md).
- `commentary.py audit` PASSED: byte_identical true, 259 regions / 526 units reviewed, editorial_audit true (commentary/audit.json); reading copy refreshed. generated/pass-003 verify byte_identical true; map validate ok.
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown). Code provenance: Observed 10811 B, Static 500 B.
- Status: COMPLETE (all goal.md completion criteria met). Handoff: analysis/handoffs/final-acceptance.md

### Coordinator terminal handoff
- Workflow reached its terminal handoff: final acceptance passed on pass-003 (commentary/audit.json ok, byte_identical, 259/259 regions, 526 units reviewed, editorial audit recorded; map validate ok).
- ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown). Code execution provenance (separate): Observed 10811, Static-only 500 (reachability only).
- Archive selection: archive-options.json written after inspecting /root/romatlas/scripts/archive.py contract (FINAL set auto-included; documents = all phase handoffs, final-acceptance, cited redirect reviews, prior-round commentary progress/uncertainties; omitted = copied toolkit instruction files AGENTS/prompt/workflow.md under analysis/round-1|2/commentary). Every Markdown file under analysis/ and commentary/ (excluding before/source) is accounted for. No archive executed; no cleanup performed.
- Residual semantic uncertainties: commentary/uncertainties.md. Toolkit issues TI-1..TI-4: analysis/toolkit-issues.md.
