# Fixed bank (14/15) commentary notes — worker "fixed", wave 1

## Redirect / classification questions (physical file offsets)
- 118845..118929 ($D02D-$D080, bank 14): decodes as 28 JMP stubs continuing the
  $D000 jump table (targets listed in bank14.asm note). No caller found. Classify as code?
  Several targets are themselves unclassified code: $E8F2/$E8FA (125186..125206),
  $E934/$E957 (125252..125332), $ED00 (126224..126245).
- L002 is mislabeled: $EF5A (RunSfxSlot) with table $F03C (SfxScriptTable, 22 entries)
  is the sound-effect script engine, not object dispatch. Handlers write APU registers.
  Lists: 2-byte handler words starting with SfxIdle, ending with SfxEnd ($EFC2); type 20
  list at $F3E3 is the noise script (4 entries). Envelope records are 8 bytes
  [frames, vol, sweep, lo, hiA, hiB, -, -], pointers set by `lda #lo / lda #hi` stubs.
  Bounded lists = all of 127052..128042 except the code stubs.
- L001 confirmed: MusicStreamTable $D3F9 (27 words, 119817..119871) -> streams $D42F-~$E58F
  (bank 14 tail + 122896..124320 in bank 15). Event = 3 bytes [note, dur, param];
  $FE loop, $FF stop. Bank 8's `L08_956B` (`adc FillerTail`) is probably a bank-8 copy
  of a stream pointer table mis-decoded as code; FillerTail ($FF95) is filler.
- 125357..125421 NametableRowAddrs and 124985..124989 (AttrPaletteBits palette 3) are
  real tables marked Unknown only because not seen read.
- 126293..126311 ($ED45): zero motion template used by InitObjectFromType (data).
- 128140..128150 ($F47C): unreferenced "award key" helper (keysCollected |= KeyBitMasks[stageIndex]).
- 128158..130832 is $FF fill; 130832..131082 is bit-noise filler.
- DPCM record 6 ($C018) addresses $CF40 + 2177 bytes, overlapping code: probably unused.

## Unresolved meanings
- unreadParamA/B ($90/$91): written 0/3 at every bank switch, never read in classified code.
- modeChainParam/modeChainIndex ($36/$37) and the chained path in MainLoopFrame ($E61F..)
  read GameModeTable as 8-byte records; looks dead.
- selectGuard ($0A), missSeqStep/missSeqTimer ($8E/$8F): tentative names from bank 4/6/8 use.
- joy1PrevOld ($13): only used in `eor joy1PrevOld` with itself (always 0).
- SfxBegin for slot 3 ANDs apuEnableShadow with $01 (reads past SfxChannelClearMasks);
  NoiseSfxFinish clears APU_SQ2 instead of APU_NOISE. Quirks, documented in place.

## For stage workers
- Object arrays are 16 bytes apart, indexed by slot (curSlot). Base names: objType $0221,
  objState $0231, objTimer $0241, objWorkA $0251, objWorkB $0261, objHitWidth $0271,
  objHitHeight $0281, objSpawnGroup $0291, objOverlapSlot $02A1, objWorkC $02B1,
  objSpriteAttr $02C1, objSpritePtrLo/Hi $0300/$0310, objScreenX/Y $0320/$0330,
  objXAccelLo/Hi $0340/$0350, objXVelLo/Hi $0360/$0370, objXPosLo/objXPos $0380/$0390,
  objYAccelLo/Hi $03A0/$03B0, objYVelLo/Hi $03C0/$03D0, objYPosLo/objYPos $03E0/$03F0.
  Fixed slots are written base+N (objXPos+1 = slot 1). Stage-local equates such as
  ram_0233, ram_0243, ram_0322, ram_037E should become objState+2, objTimer+2,
  objScreenX+2, objXVelHi+14 etc. SFX slots: sfxType/sfxState/sfxTimer/sfxStep ($0201/
  $0205/$0209/$020D) +slot (1 = square 2, 3 = noise). ram_0021 = textPtr+1,
  ram_0028 is a bank-10-only byte after jumpPtr (meaning open), ram_0034 = timer used by an unclassified helper at $E720.
- $02D0-$02EB are stageVarN (N = offset from $02D0); meaning differs per stage.
- Calling conventions: StartMusicChannel X = MUSIC_SQ1/SQ2/TRI/DMC, Y = 2*stream id;
  LoadChrBlockToTable0/1 X = CHR block, Y = first tile; PrintTextAt Y:X = PPU address,
  srcPtr = string (char - $40 = tile); PrintTextList X/Y = list pointer;
  CopyChrTiles X = tile count, srcPtr -> data, auxPtr = PPU address;
  SpawnObjectFromTable returns C=1 spawned; CheckObjectOverlap uses curSlot/otherSlot,
  returns C=0 on overlap; PixelToNametableAddr A=Y px, Y=X px -> temp0 hi / temp1 lo.
- Odd gameMode values jump to $8000 or $8003 of the mapped stage bank (see GameModeTable note).
- Constants in hardware.inc: BUTTON_*, NMI_* (nmiFlags bits), PPUCTRL_*/PPUMASK_*, APU_*,
  OAM_*, MUSIC_*.
