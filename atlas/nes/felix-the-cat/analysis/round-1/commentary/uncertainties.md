# Commentary uncertainties

Carried from phase 1 and found during the round-1 commentary pass.  Names in
source/game.asm follow the best static interpretation; tentative meanings are
marked in the comments.  Structural classification was not changed.

## Unclassified regions (66630 bytes, unchanged)

Every unclassified gap carries a source note with its physical range, bank/CPU
range, static consumers (when an absolute operand points into it) and the bank
context.  Main groups:

- Level map banks (pairs 4/5, 6/7, 8/9, 10/11, 12/13): the level header byte 3
  selects the map pair per round (12/13: RoundIndex 0-2; 10/11: 3-5, 19;
  8/9: 6-8, 15, 16; 6/7: 12-14, 17, 18; 4/5: 9-11, 20-22).  Unread bytes are
  probably map columns of areas not visited in traces.  Format (column table,
  column definitions with literal/run/slice codes, overlay and spawn lists) is
  documented at DecodeMapColumn and LoadLevel.
- Bank 0: the level header table at $8268 (24 x 32 bytes, read by
  LoadLevelHeader as $8268 + 32*RoundIndex) is mostly unclassified past the
  bytes seen read ($8286-$82FF, $8306-$8327, ... up to $8570).  Sound effect
  handlers sit between unclassified runs ($9347-$93E9, $9455-$948D, ...); the
  gaps look like further handlers of the same shape (reachable through
  SfxHandlerTable $92EF, two words per effect).
- Bank 2/3: animation lists, frame lists and metasprites (AnimTablePtrs $81D8
  word per type), story text tables.
- Bank 12 small tables with static consumers but no trace reads: $80E9 (VRAM
  command), $80F5 (title marker rows), $84B7-$851E (template, crawl text,
  scripted input), $8AA5 (flight speeds), $8D03, $8F95, $935C, $9FEC.
- Bank 13 $A0E4-$A82B: per-type tables ($A0E4/$A0E6/$A0ED, read by
  ObjDefeatedPlace and ObjCheckHitByObjectY) and the boss handlers: ObjTypeTable
  entries for types $26/$27 point to state lists at $A12C/$A116 whose entries
  ($A12E, $A790, ...) are code addresses in pair-12 context.  Not executed in
  traces, so phase 1 left them unknown.
- Fixed-bank residues (lead L004): $C9C0, $C9D6-$C9DC (looks like the missing
  SelectPrgPair6 stub), $CE01-$CE0B, $E849, $FA61-$FA62, $FEF5.

## Corrections to phase-1 notes

- MergeStartIntoPad ($C9A4, Static code) does have a caller: the type-$1B
  scripted-sequence handler (bank 12 $83C0/$83F7) uses it to inject scripted
  buttons.  Phase 1 listed it as unreferenced (L004).
- $0040 is the sprite palette set and $0041 the background palette set (bank 8
  UpdatePalettes); the reset code writes $0040 to $4017 before RAM is cleared,
  which only matters for its power-on value.
- PRG-RAM $6000 is reused: decoded level map during play, text staging buffer on
  story/card screens.  $6F00 holds VRAM command records built in RAM, not a palette.

## Tentative interpretations worth checking

- Object type roles in bank 12 (walker, hopper, dropper, shooter, platforms,
  boss minions) are inferred from movement code, not from seeing the enemies.
- FelixForm/PowerLevel/PowerHearts (magic-bag power-ups) and TokenDigits as the
  kitty-token counter are inferred from HUD writes and pickup code.
- TextMode ($03C8): $80 selects the English text table; 0 selects the $BF46
  table and digit-only charset (possibly leftover Japanese text, unconfirmed).
- RoundInfoTable bit 7 (rounds 4-2, 4-3, 5-2, 6-1, 6-3, 9-3) changes the timer
  start (250) and some enemy behaviour; meaning not established.
- RoundIndex $17 ("ending" in an external guide) reuses round 1-1 data in the
  observed run; EndingSetup/StoryScene only run when the game reaches it naturally.
- ObjFlags bit meanings beyond bit 6 (facing) and bit 3 (animation finished).

## Questions for redirect (concrete checks)

1. Classify $8268-$8567 (bank 0) as the level header table: 24 records x 32
   bytes, consumer LoadLevelHeader; check field consistency across records.
2. Decode the bank-13 boss handlers from the type-$26/$27 state lists ($A116,
   $A12C) with pair-12 context (run to a boss: round 1-3 end, or static decode).
3. Decode the sound-effect handlers listed in SfxHandlerTable ($92EF, words
   (start, continue) per effect) to classify the bank-0 gaps.
4. Classify the bank-12 operand tables listed above as data (static consumers).
5. Animation data in bank 2: AnimTablePtrs has one word per object type (48);
   follow the pointer chains to bound the frame lists and metasprites.
