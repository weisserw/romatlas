# Commentary uncertainties

Round 2 (baseline pass-002, whole ROM classified).  Round-1 notes are preserved
in analysis/round-1/commentary/uncertainties.md; resolved items are not repeated.
Names in source/game.asm follow the best static interpretation; tentative
meanings are phrased as such in the comments.  Structural classification was not
changed by commentary.

## Resolved since round 1
- Level header table, sound-effect handlers, boss handlers, bank-12 operand
  tables and bank-2/3 animation data are classified (pass-002) and documented
  at LevelHeaderTable, SfxHandlerTable, StateList_Type27, the bank-12 data
  labels and AnimTablePtrs.
- TextSequencerStep's $B1F7/$B217/$B21C/$B221 tables are a colour fade of the
  story text (PaletteRam+1..3), now TextFadeStepTable / TextFadeColour1-3.

## Tentative interpretations worth checking
- Object type roles in bank 12 and the boss kinds per world are inferred from
  code (the boss handlers never ran in traces).  Boss state 2
  (BossDefeated_Explode) is assumed to be set by the shared hit code when the
  boss's hit points run out; the setter was not traced.
- Type $26 (BossArenaHelper_Run) waits for a button and then writes a 2x2
  metatile block from BossArenaPatchTiles; only world 7 has nonzero tiles, so
  elsewhere it clears cells.  Its visible effect is unknown.
- SFX role names come from PlaySound callers; effects $02, $04, $07, $08, $0B,
  $0E, $0F have no caller found by the static search (they may be requested
  through computed values).
- SndWriteApu's DMC branches never write the DMC registers (load-only copy
  loops, no APU_STATUS write on those paths); every song's DMC stream is 0
  (silent stream), so DMC output appears unused.  Not checked at runtime.
- SndCmdFadeOut reads zero page $FF where #$FF was probably meant.
- TextMode 0 messages (AltTextMessages) are probably the untranslated text.
- LevelHeaderTable bytes +30/+31 are not read by LoadLevelHeader (lead L009).
- The metatile set at bank 11 $BD1A (RoundIndex 0-2, 23) runs past $BFFF into
  the fixed bank; the overrun entries ($E6-$FF) are not used by those levels'
  column definitions or run tables (overlay replacement metatiles not checked).

## Questions for redirect (concrete checks)
1. Bank 8 $86B0-$86CF: pass-002 evidence calls it a 16-byte palette, but the
   only consumer found is RoundStartMode copying 32 bytes into RamVramCmd (the
   status-bar VRAM template); palettes.py does not list $86B0 as a palette.
   Correct the specific role (data classification unaffected).
2. Bank 3 $BA5F-$BAD9: evidence says "unreferenced", but VRAM template $E8CC
   (shared scene screen) points to it.  Correct the role note.
3. Bank 3 $B780-$B781: the $E8C0 RLE stream starts at $B780 (decodes to exactly
   $400 from there) while CardWorldText's second line ($B774, 14 bytes) ends at
   $B781, so the region boundary at $B782 splits the stream; the two roles share
   these bytes.  Decide whether to move the boundary note (no classification
   change).
4. Bank 1 $A000-$A015 (generic data, L021): NoiseDrumTable entry 12 points to
   $A001 and the bytes are five 4-byte drum frames plus a terminator - propose
   the specific role "noise drum pattern 12" ($A000 itself stays a lone zero).
5. Bank 3 $B1F7-$B225 (generic data, L021): consumer TextSequencerStep_Load
   (fixed bank $E859) reads all four tables - propose the specific role.
6. Low-confidence residual code (structural doubt): the lone RTS bytes at bank 0
   $9334, bank 13 $A4FD/$A530/$A5E3, $C9C0, $E849 and $FEF5 are classified as
   code only by a recurring pattern; per evidence-policy an unreferenced return
   opcode lacks sufficient structure on its own.  Re-evaluate whether generic
   data (padding) is the more honest role, or record the code decision's
   residual doubt explicitly.  Same question, weaker, for the unreferenced
   alternates SndApi jump block ($8568), Sfx0F_UnusedNoisePreset0A ($9652),
   Sfx15_UnusedPulsePreset28 ($97F8), BossReverseX ($A66B), SelectPrgPair6
   ($C9D6), FelixInitFormLevel0 ($CE01), NextRound_Mode0 ($FA61) and
   UnusedFloater_Run (bank 12 $977A) - these have sibling-shape support but no
   reachability.
7. The $80 lead-in bytes (bank 4 $8231, bank 6 $8000, bank 13 $A8EC) precede
   column definitions starting with $81; check whether any column-table entry or
   run consumes them (bounded parse) before keeping them as generic data.
8. Runtime (optional): visit a boss (S005) to confirm the per-world boss state
   mapping (state = world + 3) and who sets boss state 2.
