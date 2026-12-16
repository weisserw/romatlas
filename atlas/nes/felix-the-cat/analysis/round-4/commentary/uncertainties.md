# Commentary uncertainties

Round 4 (baseline pass-004, whole ROM classified).  Earlier rounds are preserved
in analysis/round-1/, round-2/ and round-3/commentary/; resolved items are only
summarised here.  Names in source/game.asm follow the best static
interpretation; tentative meanings are phrased as such in the comments.
Structural classification was not changed by commentary.

## Resolved in round 4 (round-3 redirect r03-a, leads L030/L031)
- Former question 1 / L030: the bonus display at $6F00 has no dedicated drawer.
  The type-$27 animation list (new label AnimList_Type27, bank 2 $83D2) starts
  with the RAM word $6F1D, so boss animation 1 is the RAM copy and the generic
  GetAnimFramePtr/DrawObjectMetasprite path draws it.  The template ends with a
  one-frame frame list (+$1D-$1F); tiles $D5/$D7 are "P"/"ts".  The label was
  renamed in source to BossBonusDisplayTemplate (the map still says
  StatusBarTemplate); the stale "last three bytes are not records" note is gone.
- Former question 2 / L031: boss state 2 is set by the generic hit code
  (ObjCheckHitByObjectY_KnockOut, $E0DB) when hit points underflow.  The
  explode -> fly away -> tally -> leave sequence ran in the artificial S009 run;
  worlds 2/3/9 bosses were seen in states 4/5/11 (S010).  BossDefeated_* and
  StateList_Type27 comments updated; the tally is now described as a
  one-hundred-per-frame countdown with borrow.

## Resolved in round 3 (round-2 redirect questions)
- Q1 Bank 8 $86B0-$86CF is not a palette: StatusBarTemplate is the boss-arena
  bonus display template (metasprite layout, copied to RamVramCmd by
  RoundStartMode, counted down by BossDefeated_Tally).  Palette text removed;
  the palette span now ends at $86AF; copy loop renamed
  RoundStartMode_CopyBonusTemplate.
- Q2 Bank 3 $BA5F stream: SceneNametableRleB is the RLE source of VRAM template
  $E8CC (queued by StoryScene); "unreferenced" text removed.
- Q3 $B780-$B781: kept in the card-text region (single-role boundary); the
  sharing is explained at SceneNametableRle.
- Q4 Bank 1 $A000 = terminator of noise drum pattern 9 (crosses the bank 0/1
  boundary); $A001-$A015 = NoiseDrumPattern12.  Bank 0 $9F96 notes now name
  patterns 5-11.
- Q5 TextFadeStepTable / TextFadeColour1-3 are separate regions with their own
  one-line roles.
- Q7 The $80 lead-in bytes (bank 4 $8231, bank 6 $8000, bank 13 $A8EC) are
  unreferenced blank level column definitions ($80 = run entry 0 = 24 empty
  rows), not stray bytes.
- LevelHeaderTable +30/+31 (L028): $00 $00 in all 24 headers and never read;
  documented as padding to the 32-byte stride.
- Q6 Lone RTS bytes ($9334, $A4FD, $A530, $A5E3, $C9C0, $E849, $FEF5): pass-003
  keeps them as code (0.6) on exact-boundary and no-data-reader grounds; source
  now states that reasoning (at OrphanRts_C9C0) and the residual doubt that each
  may be a leftover byte.
- Remaining raw operands replaced: TitleSetup copy (TitleVramCmdB-1 /
  RamVramCmd-1; the old OverlayTableC+255 alias was wrong), ObjDefeatedPlace
  (TypeSizeOffsets+9), DecodeMapColumn_SliceLoop (new label ColumnSliceTable,
  bank 11 $A617).

## Tentative interpretations worth checking
- Object type roles in bank 12 are inferred from code.  Boss kinds for worlds
  4-8 follow from StateList_Type27 but were not visited at run time; the boss
  defeat was only reached by an artificial state patch, so natural boss
  reachability is not claimed observed.
- Type $26 (BossArenaHelper_Run) waits for a button and then writes a 2x2
  metatile block from BossArenaPatchTiles; only world 7 has nonzero tiles.
  Its visible effect is unknown.
- SFX role names come from PlaySound callers; effects $02, $04, $07, $08, $0B,
  $0E, $0F have no caller found by the static search.
- SndWriteApu's DMC branches never write the DMC registers; every song's DMC
  stream is silent, so DMC output appears unused.  Not checked at runtime.
- SndCmdFadeOut reads zero page $FF where #$FF was probably meant.
- TextMode 0 messages (AltTextMessages) are probably the untranslated text.
- ColumnSliceTable: DecodeMapColumn reads $A617 in whichever level pair is
  mapped; only pair-10/11 sets were found to use slice codes $FC-$FF.
- The metatile set at bank 11 $BD1A runs past $BFFF into the fixed bank; the
  overrun entries are not used by those levels' columns or run tables (overlay
  replacement metatiles not checked).
- SndStreamParamDD/E1 are written and never read.

## Questions for redirect (concrete checks)
1. Natural reachability of the Static code regions (boss handlers fetched only
   in artificial arena runs; lone RTS bytes, $A66B and bank 12 $977A never
   fetched) remains a classification-confidence question, not a readability gap.
