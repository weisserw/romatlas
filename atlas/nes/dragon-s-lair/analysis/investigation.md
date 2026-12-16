# Investigation ledger

## Round 1 disassembly (2026-12-07)

### Platform contract (static, verified)
- iNES mapper 2 (UxROM), 8 x 16 KiB PRG, CHR-RAM, vertical mirroring. Fixed 16K bank 7
  at $C000-$FFFF (8K indices 14,15); switchable 16K bank n at $8000 (8K indices 2n,2n+1).
- Vectors (file 0x2000A): NMI $EB2B, RESET $D4D8, IRQ $F3BC (IRQ = lone RTI).
- Bank switching: `SetPrgBank` $C51A (sta $0696; tax; sta $FFF0,x; rts),
  `WritePrgBank` $C51D (no $0696 save), and an inline `lda #4; tax; sta $FFF0,x` in NMI ($F0EA).
  $FFF0-$FFF7 holds 00..07 (bus-conflict table). Callers restore with `pla; jmp $C51A`
  (e.g. `CallSoundBank3` $FDDB: bank 3, jsr $8009, restore).
- Observed bank use: bank 3 = sound driver (jump table $8000-$800E), bank 4 = level event
  scripts/handlers, bank 5 = level-4 code at $87AD/$880F plus data, bank 6 = $8000-$81E1
  code (incl. GOLD BONUS tally $808C), banks 0-2 no code observed.

### Method
1. Bounded traced scenarios (analysis/scenarios.json) -> observed coverage/contexts/edges
   harvested to traces/round-01/obs_final.json (11k+ executed opcode addresses).
2. Own bounded recursive traversal (traces/round-01/scripts/an.py; the toolkit's NES discovery
   stops at every JSR/indexed store, see toolkit-issues TK-003) from vectors, all observed
   roots with their observed bank, and level-event handler tables. Official opcodes only;
   stops at indirect jumps, BRK and unofficial opcodes; JSR continuation assumed (checked:
   every observed JSR except $DC04/$E060 callers returned to its continuation); fixed-bank
   calls into $8000-$BFFF resolved only from an immediate `lda #n; jsr $C51A` or an observed
   context; pushed-return idiom `lda #hi; pha; lda #lo; pha; jmp (ind)` adds hi:lo+1.
3. Level event tables: $FF3D/$FF45 (lo/hi, indexed by level $05F1) point to bank-4 lists of
   4-byte records [position word, handler word], final record position 0 (consumers bank4
   $8000 and $8064). Handlers added as static code roots (bank 4). Level 4 pointer is $0000.
4. Specific data: header, vectors, bank table, event pointer tables and lists, and every gap
   that starts at an indexed/absolute ROM data reference from code and is bounded by code.
5. Generic data heuristic: inside gaps, 32-byte grid windows where linear decode from each of
   the 3 alignments hits >=1 unofficial/BRK opcode and >=10% of slots are invalid, no static
   branch/jump/call target inside (unresolved-bank $8xxx targets conservatively applied to all
   banks), merged into runs; leading plausible routines (>=3 instructions ending rts/rti/jmp)
   and trailing plausible fall-through entries into following code stripped. Validated code
   in this ROM has 0 invalid slots at its true alignment, so these windows cannot be
   straight-line code. Meaning/consumers mostly not established (generic data).
6. All regions confirmed through map.annotate (toolkit decode validation of every code view).

### Result
See analysis/progress.md (Round 1 section) for counts. 757 regions: 650 code (432 Observed,
rest Static), 107 data.

### Remaining unknown (round 1): 4,414 bytes (after classifying $EAD6-$EAF3 as code)
- >=40-byte ranges: bank1 $A520(64); bank2 $9020(64) $91A0(64) $95E0(64) $9700(128);
  bank3 $8B61(384) $90A1(64) $9201(96); bank4 $815C(40) $A577(41) $AD41(64) $AFA1(224);
  bank5 $8240(352) $8989(224) $8E29(64) $8FE9(192) $90E9(96) $A749(96) $AD29(42) $B549(64)
  $BEE9(64) $BFC9(55); bank6 $8522(64) $ABC2(64) $B882(64) $BAE2(64).
- smaller residues (~1,612 bytes), incl. fixed bank $C156-$C15F, $D0DA-$D0F8
  (see lead L-002); $EAD6-$EAF3 resolved as Static code (L-001).
These are code-like windows (some alignment decodes without invalid opcodes) or residues
next to unresolved indirect dispatch; code vs data remains materially ambiguous without
consumer evidence. Leads: L-001..L-007 in analysis/leads.json.

### Uncertainties
- Generic data in banks 0-2/5/6 rests on the non-code content heuristic; if a consumer
  later shows an executable entry inside, revisit (no conflicting evidence found).
- Static code (not observed) relies on own traversal assumptions above; bank-4 handler code
  is static from table semantics, not from execution.
- Most level coverage comes from artificial warps (RAM/PC edits); natural reachability is
  claimed only for code executed in the natural boot/options/level-0/attract scenarios.

## Round 2 disassembly (2026-12-07) — checkpoint pass-002

### Verification of r01-a proposals (structural claims; reachability separate)
- Data: re-ran rle_walk, level_walk, music_walk, bg_walk, piece_walk, state_walk (read-only);
  each proposed window is owned by its consumer model as the handoff stated (L-011 701/704 + 3-byte
  record tail; L-019, L-020, L-023 windows 100%; L-022 walked windows 100%, attribute tables by
  $BA27+id*$100 reads). Consumer operands spot-checked in ROM: lda $898C,x/$8A2F,x/$8AD2,x/$8B75,x
  ($E9F9/$E9FE/$E96D/$E963); DrawScreenRect tables at $C42A-$C448; step-list loader pairs in bank 4.
- Code: decoded every code range with bank context. SndCmd table $83A1/$83A6 (5 entries, jmp ($07E1));
  NmiHookWriterLo/Hi entries on 7-byte boundaries; ScriptStepD matches ScriptStepB/C; L-015 handler
  ends $870A/$871D; DisableNmi/DeactivateAllActors complete routines. All Static; no caller claimed.
- Weaker items accepted as structure with reduced confidence (see progress.md); rationale: content is
  visibly non-code (3-byte records with $FF terminators, $C0 runs, row masks) or sits between
  established data/vectors with no executable context. $848B-$8491 accepted as code because its
  operands are the sound driver's own channel index ($04) and timer array ($078B) and it falls exactly
  into AdvanceSeqPtr; entry remains unresolved. Revisit if any consumer contradicts.
- Observed upgrade: R01A-S1 new_coverage offsets (1,072) all fell on instruction starts of Static
  code regions; those instructions are now Observed (artificial scenario).

### Runtime
- R02-S1: L5 checkpoint-2 warp with two input patterns; Dirk dies near X $61; event position
  $06BA/$06BB stays $0200. Boss not reached (L-025, redirect: position/scroll contract).

### Remaining
- Unknown bytes: none. Open questions are semantic/reachability only: natural entry of the unreferenced
  Static routines (L-008 prefix, L-010, L-013, L-015), owner states/pieces for the generic sub-blocks,
  level-5 boss/NmiBank4Hook observation, level-2 completion, 2-player mode (L-006 deferred).

## Round 2 redirect r02-a (2026-12-07) — input commentary-003 (map pass-002), 0 unknown bytes
Records: analysis/redirect/r02-a/README.md; handoff analysis/handoffs/round-02-redirect.md.
- Reduced-confidence items (bank 3 $848B-$8491 code; bank 4 $83D7, $8F87-$8F88; bank 5 $8989-$898B,
  $B669-$B688, $B6C9-$B6E8, $BFC9-$BFFF; bank 6 $B7C2-$B7E1, $B962-$B981, $BFE2-$BFFF; $FFF8-$FFF9):
  operand scan of every Code region (weak_refs.out) finds no reference reaching them (indexed bases
  $8F1B-$8F27 capped at index 3, $FF3D/$FF45 by CurLevel, $FFF0 by bank 0-7); no instruction fetch in any
  data byte across all r02-a runs (0 non-code fetches). No contradiction, no new owner -> unchanged.
- Sound command $64: used by all channels of songs 1-7 as loop goto; executed naturally (L-026).
- $0547: write-only in natural level-0 window and static scan; reader still unknown (commentary wording only).
- TileHitCounters: level-0 drawbridge plank counters observed decrementing to 0 (natural); comment error
  found in Hit_Class28 table note (+6 applies to level 0) (L-027).
- Bank-6 default for fixed-bank tables: observed for frame/hitbox tables (artificial windows); palette
  table $8798, $BE93, $81E2/$81EA reads not caught in the bounded windows (still static).
- L-025: DirkDying god-mode contract; level-5 boss, NmiBank4Hook, level-5 completion -> ending and level-2
  completion reached (artificial). 448 Static opcode offsets newly fetched (new_coverage_r02a.json).
- Unreferenced Static routines (SndSetTimerAdvance, ScriptStepD, Lvl2Event_Unlisted86F8/870B, DisableNmi,
  DeactivateAllActors): word/lo-hi/push-return scans give only coincidental matches; not fetched in any run.
  Natural entry remains unknown; structural code claims unchanged.

## Round 3 disassembly pass-003 (2026-12-07) — provenance only, 0 unknown bytes
Records: traces/round-03/ (scripts, replay outputs, replay_compare.out, changed_regions.tsv); handoff
analysis/handoffs/round-03-disassembly.md.
- L-025: four artificial r02-a routes replayed deterministically (coverage identical to the recorded runs; boss-room
  snapshot byte-identical). 448 opcode offsets = instruction starts of 36 Static code regions -> Observed (987 B,
  evidence states ARTIFICIAL $070C god-mode/boss-flag/kill-count patches; not natural reachability). Static remainders
  kept with prior evidence/confidence: e.g. bank 4 $8408+678/$86B4+65, $87C8+204, $A038+316/$A17A/$A192, fixed
  $CFFF, $D3B4, $F10C, $F5FA, $FA15+50/$FA4C, $EAD6+12.
- L-026: natural level-0 music-loop replay reproduced; SndCmd64_GotoPattern $8472-$848A Observed (natural).
  $848B-$8491 still unreferenced/unfetched (Static 0.6).
- Open (unchanged): natural entry of unreferenced Static routines (SndSetTimerAdvance, ScriptStepD,
  Lvl2Event_Unlisted86F8/870B, DisableNmi, DeactivateAllActors); natural boss defeat; level-3 boss (deferred);
  $0547 reader; owners of reduced-confidence data windows. L-027 commentary corrections pending.

## Round 3 redirect r03-a (2026-12-07) — input commentary-004 (map pass-003), 0 unknown bytes
Records: analysis/redirect/r03-a/ (README.md); handoff analysis/handoffs/round-03-redirect.md.
- Bank 5 $8869-$898B: consumer walk gives ScoreDigitColumns 15 B, Hit28SpotsLevel0 2 rec + $FFFF, Hit28SpotsOther
  64 rec + $FFFF at $898A; map boundary at $8989 splits record 63; $8878/$8886 unreferenced spot-format records -> L-028.
- StepList_8742: all ScriptPtr*/EventActorPtrs writers enumerated, no loader; format claim from self-loop pointer. Stopped.
- Bank-6 links $81E2/$81EA, $BE93, $8798 observed NATURALLY (R03A-S1) -> L-029.
- Level-3 boss visited (artificial R03A-S2); L1/L2 openings (R03A-S3/S4); 1644 Static opcode offsets, 0 non-code -> L-031.
- 29 Data regions with stale "consumer not established" map evidence -> L-030.
- Open: natural entry of unreferenced Static routines; level-3 exit after forced defeat; 2-player alternation (deferred).

## Round 4 disassembly pass-004 (2026-12-07) — narrow map pass, 0 unknown bytes
Records: traces/round-04/ (scripts/apply_pass004.py, god_run.py replay copy, replay_compare.out, changed_regions.tsv,
stale_consumers.out, stale_comments.out, counts.out); handoff analysis/handoffs/round-04-disassembly.md.
- L-028: bank-5 $8869-$898B re-split at consumer-proven boundaries (ScoreDigitColumns / Hit28SpotsLevel0 /
  Hit28SpotsOther incl. $FFFF sentinel at $898A); $8878 and $8886 kept as generic unreferenced spot-format records
  (no reader found; not claimed unused). Old misaligned 3-byte region removed.
- L-029: natural bank-6 reads recorded in the map evidence of the LevelDescPtr, PalettePtrTable and LevelMusicTable regions.
- L-030: 28 Data regions' evidence refreshed from documented consumers (history retained).
- L-031: r03-a god-mode routes deterministic on replay; 3408 bytes Static->Observed (artificial provenance only).
- Open (unchanged): natural entry of unreferenced Static routines (SndSetTimerAdvance, ScriptStepD,
  Lvl2Event_Unlisted86F8/870B, DisableNmi, DeactivateAllActors); StepList_8742 loader; level-3 exit after forced
  boss defeat; 2-player alternation (deferred); owners of reduced-confidence data windows.

## Round 4 redirect r04-a (2026-12-07) — input commentary-005 (map pass-004), 0 unknown bytes
Records: analysis/redirect/r04-a/ (README.md); handoff analysis/handoffs/round-04-redirect.md.
- Bank 6 $825F-$840F (433 B, "no consumer"): resolved. 292 B are 2x2 tile quads pointed to by the bank-5 item
  records (+3/+4 reveal, +5/+6 collected; DrawItemTiles after MapBank6) in per-level slot tables (L1/L2/L3 reveal +
  collect, L5 collect, blank $840C); 30 B ($82B5-$82C4, $82CB-$82D8) are level-1 NMI strip rows (Lvl1StripFrames),
  read in bank 6 (artificial L1 watch). Residual: unreferenced slots (format-consistent), strip prefixes
  $82AF-$82B4/$82C5-$82CA, $8401-$8403. Region 2546 evidence "the lists they point to" is wrong -> L-032.
- Natural bank-6 "reads" at $8400-$840F are page-cross dummy reads (CopyXToPpu from $84E4) -> TK-006.
- Bank 5 $8878/$8886: L-028 premise corrected (PairFound subtracts 4; entries [VRAM, X limit] from base-2);
  $887A/$887B read naturally -> L-033. Only $8878-$8879 and $8886-$8887 remain without a reader.
- Sampled map-evidence/source consistency: CollectItem record-layout doc wrong; Lvl1StripFrames evidence stale;
  strip bank "not traced" now traced; stale map label Bank6_Entry8029 -> L-034.
- Open (unchanged): natural entry of unreferenced Static routines; StepList_8742 loader; level-3 exit after forced
  boss defeat; 2-player alternation (deferred).

## Round 5 disassembly pass-005 (2026-12-07) — narrow map pass, 0 unknown bytes
Records: traces/round-05/ (scripts/apply_pass005.py, apply_pass005.out, changed_regions.tsv, counts.out,
leads.before.json); handoff analysis/handoffs/round-05-disassembly.md.
- L-032 (verified, applied): bank-6 region 2546 split into 16. Descriptor part $81E2-$825E keeps its role; the wrong
  "lists they point to" wording is corrected. $825F-$840F: ItemReveal/CollectTiles L1/L2/L3 + ItemCollectTilesL5
  (2x2 tile quads, DrawItemTiles after MapBank6, all 73 item pointers inside), Lvl1StripRowsA/B (NMI strip rows;
  read seen only in the artificial L1 watch), generic no-known-reader residue $82AF-$82B4, $82C5-$82CA, $82FD-$8304,
  $8391-$8398, $83FD-$8403 (not claimed unused). $8410-$84C1 = hub rows + PpuRowData start.
- L-033 (verified, applied): Hit28SpotsLevel0 $887A-$8885, Hit28SpotsOther $8888-$898B; $8878-$8879 / $8886-$8887
  generic (no reader).
- L-034 (map part applied): region 2437 split (Lvl1StripFrames / 2 B / strip scripts A,B / step lists); label
  LevelIntroScreen. Commentary text fixes remain.
- Open (unchanged): natural entry of unreferenced Static routines; StepList_8742 loader; level-3 exit after forced
  boss defeat; 2-player alternation (deferred).

## Round 5 redirect r05-a (2026-12-07) — input commentary-006 (map pass-005), 0 unknown bytes
Records: analysis/redirect/r05-a/ (README.md); handoff analysis/handoffs/round-05-redirect.md.
- Level-5 map list end $A245-$A246: the scan reaches it whenever CameraX > 624 (index >= 18 + 32-record window;
  l5_scan_model.out). $A245-$A24B is tested as a record with X $81FF (never matches); misaligned level-6 bytes follow
  until the count or the zero at $A27D; also stops the pointer walk. Artificial boss-room watch with collision active:
  1271 reads, PCs in FindHitRecord (rw_l5boss.json, attr_l5boss.json). God-mode routes do not exercise the scan.
  Doc fix -> L-035.
- Map evidence sample: 25 regions keep superseded "not established" phrases while the source documents them -> L-035.
- 2-player alternation visited naturally (SELECT on options; cursor starts on PLAYERS): Static regions 2786/2842/
  2844/2846 fetched -> L-036. Hub exit attempt (artificial) blocked on the lift contract (deferred).
- Terminal rejection review recorded in the handoff. Open (unchanged, no structural dependency): natural entry of
  unreferenced Static routines; StepList_8742 loader; hub exits / level-3 exit after forced defeat.

## Round 6 disassembly pass-006 (2026-12-07) — narrow text/provenance pass, 0 unknown bytes
Records: traces/round-06/ (scripts/apply_pass006.py, two_player.py, dump_l035.py, label_bytes.py, music_check.py, counts.py;
outputs *.out, two_player_{main,music}.json, changed_regions.tsv, leads/scenarios.before.json); handoff
analysis/handoffs/round-06-disassembly.md.
- L-035 (verified, applied): evidence of regions 2315-2321 (music songs/patterns; labels equal SongPtrLo/Hi and PatternPtrLo/Hi
  entries), 2333 (Sfx11-14, SfxPtrTable entries), 2516-2518 (BgAnim lists, CreateBgObject/StepBgObject), 2308, 2427, 2451,
  2642, 2824, 2830, 2839, 2857, 2860, 2864, 2893, 2933, 2976, 2982, 3038 (layouts re-read from ROM; credit/ending/demo/anim
  extents fixed by loop bounds) now cites the documented consumer/layout. New precise notes: LiftSounds entries 3/4 share bytes
  with the level-2 lift step list loaded at $F51E; HubExitLo/Hi entries 4-7 point at $F5B3 (outside the table, code follows);
  region 3038 tail $FEC9-$FF3C is the start of the fixed-bank checkpoint/CHR-block lists. Region 2521 cites the $A245
  never-matching record finding.
- L-036 (verified, applied): natural observed execution in 2786 ($D631-$D641), 2842 ($DC8E-$DC97, $DCA5-$DCC2), 2844, 2846;
  $D642-$D649 and $DC98-$DCA4 remain Static.
- Open (unchanged, no structural dependency): natural entry of unreferenced Static routines; StepList_8742 loader; hub exits /
  level-3 exit after forced defeat; artificial-only hub hits 2564/2873/2880 (not applied, optional).

## Round 6 redirect r06-a (2026-12-07) — input commentary-007 (map pass-006), 0 unknown bytes
Records: analysis/redirect/r06-a/ (README.md, static read-only scripts/outputs); handoff analysis/handoffs/round-06-redirect.md.
- Round-6 record formats vs map bounds: consistent. Checkpoint lists $FEC9-$FF3C (9-byte records, $FFFF ends; last byte =
  region 3038 end); ChrBlockListL0-L7 $FF4D-$FF61; 57-root single-$FF state walk (260 states/157 lists, 6685 B) wholly in
  Data regions.
- Stale map text: 3123-3127 "$FF + pointer terminators" (r01-a walk itself used single $FF). 0.7-confidence windows: $B962-$B981
  (3129) owned by level-2 anim lists rooted at SpawnRandomEnemy_10_13 operands; $B7C2-$B7E1 (3128) inside list $B781-$B7F3 of
  unrooted state records $B07B/$B081 (in the ActorState_B075 block). Unrooted: $B35D/$B36B/$B379 states, $B625 tail. -> L-037
  (annotation/editorial, 0 classification bytes).

## Round 7 disassembly pass-007 (2026-12-07) — annotation-only pass (L-037 map part), 0 unknown bytes
Records: traces/round-07/ (scripts/apply_pass007.py, apply_pass007.out, diff_check.out, counts.out, leads.before.json);
handoff analysis/handoffs/round-07-disassembly.md.
- Verified: r06-a graph_bounds_check/window_owners/b07b_states re-run, outputs identical; StepAnimation on $FF sets
  AnimFinished and returns without reading a pointer; ROM bytes $B075-$B086 = ActorState_B075 + records $B07B/$B081, $B7F3 = $FF.
- Applied (evidence/confidence only, old text kept as "Previously:"): 3123-3127 single-$FF lists, 57-root walk; 3129 ($B962)
  owner = ActorAnim_B95E/B971 of level-2 enemy states rooted at SpawnRandomEnemy_10_13 ldx/ldy immediates, confidence 0.7->0.9;
  3128 ($B7C2) owner = list $B781-$B7F3 of unrooted state records $B07B/$B081, confidence 0.7->0.8 (no live reference).
- No boundary/kind/provenance change (diff_check.out: only those 7 regions, evidence/confidence fields). Commentary part of L-037 open.
