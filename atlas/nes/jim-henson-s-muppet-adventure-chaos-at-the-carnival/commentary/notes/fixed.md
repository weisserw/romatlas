# Fixed bank (14/15) commentary notes — worker "fixed", round 2 (pass-002)

## Resolved by pass-002 / redirect r1-a
- The round-1 questions about the $D02D stubs, the music streams (L001 -> L007), the SFX
  script area (L002 premise rejected -> L008), NametableRowAddrs, AttrPaletteBits row 3,
  the $ED45 zero template, the $F47C key helper, the $FF00 filler and the helpers
  $E8F2/$E8FA/$E934/$ED00/$E719/$E720 are all resolved by pass-002. The second VRAM
  helper's entry is $E95B (DrawPendingTextBlock), not $E957.
- Bank 8 `L08_956B` / `adc FillerTail` was a stream table (Space_LocalStreamTable).
  FillerTail is now only a map label.

## Open structural questions (bounded checks suggested)
- Resolved (redirect r2-a, static): all 64 StartMusicChannel call sites load X/Y as
  immediates. The DMC channel only gets streams 0, 8 and 23, whose note bytes are
  {1, 2, 3, 5}, so DPCM records 0, 4 and 6 are never selected; record 6 ($C018, physical
  114728..114732, overlapping the code at $D000) is never played.
- Resolved (r2-a): music ids 7, 9 and 13-19 (streams $E1FE, $E24B, $E277-$E28F; physical
  123406..123434, 123483..123505, 123527..123555) have no starter, constant or computed;
  $D112 is otherwise reached only via the unreferenced JMP stub at phys 118845.
- Resolved (r2-a): SFX starter inventory is in the SfxScriptTable comment (bank15.asm).
  Type 9 is never started (its handlers run via type 21); slots 0 and 2 never get a type.

## Unresolved meanings (tentative)
- unreadParamA/B ($90/$91): written 0/3 at every bank switch; no reader in any addressing
  mode (absolute, zp, indexed, indirect; r2-a).
- modeChainParam/modeChainIndex ($36/$37) and the chained path in MainLoopFrame ($E61F..)
  read GameModeTable as 8-byte records; looks dead.
- selectGuard ($0A), missSeqStep/missSeqTimer ($8E/$8F): tentative names.
- joy1PrevOld ($13): only used in an always-zero `eor`.
- SFX quirks, documented in place: SfxBegin for slot 3 reads SfxChannelBits+0;
  NoiseSfxFinish clears APU_SQ2; SfxLoadEnvelope always takes sfxTimer from byte 0 of
  the block's first record; SfxType12/13Retrigger INC the write-only SQ2_HI (open-bus
  value, effect uncertain); SfxType15Records has 7 records, only 6 are played.
- Static-only fixed-bank code: the 28 stubs $D02D-$D080, AdvanceModeOnButton/
  AdvanceModeAfterTimer ($E719/$E720), DrawPendingTextBlock ($E95B), ClearOamAddr
  ($EA83), ApplyScrollRegisters ($EAA6), AwardStageKey ($F47C), plus the stub-only
  targets GetTextLength, CopyTextToPointer, UploadVramBlock, AdjustObjectXForScroll.

## For stage workers
- Object arrays are 16 bytes apart, indexed by slot (curSlot); see ram.inc. Fixed slots
  are written base+N (objXPos+1 = slot 1).
- New shared RAM in ram.inc: vramCopySrc ($1B), vramCopyAddr ($1D), vramCopyLen ($1F).
- $34 `menuTimer` is now in ram.inc (moved from bank00.asm by the coordinator).
- $02D0-$02EB are stageVarN (N = offset from $02D0); meaning differs per stage.
- Calling conventions: StartMusicChannel X = MUSIC_SQ1/SQ2/TRI/DMC, Y = 2*stream id;
  LoadChrBlockToTable0/1 X = CHR block, Y = first tile; PrintTextAt Y:X = PPU address,
  srcPtr = string (char - $40 = tile); PrintTextList X/Y = list pointer;
  CopyChrTiles X = tile count, srcPtr -> data, auxPtr = PPU address;
  SpawnObjectFromTable returns C=1 spawned; CheckObjectOverlap uses curSlot/otherSlot,
  returns C=0 on overlap; PixelToNametableAddr A=Y px, Y=X px -> temp0 hi / temp1 lo.
- Odd gameMode values jump to $8000 or $8003 of the mapped stage bank (GameModeTable).
