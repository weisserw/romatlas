# Round 1 — commentary handoff

Status: **COMPLETE** for current-source readability (whole-ROM classification is still
incomplete at 99.25%; final editorial audit is still pending).

- Input checkpoint: **pass-001** (maps/current.json == maps/pass-001.json; prepared fresh, no
  prior commentary existed).
- Commentary workspace: [commentary/](../../commentary/) (prepared with
  `/root/romatlas/scripts/commentary.py prepare`; frozen `before/`, `baseline.json`, `phase1-state.json`).
- Buildable source: [commentary/source/game.asm](../../commentary/source/game.asm), generated from
  [commentary/before/game.asm](../../commentary/before/game.asm) + [commentary/notes.txt](../../commentary/notes.txt)
  by [tools/cmt.py](../../tools/cmt.py) `build` (adds only labels, equal-valued symbols and comments).
  Edit notes.txt and rebuild; review records via [tools/cmt_review.py](../../tools/cmt_review.py).
- Verification: `commentary.py verify` → **byte_identical=true**
  ([commentary/verification.json](../../commentary/verification.json)); reading copy refreshed
  ([commentary/reading-after.asm](../../commentary/reading-after.asm)).
- Records: [commentary/progress.md](../../commentary/progress.md),
  [commentary/uncertainties.md](../../commentary/uncertainties.md),
  [commentary/review.json](../../commentary/review.json) (753/753 scaffold entries reviewed, 592 units;
  editorial_audit pending for final acceptance).

## Scope and readability assessment
- All classified code (434 regions, banks 2/7/10/12/13/14/15): 402 routine entries named with
  header summaries; 0 `sub_` placeholders. Entry points from far calls, NMI/IRQ stage pointers
  and dispatch tables are symbolic (`#<Name/#>Name`, `.word Name`).
- RAM: all 723 addresses used by code are symbolic (244 global names + 119 mode aliases for RAM
  reused by pit/title/intro/preview/results modules). Hardware, MMC3 (incl. bank-select values)
  and controller-button constants are symbolic. 0 raw absolute data operands remain.
- Data: 189 code-referenced tables labelled with format notes; every PRG bank has a role header;
  all 15 unknown gaps carry boundary/evidence/uncertainty notes.
- Branch labels: key ones hand-named; others derived from what the branch guards
  (`@skip_queue_message`, `@wait_vram_req_count`); 254 plain `@skip` remain on simple skips. (superseded: see Resume part 2)
- Assessment: readable for porting at routine level; deepest in-body commentary in GameMain,
  race loop/scenery/IRQ chain, collisions/steering, sound driver and pit loop. Simple routines
  rely on headers + symbols. Remaining polish (more in-body comments, `@skip` names) is editorial.

## Examples
- `GameMain` (bank 2 $B840): full series flow incl. sponsor time trial and demo loop.
- Race display: `RaceNmi` → `RaceIrqDashTop` → … → `RaceIrqBottom` raster chain (bank 15).
- `AdvanceScenery`/`RunSceneryScript`: cockpit-view scenery scripts with control codes.
- `InterpretAIScript` + `AIOpTable` (16 opcode handlers); `PlayScenePcm` (4-bit PCM to DMC_RAW).
- Secret code: `CheatInput` + `CheatCodeLetters` ("DAZE") → `SecretPagesMain` (bank 10).

## Structural questions / evidence for redirect (not acted on here)
1. **Banks 0/1 role established**: `PlayScenePcm` (13:$B068) maps bank 0 (32 pages) and bank 1
   (pages $00-$0F, $10-$1F) at $C000 as 4-bit PCM for post-race scenes 1-3 (tables $B1A2-$B1B4).
   Supports L-004 (raise confidence / specific type).
2. **Bank 7 gaps (L-001)**: `PitObjectHandlers` ($B339) words point to $B42E, $B43A, $B4AA, $B4FA,
   $B542, $B5E8, $B69A, $B6DA, $B752, $B7AD (gap $B414) and $B80E, $B8A2, $B8C6 (gap $B809) —
   static code entries; $A9EB gap = palettes (FadeIn source `$A9EB+8*PitVariant`); $B022 = DMC
   descriptor for `PlayDmcSample`; $BFB8 decodes as `ORA #0/PHA/LDA #$47` falling into write_mmc3.
3. **Bank 10 gaps (L-002)**: `SecretNmiStage` installs IRQ stage $ABC1 (code entry in gap $ABC1);
   `AttractScript` word list spans $B1EC-$B20F (0-terminated) and steps $B210, $B229, $B2A0,
   $B63B are code (B2A0 = `LDA #6/STA $EE` into flash_loop); $B81E = same helper as bank 7 $BFB8.
4. **L-003**: 12:$A402 is the empty sprite shape used by `ResetActorSlots` (data); 15:$F3A9 (18 B)
   still unresolved (outside ReadAccelerator's index range).
5. Bank 7 $B086/$B0C7: the `PitInitCrew` copy of `PitObjectInit` reads 71 bytes, the last 6 from
   the code of `PitDrawAllCrew` — consistent with current boundaries, no change needed.
6. Unknown-bank call: `RunPitStop` (14:$81E2) calls $A851/$AA2B, resolved here as bank 7 (its only
   caller chain is `PitStopMain`); could be recorded as a supported entry contract (L-006).

## Remaining gaps
- None in current-source readability. Unknown bytes (2962) remain unknown by design.
- Final editorial audit (`commentary.py audit`) deliberately not run (reserved for archive acceptance).

## Deferred work
- (Done in Resume part 2 for labels/comments.) Editorial polish: more descriptive names for plain `@skip` labels, in-body comments for
  long simple routines, resolve tentative names listed in uncertainties.md.
- When redirect/disassembly changes maps/current.json, preserve this commentary under
  analysis/round-1/ and carry notes.txt entries by physical range (notes are keyed by bank:CPU
  address; tools/cmt.py fails loudly on labels that no longer land in data/code).

## Toolkit
- No toolkit issues found in this phase (analysis/toolkit-issues.md unchanged).

## Resume part 2 (branch labels and in-body comments; checkpoint pass-001, maps unchanged)

Status: **COMPLETE** for the coordinator's naming/comment gaps (final editorial audit still deferred).

What changed (all in [commentary/notes.txt](../../commentary/notes.txt), two new sections at the end;
rebuilt with `tools/cmt.py build`, no other source edits):
- **756 branch/loop labels given explicit names** (`lbl` lines). All 254 bare `@skip`/`@skipN`
  labels are gone (0 remain); every numbered auto label (`@skip_set_music_request2/3`,
  `@skip_set_ptr14N`, `@skip_set_view_vram_addrN`, `@returnN`, `@loopN`, ...) was renamed by
  condition/purpose, e.g. sound driver `@seq_chain`/`@chain_not_music_ch0`/`@seq_jump`,
  `@hw_square1..@hw_noise`, `@write_sq1_lo/@write_sq2_lo/@write_tri_lo`; steering
  `@check_right`/`@no_steer_input`/`@hit_outside_wall`; RLE decoders `@literal_loop`/`@repeat_run`;
  the per-line `@line0_addr..@line10_addr` in UploadViewTop/Bottom.
- Misleading store-derived names fixed, e.g. `@wait` that was a copy loop (`PitInitCrew
  @copy_init_loop`, `ClearOamDash12 @clear_loop`), Reset's `@set_pause_flag_loop` → `@clear_ram_loop`,
  VramReq* `@add_vram_transfer_loop` (not a loop) → `@out_of_budget`, frame waits → `@wait_frame`,
  `@wait_10_frames`, delay loops → `@delay_loop`/`@delay_3`, module tails reached from the module
  main (`FormatTimeTrial_skip` etc.) → `message_end`, `scene_end`, `credits_end`.
- Kept: 80 single `@return` labels on RTS and ~50 descriptive store/wait names (`@wait_vram_req_count`,
  `@skip_set_chr_bank_r2`, `@write_ppudata_loop`, ...), which describe their branch correctly.
- **139 in-body block comments** added at meaningful branches/loops, covering all 85 routines (4+ branches) that had only a
  header (sound sequence commands, slide/vibrato, VRAM request ring, AI interpreter action byte,
  curve-range tests, palette fade states, RLE formats, word wrap, sort passes, pit crew logic, ...).
  Uncertain readings are worded tentatively ("apparently", "role tentative").
- review.json source line references refreshed with `tools/cmt_review.py` (753/753 entries,
  592 units reviewed; editorial_audit still pending).

Verification: `commentary.py verify` → **byte_identical=true** (fresh, after the final rebuild);
`commentary.py read` refreshed [commentary/reading-after.asm](../../commentary/reading-after.asm).

Readability assessment: every branch target now has a hand-reviewed or deliberately kept name;
routines with four or more branches all carry at least one in-body comment besides the header.
Remaining tentative meanings (e.g. PitAdjustObject3, PitBuildCarSprites loops, AttractScript gap
steps) are listed in commentary/uncertainties.md or marked tentative in source.

Remaining gaps: none in current-source readability. Unknown bytes remain unknown by design;
final editorial audit deliberately not run.
