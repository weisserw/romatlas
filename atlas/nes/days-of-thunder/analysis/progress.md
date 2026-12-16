# Disassembly progress

## Coordinator state (goal.md orchestration)

- Round: 5 (terminal)
- Current phase: TERMINAL HANDOFF reached 2026-12-02 — whole-ROM classification contract met (100.00%, 0 unknown, final editorial audit passed, byte-identical). Archive-ready; archive-options.json written (15 handoff documents selected; 20 superseded analysis/round-N/commentary/*.md snapshots omitted from archive only). No archive/cleanup/publish performed.
- ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).
- Residuals (not gaps): lone RTS bytes 7:$B912 and 12:$A253 classified Code at Static conf 0.5 (pad vs dead code non-discriminable); semantic uncertainties in commentary/uncertainties.md; S-012 natural unpatched race finish deferred.
- Coordinator rejection-review check: inspected round-3 review (decisive artifacts r3-a1 coverage.json/rlechain extent proof, flowcheck.py 0 flow conflicts, r2-a1 watch_b912.json) and round-4 reuse; counterexample scope covers all data banks tiled by consumer formats and all code flow; competing interpretation (lone RTS $B912/$A253 = pad vs dead code) is non-discriminable and recorded at conf 0.5. Accepted as sound; no corrected inference/test identified.
- Input checkpoint: pass-005 (ROM classification 100.00%; 0 unknown)
- Disk note: ~1.8 GB free at start (94% used) — keep scratch bounded.

### Phase log
| Round | Phase | Status | Input ckpt | Output ckpt | Verification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | completed (ROM incomplete, 99.25%) | — (baseline created) | pass-001 | byte_identical=true | consumed none; produced L-001..L-007 | analysis/handoffs/round-1-disassembly.md |
| 1 | commentary (part 1) | gate NOT met: 254 bare `@skip` branch labels + mechanically generated, sometimes misleading branch names (e.g. @skip_set_music_request2/3) | pass-001 | pass-001 (map unchanged) | byte_identical=true, reading copy refreshed | none | analysis/handoffs/round-1-commentary.md |
| 1 | commentary (part 2, resume) | completed — gate met (0 bare @skip, 756 branch labels named, 139 branch comments) | pass-001 | pass-001 (map unchanged) | commentary verify byte_identical=true; reading copy refreshed | none | analysis/handoffs/round-1-commentary.md (Resume part 2) |
| 1 | redirect (attempt r1-a1) | completed — non-terminal; ready proposals for 2961/2962 unknown B | pass-001 | pass-001 (no map change) | n/a (investigation) | consumed L-001..L-006; produced L-008, L-009(blocked); L-007 deferred | analysis/handoffs/round-1-redirect.md |
| 2 | disassembly | completed (ROM incomplete, 100.00% rounded; 1 B unknown) | pass-001 | pass-002 | byte_identical=true | consumed L-001,L-002,L-003,L-004,L-005,L-008 (verified), L-009 (blocked); produced none | analysis/handoffs/round-2-disassembly.md |


## Round 1 — disassembly pass (2026-12-01) — COMPLETED (pass incomplete w.r.t. whole-ROM contract)

ROM classification: 99.25% (390270 / 393232 bytes classified; 2962 bytes unknown).

- Game: Days of Thunder (NES, USA; Mindscape/Beam Software 1990). MMC3 always in PRG mode 1
  (every $8000 select value written has bit 6 set): bank 14 fixed at $8000, bank 15 at $E000,
  module banks execute at $A000 (R7) via far-call $8000 (A=bank, X/Y=target) / $802C.
- Input checkpoint: none (fresh). Baseline: maps/baseline.json + generated/baseline verified
  byte-identical (run.py baseline). Output checkpoint: **pass-001** (maps/pass-001.json,
  generated/pass-001, analysis/pass-001-verification.json: ok=true, byte_identical=true,
  map sha256 605116459eb3c5c9...). analysis/state.json saved; maps/current.json exported and validated.
- Regions: 738 (Code 434 [238 Observed, 196 Static], Data 258 [65 Observed, 193 Static], Image 32, Padding 14).
- Classified bytes by kind: Code 27,305; Data 99,129 (incl. 16-byte header, 6-byte vectors); Padding 1,692; Image (CHR) 262,144.
- Execution coverage (separate metric): 9,778 unique observed instruction starts (analysis/evidence/round1/observed.json).

| Area | Size | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 |
| PRG00 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG01 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG02 | 8192 | 1903 | 6213 | 76 | 0 | 0 |
| PRG03 | 8192 | 0 | 8082 | 110 | 0 | 0 |
| PRG04 | 8192 | 0 | 8148 | 44 | 0 | 0 |
| PRG05 | 8192 | 0 | 8077 | 115 | 0 | 0 |
| PRG06 | 8192 | 0 | 8092 | 100 | 0 | 0 |
| PRG07 | 8192 | 2995 | 2635 | 44 | 0 | 2518 |
| PRG08 | 8192 | 0 | 8076 | 116 | 0 | 0 |
| PRG09 | 8192 | 0 | 8172 | 20 | 0 | 0 |
| PRG10 | 8192 | 2247 | 5503 | 20 | 0 | 422 |
| PRG11 | 8192 | 0 | 7876 | 316 | 0 | 0 |
| PRG12 | 8192 | 1607 | 6482 | 99 | 0 | 4 |
| PRG13 | 8192 | 5407 | 2549 | 236 | 0 | 0 |
| PRG14 | 8192 | 7137 | 998 | 57 | 0 | 0 |
| PRG15 | 8192 | 6009 | 1826 | 339 | 0 | 18 |
| CHR | 262144 | 0 | 0 | 0 | 262144 | 0 |

- Evidence/methods: traced gameplay (scenarios S-001..S-009 in analysis/scenarios.json, incl.
  artificial RAM-patched race end, pit entry and final-race ending); offline recursive descent
  (tools/static.py) from observed starts, reset vector, far-call/handler-install immediates and two
  JMP-indirect dispatch tables; exact gap tiling and conservative carving for unreached routines;
  data from code operand references + observed CPU data reads (analysis/evidence/round1/reads.json)
  + absence of JSRs to known routine entries; whole-bank Data for never-executed banks 0,1,3-6,8,9,11
  (no code idioms; 4/9/11 observed as data reads; 0/1/3/5/6/8 Static, confidence 0.75).
  All regions validated by the toolkit decoder (map.load/map.validate) and the checkpoint rebuild.
- Lead outcomes: no input leads (fresh). Produced L-001..L-007 (analysis/leads.json).
- Unknown residuals: bank 7 pit-stop module gaps (2518), bank 10 (422), bank 15 $F3A9 (18), bank 12 $A402 (4).
- Toolkit: 3 findings (1 confirmed bug TI-001 input params, 2 missing features TI-002 JSR-stopping
  discovery, TI-003 trace cost) — see analysis/toolkit-issues.md. None blocking.
- Handoff: analysis/handoffs/round-1-disassembly.md.

## Round 1 — commentary pass (2026-12-01) — COMPLETE (current-source readability)

- Input checkpoint pass-001 (maps/current.json unchanged); commentary prepared fresh under commentary/.
- Source built from commentary/before + commentary/notes.txt by tools/cmt.py (labels/symbols/comments only).
- Coverage: 402 routines named with summaries; all 723 used RAM addresses symbolic (globals + per-module
  aliases); 189 data tables labelled; hardware/MMC3/button constants; 15 unknown gaps and all PRG banks
  annotated; review.json 753/753 entries reviewed, 592 units (editorial_audit pending).
- Verification: commentary.py verify byte_identical=true (commentary/verification.json); reading copy refreshed.
- New structural evidence for redirect: banks 0/1 = 4-bit PCM speech (PlayScenePcm); bank 7/10 gap code
  entries from handler/script tables and IRQ stage pointers (see handoff).
- Toolkit: no toolkit issues found this phase.
- Handoff: analysis/handoffs/round-1-commentary.md.

## Round 1 — commentary resume part 2 (2026-12-01) — COMPLETE
- Addressed coordinator rejection: 756 branch/loop labels renamed via notes.txt `lbl` (0 bare `@skip`
  left; numbered/misleading auto labels replaced), 139 in-body comments covering all 85 header-only routines with 4+ branches.
- Rebuilt; commentary.py verify byte_identical=true; reading copy refreshed; review.json sources refreshed.
- Details: analysis/handoffs/round-1-commentary.md ("Resume part 2").

## Round 1 — redirect (attempt r1-a1, 2026-12-01) — COMPLETE, proposals ready

- Input checkpoint pass-001 (unchanged; no map/source/state edits). Evidence: analysis/redirect/r1-a1/.
- Proposed: 2961 of 2962 unknown bytes (proposal.json) + 26 B Data->Code corrections in bank 7.
  - L-001 bank 7: Code 2337 B (crew-action handlers from PitObjectHandlers + helpers) / Data 180 B
    (pit palettes 2x32, pointer tables, 2 DMC descriptors, small tables). Static descent clean; ARTIFICIAL
    low-speed pit stop ($0222=1, $0201=$80) observed 561 starts in the gaps, all in proposed Code.
  - L-008 bank 7 corrections: $B339-$B33A and $BB0E-$BB25 are code (observed).
  - L-002 bank 10: Code 99 B / Data 323 B (secret IRQ stage, 9 secret-page palettes, AttractScript tail, steps).
  - L-003: 12:$A402 empty shape (4 B), 15:$F3A9 generic data (18 B).
  - Residual: 7:$B912 (1 B lone RTS) — L-009 blocked.
- L-004 evidence: banks 3/5/8 observed read during the Daytona race; L-005: 4 carved regions gain entries;
  L-006 verified (no byte change); L-007 still deferred.
- Gameplay: S-008 pit stop now visited (crew serviced car, race resumed).
- Recommendation: another disassembly + commentary cycle. Handoff: analysis/handoffs/round-1-redirect.md.

## Round 2 — disassembly pass (2026-12-01) — COMPLETED (pass incomplete w.r.t. whole-ROM contract)

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

- Rounded figure; exact 99.99975%. Remaining unknown: bank 7 $B912 (1 B, L-009 blocked). The ROM is
  NOT complete under the whole-ROM classification contract.
- Input checkpoint pass-001 (state restored via map.load analysis/state.json; all existing
  classifications preserved). Output checkpoint **pass-002**: maps/pass-002.json, generated/pass-002,
  analysis/pass-002-verification.json (ok=true, byte_identical=true, map sha256 5d84ecfc5587f579...).
  analysis/state.json saved; maps/current.json exported; map.validate ok (session + CLI).
- Regions: 806 (Code 490 [266 Observed, 224 Static], Data 270 [68 Observed, 202 Static], Image 32,
  Padding 14). Bytes: Code 29,767; Data 99,628; Padding 1,692; Image 262,144.

| Area | Size | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 |
| PRG00 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG01 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG02 | 8192 | 1903 | 6213 | 76 | 0 | 0 |
| PRG03 | 8192 | 0 | 8082 | 110 | 0 | 0 |
| PRG04 | 8192 | 0 | 8148 | 44 | 0 | 0 |
| PRG05 | 8192 | 0 | 8077 | 115 | 0 | 0 |
| PRG06 | 8192 | 0 | 8092 | 100 | 0 | 0 |
| PRG07 | 8192 | 5358 | 2789 | 44 | 0 | 1 |
| PRG08 | 8192 | 0 | 8076 | 116 | 0 | 0 |
| PRG09 | 8192 | 0 | 8172 | 20 | 0 | 0 |
| PRG10 | 8192 | 2346 | 5826 | 20 | 0 | 0 |
| PRG11 | 8192 | 0 | 7876 | 316 | 0 | 0 |
| PRG12 | 8192 | 1607 | 6486 | 99 | 0 | 0 |
| PRG13 | 8192 | 5407 | 2549 | 236 | 0 | 0 |
| PRG14 | 8192 | 7137 | 998 | 57 | 0 | 0 |
| PRG15 | 8192 | 6009 | 1844 | 339 | 0 | 0 |
| CHR | 262144 | 0 | 0 | 0 | 262144 | 0 |

- Lead outcomes: L-001 verified (bank 7: 2337 B Code incl. 573 starts Observed in the ARTIFICIAL
  pit scenario, 180 B Data); L-008 verified (boundary fixes $B339-$B33A, $BB0E-$BB25 -> Code; tables
  resized to $B33B-$B356 and $BB06-$BB0D); L-002 verified (bank 10: 99 B Code + 323 B Data, Static);
  L-003 verified (22 B Data); L-004 verified (Bank03/05/08_Data -> Observed data reads, no byte
  change); L-005 verified (caller notes for 7:$B7DF, 7:$BF37, 10:$B751, 10:$B82B); L-009 blocked
  (re-checked, no reference to $B912); L-007 deferred. Produced: none.
- Gameplay: S-010 later-track qualifying (3rd/6th/7th races) visited via artificial $028D patch;
  bank-sampled only; no new unknown-byte evidence (stopped as unproductive).
- Verification details/evidence: analysis/investigation.md (Round 2), analysis/evidence/round2/.
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md; TI-001..003 unchanged).
- Handoff: analysis/handoffs/round-2-disassembly.md.

## Round 2 — commentary (2026-12-01) — COMPLETED (current-source readability)

- Input checkpoint pass-002 (map changed from the pass-001 commentary baseline). Round-1 commentary
  preserved in analysis/round-1/commentary/ (+ analysis/round-1/tools/); fresh baseline prepared.
- Carried notes by physical identity; invalidated only consumed gap notes, stale prose and
  contradicted pit names; new labels/comments for bank 7 crew handlers (28 routines), bank 10
  (6 routines, 3 data), bank 12/15 pieces.
- Verification: commentary verify byte_identical=true; reading copy refreshed; review.json 807/807
  entries, 641 units reviewed; editorial audit pending (final acceptance).
- Remaining: 7:$B912 unknown (explained). Handoff: analysis/handoffs/round-2-commentary.md.

## Round 2 — redirect (attempt r2-a1, 2026-12-02) — COMPLETED, 1 ready proposal

- Input checkpoint pass-002 (393231/393232; 1 B unknown, 7:$B912). No map/source/state changes.
- L-009 reopened (corrected premise: $B913 is the auto-walk arm of PitStateCrewWalk via BEQ at $B8CA,
  not a new routine; exhaustive indexed-operand scan; runtime watch: only RTS dummy reads) ->
  ready proposal Code/Static 0.6 for physical 63778 (analysis/redirect/r2-a1/proposal.json).
- L-007 / S-011 time trial visited (artificial: $02B0=$0F, $02B5=$10 at race_over) incl. PASSED path;
  S-012 natural finish and S-013 trial-failure deferred (breadth only).
- Recommendation: new small cycle (disassembly review of L-009). Handoff analysis/handoffs/round-2-redirect.md.

## Round 3 — disassembly pass (2026-12-02) — COMPLETED

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- Input checkpoint pass-002 (state restored via map.load analysis/state.json; all 806 existing
  regions preserved). One region added (id 808). Output checkpoint **pass-003**: maps/pass-003.json,
  generated/pass-003, analysis/pass-003-verification.json (ok=true, byte_identical=true, map sha256
  fe8c2146dae1a3be...). analysis/state.json saved; maps/current.json exported (== state); map.validate ok;
  analysis.unknown total 0.
- L-009 ($B912, physical 63778, bank 7, prg_banks [14,7,-,15]): redirect r2-a1 proposal **accepted** as
  1-byte Code (redundant RTS), provenance **Static**, confidence **0.5** (lowered from 0.6), reachability
  none known, not observed executed. Reason and residual uncertainty: analysis/investigation.md (Round 3).
- Regions 807: Code 29,768 B; Data 99,628; Padding 1,692; Image 262,144.

| Area | Size | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 |
| PRG00 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG01 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG02 | 8192 | 1903 | 6213 | 76 | 0 | 0 |
| PRG03 | 8192 | 0 | 8082 | 110 | 0 | 0 |
| PRG04 | 8192 | 0 | 8148 | 44 | 0 | 0 |
| PRG05 | 8192 | 0 | 8077 | 115 | 0 | 0 |
| PRG06 | 8192 | 0 | 8092 | 100 | 0 | 0 |
| PRG07 | 8192 | 5359 | 2789 | 44 | 0 | 0 |
| PRG08 | 8192 | 0 | 8076 | 116 | 0 | 0 |
| PRG09 | 8192 | 0 | 8172 | 20 | 0 | 0 |
| PRG10 | 8192 | 2346 | 5826 | 20 | 0 | 0 |
| PRG11 | 8192 | 0 | 7876 | 316 | 0 | 0 |
| PRG12 | 8192 | 1607 | 6486 | 99 | 0 | 0 |
| PRG13 | 8192 | 5407 | 2549 | 236 | 0 | 0 |
| PRG14 | 8192 | 7137 | 998 | 57 | 0 | 0 |
| PRG15 | 8192 | 6009 | 1844 | 339 | 0 | 0 |
| CHR | 262144 | 0 | 0 | 0 | 262144 | 0 |

- Gameplay: no new play this pass. Scenarios had stopped yielding classification gains and no unknown
  bytes remain. Remaining items (S-012 natural finish, S-013 trial failure, bank-6 runtime sighting,
  caller-less helpers) concern breadth and reachability only.
- Classification is complete. Commentary still needs to update the $B912 note and the stale wording
  "next routine starts at $B913"; the editorial audit is still pending.
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md; TI-001..003 unchanged).
- Handoff: analysis/handoffs/round-3-disassembly.md.

## Round 3 — commentary pass (2026-12-02) — COMPLETED (current-source readability)

- Map changed (pass-002 -> pass-003). The full round-2 commentary is preserved in analysis/round-2/commentary/,
  with its tools in analysis/round-2/tools/. A fresh baseline was prepared and the notes were carried by
  physical identity.
- Only change: 7:$B912 (physical 63778). It is now `@unreachable_rts` in PitStateCrewWalk, commented as an
  unreachable duplicate RTS with low-confidence code classification (L-009). The stale unknown note and the
  "next routine starts at $B913" wording were removed. uncertainties.md is updated.
- Verification: commentary verify byte_identical=true; reading copy refreshed. review.json has 807/807 entries
  and 641/641 units reviewed. editorial_audit is pending (final acceptance).
- Handoff: analysis/handoffs/round-3-commentary.md.

## Round 3 — redirect pass r3-a1 (2026-12-02)

- Input pass-003, 100% classified (393232/393232). No map/source/state changes.
- Banks 0/1/6: the data claim is confirmed by whole-bank extent proofs (PCM tables tile banks 0/1; 17 referenced
  RLE screens + pad tile bank 6). Bank 6 and bank 1 were observed mapped and consumed (artificial race end).
  This corrects "bank 6 never mapped".
- Global flow check: 13,925 instructions, 0 conflicts. $B912 is unchanged. $A253 has a confidence/naming
  inconsistency.
- S-013 time-trial failure visited (telegram, then GAME OVER, then title). S-014 bank-6 sighting visited.
  S-012 is still deferred.
- Leads: L-010 and L-011 are ready, low priority, 0 bytes. Recommendation: final acceptance; the leads are
  optional refinements.
- Handoff: analysis/handoffs/round-3-redirect.md.

## Round 4 — disassembly pass (2026-12-02) — COMPLETED (refinement; whole-ROM classification complete)

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- Input checkpoint pass-003. analysis/state.json restored with map.load; all existing classifications kept.
- Output checkpoint: **pass-004**. Files: maps/pass-004.json, generated/pass-004 and
  analysis/pass-004-verification.json (ok=true, byte_identical=true, map sha256 7dbfa44fb240ca0c...).
  map.validate ok; state saved; maps/current.json exported.
- Regions: 824 (Code 491 [266 Observed, 225 Static], Data 287 [73 Observed, 214 Static], Image 32,
  Padding 14). The per-kind byte counts per bank are the same as pass-003. Only region granularity and
  metadata changed:

| Area | Size | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|---|
| header | 16 | 0 | 16 | 0 | 0 | 0 |
| PRG00 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG01 | 8192 | 0 | 8192 | 0 | 0 | 0 |
| PRG02 | 8192 | 1903 | 6213 | 76 | 0 | 0 |
| PRG03 | 8192 | 0 | 8082 | 110 | 0 | 0 |
| PRG04 | 8192 | 0 | 8148 | 44 | 0 | 0 |
| PRG05 | 8192 | 0 | 8077 | 115 | 0 | 0 |
| PRG06 | 8192 | 0 | 8092 | 100 | 0 | 0 |
| PRG07 | 8192 | 5359 | 2789 | 44 | 0 | 0 |
| PRG08 | 8192 | 0 | 8076 | 116 | 0 | 0 |
| PRG09 | 8192 | 0 | 8172 | 20 | 0 | 0 |
| PRG10 | 8192 | 2346 | 5826 | 20 | 0 | 0 |
| PRG11 | 8192 | 0 | 7876 | 316 | 0 | 0 |
| PRG12 | 8192 | 1607 | 6486 | 99 | 0 | 0 |
| PRG13 | 8192 | 5407 | 2549 | 236 | 0 | 0 |
| PRG14 | 8192 | 7137 | 998 | 57 | 0 | 0 |
| PRG15 | 8192 | 6009 | 1844 | 339 | 0 | 0 |
| CHR | 262144 | 0 | 0 | 0 | 262144 | 0 |

- **L-010 verified.**
  - Bank 6: Bank06_Data (old region 87) is split into 17 labelled Data regions (ids 809-825), conf 0.95.
    I re-checked the extents myself with a read-only decoder:
    - decoding from $0000 gives a contiguous chain of exactly 17 DecodeRleToPpu streams;
    - each stream decodes to 1024 B and the chain ends at $1F9C;
    - the bounds match proposal_L010.json, and the 100-byte $FF pad (region 88, kept) follows;
    - each stream start equals a consumer pointer (MapScreen tables, SceneParamA/B/C, the
      DrawCockpitScreens immediates, TrackMap tables).
    - Provenance: MapScreen6, SceneScreen3 and the three Cockpit streams are Observed. Every byte of
      them was CPU-read in the artificial race-end run (bank6_watch.json), and the evidence text says
      so. The other 12 streams are Static.
  - Banks 0/1: the old regions 2/3 are split into Bank00_PcmScene1, Bank01_PcmScene2 and
    Bank01_PcmScene3 (ids 826-828), Static, conf 0.95.
    - I re-read the PCM tables at bank 13 phys 111026: banks 0,1,1; pages 32,16,16; start pages
      $00,$00,$10. The samples tile both banks exactly.
    - Bank 1: runtime corroboration (mapped while PlayScenePcm ran) is noted.
    - Bank 0: not observed; the classification is static via the same consumer.
  - Data regions carry no execution views (the toolkit allows views only on code), so the $C000 window
    and prg_banks context are recorded in the evidence text.
- **L-011 verified.**
  - 12:$A253 (region 219): confidence 0.8 -> 0.5. The map label is now neutral, `IntroLoneRts`. Comment
    and evidence: "no reference found; reachability unknown", with the same residual as $B912.
  - 7:$B912 (region 808): the comment no longer says "statically unreachable". It now says "not a
    target of decoded control flow; reachability unknown".
  - Commentary must still rename `IntroNmiUnused` and fix the "never runs" wording at
    `@unreachable_rts` (commentary/notes.txt lines 837, 2381-2400).
- Gameplay: none this pass. The leads were static and no unknown bytes remain.
- Toolkit: no toolkit issues found this pass (analysis/toolkit-issues.md; TI-001..003 unchanged).
- Handoff: analysis/handoffs/round-4-disassembly.md.

## Round 4 — commentary pass (2026-12-02) — COMPLETED (current-source readability)

- Map changed (pass-003 -> pass-004). The full round-3 commentary is preserved in analysis/round-3/commentary/,
  with its tools in analysis/round-3/tools/ (diff-checked identical). A fresh baseline was prepared and the notes
  were carried by physical identity; rounds 1/2 untouched.
- Changed: bank 0/1 PCM clip notes (scenes 1-3), bank 6 header + 17 labelled screens, DrawCockpitScreens
  immediates symbolic, DrawRleScreenPair header corrected, SceneParamA/B/C -> SceneScreenBank/Hi/Lo,
  IntroNmiUnused -> IntroLoneRts and unreachable_rts -> duplicate_rts with neutral reachability wording.
- Verification: commentary verify byte_identical=true; reading copy refreshed. review.json 824/824 entries and
  658/658 units reviewed. editorial_audit pending (final acceptance).
- Note for a later disassembly pass: the bank 0/1 map wording says raw 8-bit PCM; the player code unpacks 4-bit
  nibbles (no byte impact).
- Handoff: analysis/handoffs/round-4-commentary.md.

## Round 4 — redirect pass (2026-12-02, attempt r4-a1) — COMPLETED

- Input: pass-004 (verified, 100% classified, 0 unknown). Map, source and state were not changed. Research is in
  analysis/redirect/r4-a1/.
- Confirmed from PlayScenePcm/PcmOutputLevel (bank 13) that the bank 0/1 samples are packed 4-bit, not 8-bit:
  two nibbles per byte, each indexing PcmLevels, with 4x interpolated DMC_RAW writes.
- Spot check of banks 0,1,6,7,10,12 (257 regions): kinds, extents and labels all match the commentary. Text
  inconsistencies found:
  - PCM 8-bit wording in regions 826-828;
  - "track-select" wording for MapScreen0-6 (809-815);
  - the stale SceneParamA/B/C symbol names in the evidence for 809-825;
  - the "statically unreachable/never fetched" evidence text for 808;
  - commentary PcmWaitLoop names the GaugeShapePtr alias.
- Lead: L-012 (ready, low, 0 B, text-only). The round-3 rejection review was reused because its premises are
  unchanged; no classification correction.
- Recommendation: a minimal L-012 disassembly+commentary cycle, then final acceptance (or fold it into the
  editorial audit).
- Handoff: analysis/handoffs/round-4-redirect.md.

## Round 5 — disassembly pass (2026-12-02) — COMPLETED (L-012 text-only corrections)

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- Input pass-004; output checkpoint **pass-005** (maps/pass-005.json, generated/pass-005,
  analysis/pass-005-verification.json): ok=true, byte_identical=true, map_sha256 6f341fba...b616.
- **L-012 verified and applied** (map.annotate by id; offset/length/kind/provenance/confidence/label/views
  unchanged; diff vs pass-004 state: only evidence/comment of regions 808-828 changed, 824 regions both sides).
  Each claim re-checked against commentary/source/game.asm first:
  - 826-828: PlayScenePcm @sample_loop ($B090) does lda (Ptr14),y; lsr x4; and #$0f -> PcmLevels; then
    lda (Ptr14),y; and #$0f -> PcmLevels; so the format is packed 4-bit, high nibble first. Evidence now says
    so; comments "packed 4-bit PCM speech sample, post-race scene 1/2/3".
  - 809-815: DrawTrackMapScreen (MapScreenLo/Hi/Bank) has exactly one caller, jsr at InitIntroScreen
    (bank 12); comments now "track intro map screen, TrackId N; drawn by DrawTrackMapScreen from
    InitIntroScreen, bank 12".
  - 809-825: SceneParamA/B/C and SceneParam[n] -> SceneScreenBank/Hi/Lo (current source symbols at 10717-10731).
  - 808: evidence "statically unreachable ...; never fetched as an opcode" -> "not a target of decoded control
    flow; not observed fetched as an opcode in the r2-a1 watch" (comment was already neutral).
- Left for commentary: PcmWaitLoop note GaugeShapePtr -> PcmRate; drop the obsolete bank-0 "8-bit" sentence
  and close its uncertainties.md item.
- Per-bank classified bytes (Code | Data | Padding | Image | Unknown):
  | CHR | 262144 | 0 | 0 | 0 | 262144 | 0 |
  | PRG00 | 8192 | 0 | 8192 | 0 | 0 | 0 |
  | PRG01 | 8192 | 0 | 8192 | 0 | 0 | 0 |
  | PRG02 | 8192 | 1903 | 6213 | 76 | 0 | 0 |
  | PRG03 | 8192 | 0 | 8082 | 110 | 0 | 0 |
  | PRG04 | 8192 | 0 | 8148 | 44 | 0 | 0 |
  | PRG05 | 8192 | 0 | 8077 | 115 | 0 | 0 |
  | PRG06 | 8192 | 0 | 8092 | 100 | 0 | 0 |
  | PRG07 | 8192 | 5359 | 2789 | 44 | 0 | 0 |
  | PRG08 | 8192 | 0 | 8076 | 116 | 0 | 0 |
  | PRG09 | 8192 | 0 | 8172 | 20 | 0 | 0 |
  | PRG10 | 8192 | 2346 | 5826 | 20 | 0 | 0 |
  | PRG11 | 8192 | 0 | 7876 | 316 | 0 | 0 |
  | PRG12 | 8192 | 1607 | 6486 | 99 | 0 | 0 |
  | PRG13 | 8192 | 5407 | 2549 | 236 | 0 | 0 |
  | PRG14 | 8192 | 7137 | 998 | 57 | 0 | 0 |
  | PRG15 | 8192 | 6009 | 1844 | 339 | 0 | 0 |
  | header | 16 | 0 | 16 | 0 | 0 | 0 |
- Gameplay: none (no unknown bytes; lead was static text). Toolkit: no toolkit issues found this pass
  (analysis/toolkit-issues.md; TI-001..003 unchanged).
- Handoff: analysis/handoffs/round-5-disassembly.md.

## Round 5 commentary (2026-12-02) - complete

- Map changed pass-004 -> pass-005 (text only). Round-4 commentary preserved in analysis/round-4/commentary/
  (+ analysis/round-4/tools/), diff-checked identical; fresh baseline prepared; notes carried by physical identity.
- L-012(e) done: PcmWaitLoop note names PcmRate; obsolete bank-0 8-bit sentence removed; uncertainties item closed.
- commentary.py verify byte_identical=true; reading copy refreshed; review 824/824 entries, 658/658 units
  reviewed; editorial_audit pending for final acceptance.
- Handoff: analysis/handoffs/round-5-commentary.md.

## Final acceptance (2026-12-02) - COMPLETE

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- Checkpoint pass-005 (map sha256 6f341fba...b616) unchanged; map validate ok (current/state/pass-005); fresh
  generate+verify byte_identical=true.
- Editorial audit done: findings F1-F10 fixed via notes.txt (names/comments only; 18 new data labels); review.json
  824/824 entries + 676 named units reviewed, editorial_audit reviewed; `commentary.py audit` ok, byte_identical=true.
- Residuals: lone RTS 7:$B912 / 12:$A253 (Static 0.5); semantic unknowns in commentary/uncertainties.md;
  S-012 (natural race finish) deferred.
- Handoff: analysis/handoffs/final-acceptance.md; audit record commentary/editorial-audit.md.
