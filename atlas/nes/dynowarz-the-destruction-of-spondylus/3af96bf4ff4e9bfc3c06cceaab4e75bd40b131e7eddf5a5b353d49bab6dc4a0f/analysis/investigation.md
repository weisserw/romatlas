# Investigation ledger

## Round 1 disassembly (2026-12-08, checkpoint pass-001)

### Method
- Static: local bank-aware recursive descent (tools/sdis.py, tools/build.py, tools/final.py)
  because toolkit discovery stops at every JSR on MMC1 (TK-002). Contexts: fixed 16K bank 7
  ($C000-$FFFF, 8K banks 14/15) always resolvable; code in 16K bank k resolves $8000-$BFFF
  targets in bank k; fixed-bank code resolves a $8000-$BFFF call only after a literal
  `lda #n / jsr $C85D` (SetPrgBank: writes MMC1 PRG register via `inc $FFFF` + 5 serial
  writes at $C8B3). Runs containing invalid/BRK opcodes are rejected as a whole.
  Roots: vectors ($C05B reset, $C982 NMI, $C981 IRQ), bank thunk tables at $8000 of 16K banks
  0-4, fixed thunk table $C000-$C05A, all observed instruction starts, scene handler targets
  $E9E2/$E9EA/$E9F8, and targets of inline jump tables after `JSR $A31C`.
- JSR $A31C (16K banks 4/5) is a non-returning dispatcher (pla/pla return address, index by
  A*2, jmp ($001F)). 31 inline tables were bounded by the first following classified code
  byte; in 30 of them that byte is exactly the first entry's target (the 34-entry object
  table at $80C4 ends at its second entry's target $8108).
- Observed: 7564 unique ROM instruction starts from S-001..S-006 (analysis/scenarios.json),
  all included in the static result; 0 overlaps, 0 rejected runs in the final traversal.
- Data: gaps between code classified as generic data when code reads them through an
  absolute/indexed operand at the gap start and no clean code path exists (tools/classify.py,
  tools/plan_data.py), or when there is no reference but invalid/BRK decode points and no
  control transfer. Large regions (level/metatile/sprite/music data) classified as generic data
  after checking for clean-decode islands >= 10 instructions (all were repeated-byte or
  pointer patterns). Specific tables labelled: SceneRecordPtrs $FCE8, SceneRecords $FD22,
  SceneHandlerPtrs $E9A8, CpuVectors, INesHeader. CHR ROM = Image. $FF tails = Padding.

### Findings
- Banks: 16K bank 0/1 = per-stage-group engine + data (both start with JSR thunks to $81E6,
  $8402/$8409, $8321/$8328); 16K bank 2 = sound engine (JMP table $8000-$8011) + music data;
  16K bank 3 = title/menus/password/ending (JSR thunks $8000-$8017); 16K bank 4 = object
  engine (JSR $A31C dispatch tables); 16K banks 5/6 = data (sprite/metasprite pointer tables,
  map/metatile data); 16K bank 7 fixed.
- 8K banks 3 and 5 are byte-identical; bank 7 shares $A537-$BFFF with them; bank 11 is a
  near-copy of bank 9 (differences only at $A000-$A1D8 and $B293). See L-002, L-003.
- $E56D/$E57D contain $DA/$FA (65C02 PHX/PLX) executing as NMOS NOPs (L-006).
- RAM $84 = scene index (1..29), $B6 = scene exit code (1 game over, 2 next scene, other ->
  ending), $12 held buttons, $D6 new presses, $D0 current 16K PRG bank.

### Remaining unknown (32420 bytes) -> leads
- L-001 file 0x04494-0x06010 (7036), L-002 0x06010-0x07874 / 0x0a010-0x0b874 /
  0x0e010-0x0f874 (3 x 6244), L-003 0x16010-0x17874 (6244), L-004 small code-like fragments
  in 16K banks 2/3/4 (~585 bytes), L-005 fixed $C75C (3), $DF7F (1), $ED88-$ED9A (19).
- No rejections were made this pass; unknown ranges are unresolved, not rejected.

## Round 2 disassembly (2026-12-08, checkpoints pass-002/pass-003)

Ready leads L-008..L-015 re-verified independently before annotation (not rubber-stamped):
- L-011 (28162 B): fresh byte comparisons; each copy's preceding byte differs from its source, each
  runs to the $B864 padding; only absolute operand from owning/fixed code into the copies' CPU ranges
  is the MMC1 write `sta $9FFF` ($C0A4); fixed bank selects 16K bank 1 (5 sites, `jsr $8000/$8003`
  thunks) but bank-1 code reads only its own $8000-$84F7 tables/records; 144 observed bank-1
  instruction starts, none in the copy. Classified generic Data (StaleCopy_Bank1/3/5/7/11).
  The mirror-code alternative for the bank-1 copy was not taken: calls from the copied code into
  $8000-$84F7 would land in bank-1's own code, so it is not executable as code there.
- L-010: sndwalk.py re-run reproduced the reach; L-009: LoadEndingScreen1/2 re-decoded;
  L-012: CheckHiddenItems decode + bank-0 identity; L-013: record terminators and hitbox list
  tiling re-parsed (every list start is a pointer target).
- L-008: handler decodes end at classified neighbours; note-entry table targets are classified
  instruction starts. New runtime: $856C handler observed (sfx 17/24, S-012).
- L-014/L-015: decodes re-checked. Lone RTS bytes accepted as Code only together with the recurring
  `jmp abs; rts` terminator idiom at 7 sites and their position between classified routines
  (evidence-policy: a lone return opcode alone would not suffice); confidence 0.7.
Reachability: no dead/unused claims; all L-014/L-015 code and $85B0/$8A4B are static only.

Commentary extent corrections from the round-1 redirect (SfxHeaderPtrs = 26 words + $8BBE header +
$8BD7 stream; VolumeEnvelopePtrs also holds music streams; HitboxListPtrs = 34 words ending $80A9)
concern commentary-level labels only: the map holds single generic Data regions there
($8AFE-$9FFF of 8K bank 4, all of 8K bank 10), which remain correct. Left for commentary.

## Round 3 disassembly (2026-12-08, checkpoint pass-004)

The ready redirect leads L-016..L-019 were each re-checked against their primary artifact before
annotation. No byte changed class: the comparison with pass-003 finds 0 kind changes.

- **L-016 (verified):**
  - Re-ran b0verify.py and got all True. An independent slice compare confirmed that PRG
    0x0501-0x400F equals CHR 0x28501-0x2C00F (15119 B), and that the preceding byte differs.
  - The 116-byte table at file 0x048D equals bank-1 file 0x4494.
  - New consumer evidence: the bank-0 copy of CheckHiddenItems reads `lda $847D,x`/`$847E,x`
    ($8420/$8425) and `lda $84B7,x`/`$84B8,x` ($8432/$8437). This supports two 29-word tables in
    the bank-0 context.
  - Map changes: split into B0_HiddenItemCountPtrs and B0_HiddenItemListPtrs (58+58 B), then
    StaleCopy_Bank0 ($84F1-$9FFF) and StaleCopy_Bank0Hi ($A000-$BFFF).
  - Corrected: the old "stage data" and "does not match any other bank" statements were wrong.
    This block is a CHR image copy.
- **L-017 (verified):** sndtest_f6.json shows natural-input fetches of all 13 instruction starts
  of $85B0-$85CD. Region 673 changed from Static to Observed. The saved evidence was reused
  without a replay because conditions are unchanged.
- **L-018 (verified):**
  - Re-ran sndgaps.py and inspected the bytes around each gap: $8FC9=FB, three FB-terminated
    sub-streams, then the track-1 header at $9028; $A58F=FF, then an FF-terminated stream at
    $A590-$A5B2.
  - The only pointer hits are words in other 16K banks.
  - Labels say "Unref", not "Unused": no reference was found, and reachability is unknown.
- **L-019 (verified, narrowed):**
  - The redirect's per-region counts did not record which instructions were fetched, so a
    whole-region Observed upgrade would have overstated the evidence.
  - Replayed both snapshots with tools/r03_cover.py, a copy of boss_cover.py that also saves
    fetch offsets. Counts matched exactly (5020 / 4794, 0 drops).
  - tools/r03_observed.py decoded each region linearly. All 32 use only official opcodes, and
    every fetch lands on an instruction start.
  - Fully fetched regions became Observed in place (9). Partially fetched regions were split at
    instruction boundaries into Observed and Static runs (23 regions -> 81 pieces).
  - Result: 2071 B Observed, 1352 B Static. The evidence text marks these observations as an
    ARTIFICIAL scenario (RAM-patched boss route), not natural reachability.

Scenarios: S-007 and S-014 got notes on the replay. No new gameplay was needed: every milestone
through the ending is already visited (artificial for boss/ending), and no unknown bytes remain.
Residuals: the round-2 redirect's rejection review still holds unchanged (lone RTS bytes,
SaveObjTemps/RestoreObjTemps, reachability of unreferenced fragments). It has no classification bearing.

