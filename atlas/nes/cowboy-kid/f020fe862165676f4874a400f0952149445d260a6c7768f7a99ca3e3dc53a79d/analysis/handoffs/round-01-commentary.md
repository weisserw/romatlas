# Round 1 commentary handoff (Cowboy Kid, NES MMC3)

Status: COMPLETE after the continuation below (the original first-session status was INCOMPLETE; see "Continuation").

## Input / baseline
- Input checkpoint pass-001 (maps/pass-001.json == maps/current.json; analysis/state.json
  unchanged). Commentary prepared with `scripts/commentary.py prepare` -> commentary/
  (before/ and reading-before.asm frozen, baseline.json == pass-001 map).
- No structural classification was changed.

## How the commentary is built (important for resuming)
- commentary/source/game.asm is produced by commentary/tools/annot.py from the frozen
  commentary/before/game.asm plus the notes in commentary/notes/:
  - ram.txt: RAM symbols, object-field layouts (`stride` directive: 4 object slots of
    32 bytes at $0439, 14 entity records of 16 bytes at $0582), constants;
  - bankNN*.txt: per-bank routine (`@`), local (`=`), data (`:`) labels, header (`;`),
    inline (`>`) comments and operand overrides (`!`);
  - banks.txt: per-bank role banners; done_banks.json: banks whose review entries are
    marked reviewed by `annot.py review`.
- Commands: `python3 commentary/tools/annot.py build` (regenerate source),
  `python3 commentary/tools/annot.py cview BANK START END` (compact listing for reading),
  `python3 commentary/tools/annot.py review` (refresh review.json units/status),
  then `python3 /root/romatlas/scripts/commentary.py verify <ws>` and `... read <ws>`.
  Do not hand-edit source/game.asm; edit notes and rebuild.
- Generic mechanical layer applied to ALL source: every branch/JSR/JMP target and every
  code-read ROM table has a label (bank-qualified placeholder names SubNN_/EntNN_/LNN_/
  TblNN_AAAA where no role is named; local labels inherit the enclosing named routine);
  hardware (PPU/APU/joypad), MMC3 registers and named RAM/object fields are symbolic in
  every bank; JMP vector table entries are JV_<target>, bank-start JMP tables JT_<target>;
  every UNKNOWN range carries a boundary/uncertainty note; every data region carries a
  bank/CPU-range role note; every PRG bank has a banner.

## Covered scope (readability standard reached)
- PRG banks 30 and 31 (fixed, all code): every routine named and explained.
- PRG banks 22, 24, 25, 26, 27, 28, 29 (pairs $0B-$0E): every routine named with
  explanations (bosses, enemies/spawning, player movement/jump/weapons, events, text,
  stage clear, camera).
- PRG bank 23 $A000-$A800 (boss support routines).
- RAM map: ~300 symbols incl. object (4 x 32 B at $0439) and entity (14 x 16 B at $0582)
  field layouts used in every bank.

## Remaining scope (exact)
Code still carrying mechanical placeholder routine names / no routine explanations:
- PRG bank 10 $8000-$9FFF (physical 81936..90127) - sound driver pair 5.
- PRG bank 12 $8000-$9FFF (physical 98320..106511).
- PRG bank 16 $8000-$9FFF (physical 131088..139279) and bank 17 $A000-$BFFF (139280..147471).
- PRG bank 18 $8000-$9FFF (147472..155663) and bank 19 $A000-$BFFF (155664..163855).
- PRG bank 20 (163856..172047; only the $8038 JMP stub is code) and bank 21 (172048..180239).
- PRG bank 23 $A801-$BFFF (physical 190465..196623): boss movement-script command
  handlers $A801-$AC7D (reached through a command table, still unnamed blocks) and the
  remaining helpers/data after $ACE3.
(Data-only banks 0-9, 11, 13-15 carry banner + region notes; their generic data needs no
per-byte commentary.)

## Scope / readability assessment
- Classified source is 33,212 instructions (72,475 code bytes). Routine-level readability is
  reached for ~44 KB of code (banks 22, 24-31 and part of 23); ~28 KB (banks 10, 12, 16-21,
  rest of 23) still has only the mechanical layer (symbolic operands, placeholder labels,
  bank banners) and therefore does NOT meet the standard yet.
- Local branch labels in completed banks are mostly `<Routine>_<addr>`; meaningful loops
  are named where it helps. A later pass may name more local branches.

## Verification
- commentary/verification.json (fresh): ok true, byte_identical true;
  source/game.asm sha256 7326e30f2209865cfa32a51637f2fdb1c267fca344ffa61ef49d059517606744.
- Reading copy refreshed: commentary/reading-after.asm (via scripts/commentary.py read).

## Examples
- Fixed bank: NmiHandler, FarCall/FarCallTable, SelectPrgPair, SelectSpriteChrPair,
  DecodeRleToBuffer (format documented), ScrollHorizontal/QueueScrollColumn,
  RasterSplitIrq/AreaParallaxBands, ProbePlayerTerrain + ProbeDir0..7.
- Banks 22-29: RunEventScript + EvtCmd_D0..FE (47 event commands), RunEnemyMoveScript,
  EnemyAiTable + EnemyAi00..0E, Boss2Update..FinalBossUpdate, CheckJumpButton/StartJump,
  FirePlayer1Weapon, TypeTextStep (text control codes), StageClearSequence.

## Leads raised for redirect
- Q1 (commentary/notes/questions.md): $D27B / JV $C0AE is a CHR R0/R1 (sprite 2 KiB pair)
  select, not a PRG pair select as assumed in the disassembly investigation (PAIRSEL8 in
  analysis/tools-round1/sdis.py). Check whether any static bank context was derived from
  `lda #n; jsr $D27B/$C0AE` before a $8000-$BFFF call. Recorded as lead L007.

## Unresolved meanings (examples)
- Exact identities of many pair hooks called by number from the fixed bank ($80xx entries).
- AreaMusicOrKind ($F4) is used as an "area kind" (0-$0F) selector; music meaning unconfirmed.
- Stage timer digit units (D8CA/D93E), item meanings of ItemFlags bits other than bit 3/4/5.


## Continuation (resumed session, same round)

Status: COMPLETE for current-source readability (input still pass-001; no structural
classification changed; input/game.nes unchanged; toolkit not modified).

### Covered scope
- PRG bank 10 (sound driver): SoundDriverInit/SoundDriverUpdate, music sequencer
  (MusicReadByte, MusicCmd80-8E handlers, envelopes, vibrato, gate, fade-out), sound-effect
  engine (SfxUpdate, SfxRunScript, SfxCmd0-9), StartSong, tables (NotePeriods, SongTable,
  EnvelopeTable; bank 11 SfxPriority/SfxPointers); ~55 sound RAM symbols.
- PRG bank 12: DrawStageMapText (FarCall 3), DrawAreaFixedTiles ($22), SteerAutoMovePlayer ($23).
- PRG bank 16: rail-ride section (RideUpdate, RideSteer, RidePumpSpeed, junction/lane records,
  tentative interpretation), InitSpawnedObject, CheckAreaTriggerBoxes (FarCall 7).
- PRG bank 17: UpdatePickups/pickup state machine, RegisterMapCellChange (FarCall $0B),
  AreaEnterSetup/AreaEnterPostSetup with per-stage/kind handlers (JumpByIndex inline tables),
  PickAreaMusic/PickBossMusic, BgChrAnimStep/StartAreaBgChrAnim, PlayerPaletteCycle,
  PositionPlayersForEntry (FarCall $1D), entry-record helpers.
- PRG banks 18/19: pair-9 JMP table, bonus games (shooting gallery areas $A9/$AA, blackjack
  area $A6, power-meter game area $A8 - tentative), special-object animation/sprite/movement
  helpers, Divide16/Multiply8, money conversion, HUD (UpdateHud, RequestHudUpdate, HudInit,
  DrawHealthBar, item/weapon icons).
- PRG banks 20/21: Pair0A JMP stub, UpdateNpcObjects/StepNpcAnimation/CullNpcObject.
- PRG bank 23 $A801-$BFFF: BossMoveCalls table and all 26 BossCall* handlers, charge logic,
  StepBossMoveScript/BossMoveCommand, PushObjectByDir, ProbeObjectTerrain.
- Branch labels: no `<Routine>_<ADDR>` or SubNN_/EntNN_/LNN_/TblNN_ placeholder remains in
  the source.  New banks have hand-named branches; in the earlier banks (22-31, 23 lo) the
  ~2,970 inherited address labels were given role names derived from the local control flow
  by annot.py describe_locals (Loop, Return, Call<Target>, Check<Var>, Set<Var>, Store<Var>,
  Is<value>, Ret<value>, To<label>, Hook<addr> ...), plus hand names for cross-bank
  continuations ($A000 bank 23/25/29, $E002-$E04F bank 31).  Remaining TblNN_ data labels
  are named <ReaderRoutine>Data.  These derived names are mechanical but accurate; an
  editorial pass may still replace some with domain names.
- Corrections to earlier commentary: $0163-$0166/$06FB are the background CHR animation
  (BgChrAnim/BgChrAnimActive, event $E1 renamed EvtCmd_E1_BgChrAnim, RunAreaFrameLogic
  note fixed), not scripted scrolling.  L007 ($D27B/$C0AE = SelectSpriteChrPair, CHR R0/R1)
  was already consistent in source; no caller comment describes it as a PRG switch.
- Tool additions (workspace-local commentary/tools/annot.py, not toolkit): `? ADDR text`
  explanations for UNKNOWN ranges, `$ ADDR Name [size]` bank-local RAM aliases for shared
  scratch (e.g. CasinoMoney, GalleryScore, BossChargeSave), describe_locals branch naming.

### Readability assessment
- All classified code (banks 10, 12, 16-31) now has descriptive routine names and header
  explanations for meaningful routines, explicit uncertainty where interpretations are
  tentative (ride, power-meter game, reward kinds, SongHeaderByte, $06DC digit).
  Data-only banks keep banner + region notes; every UNKNOWN range carries a note.
- review.json: 1451 units; done_banks = 10, 12, 16-31.

### Verification
- commentary/verification.json (fresh): ok true, byte_identical true; source game.asm sha256
  41ab3244c893f3912d04facef06799fefa129fa128419005a626f0efb6a0eb73.
- Reading copy refreshed: commentary/reading-after.asm.

### Leads / questions
- L008 (new, analysis/leads.json): sound-driver command handlers at bank 10 $827C, $8287,
  $8422, $8711, $87C2 are targets of the RTS jump tables MusicCmdTable/SfxCmdTable but remain
  UNKNOWN ranges.  commentary/notes/questions.md Q2/Q3.

### Remaining ranges
- None for commentary readability.  Editorial audit (final acceptance) and whole-ROM
  classification remain separate, as before.
