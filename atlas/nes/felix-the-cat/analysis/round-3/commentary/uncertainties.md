# Commentary uncertainties

Round 3 (baseline pass-003, whole ROM classified).  Earlier rounds are preserved
in analysis/round-1/commentary/ and analysis/round-2/commentary/; resolved items
are only summarised here.  Names in source/game.asm follow the best static
interpretation; tentative meanings are phrased as such in the comments.
Structural classification was not changed by commentary.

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
- Which routine draws RamVramCmd ($6F00) as sprites in the boss arena was not
  found statically (no immediate $6F pointer setup besides the copy); the
  metasprite reading of StatusBarTemplate rests on its byte layout, the digit
  arithmetic in BossDefeated_Tally and the runtime copy seen in S005.  Tiles
  $D7/$D5 of records 0-1 are not identified.
- Object type roles in bank 12 and the boss kinds per world are inferred from
  code.  Runtime (S005) confirmed boss state = world nibble + 3 for world 1 only.
  Boss state 2 (BossDefeated_Explode) is assumed to be set by the shared hit
  code when the boss's hit points run out; the setter was not traced.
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
1. Runtime (optional): in the S005 boss arena, watch reads of $6F00-$6F1F to
   find the routine that draws the bonus display and confirm the record layout.
2. Runtime (optional): defeat a boss to confirm who sets boss state 2 and the
   tally/score behaviour; check boss kinds for worlds other than 1.
3. Natural reachability of the Static code regions (boss handlers fetched only
   in the artificial arena run; lone RTS bytes, $A66B and bank 12 $977A never
   fetched) remains a classification-confidence question, not a readability gap.
