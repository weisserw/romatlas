# Handoff: round 3 commentary (final acceptance)

Map unchanged (checkpoint round-02). commentary/ was resumed, not prepared again. Maps, analysis state, toolkit and ROM were
not changed. Changed: tools/notes/*, tools/apply_notes.py (group headings and place of the VRAM names in constants.inc), and
the files rendered from them.

## 1. Corrections from redirect round 2, section 2: all 13 rows applied
UpdateEnvelope, UpdateEffectEnvelope, BlastHeightOffset, TurnIntoExplosion, Reset, GameNmi, PlayerMoveDepth, StepBoss,
DrawMetasprite, FallIntoPit, PlayerDefeated, GameStateHandlerLo and DEPTH_LIMIT, with the notes inside the routines that
repeated them. uncertainties.md has the negative-note result. Each was re-checked in the code, except the picture $24 case and
the one-in-twenty hang, whose frequency and frame counts rest on the redirect findings.

## 2. Accuracy check
Scope: all routines not in redirect's list, and the format and count claims of the data headers (sizes and equality claims by
script against the ROM). 23 statements were wrong:
- Sound: SoundCommand 2 cannot take a song number in A; the last byte of a slide is its starting note, not a target;
  instrument byte 11 is not a slide delay; the duty step also runs for noise; the $FE order branch; "four tone channels".
- Reset stubs: those of banks 0-6 are not the same bytes as the fixed bank's; INC rewrites its opcode, not its operand.
- Pattern banks: the pixel in TilesBlank is what causes the sprite 0 hit, not a stray; TilesTitleAndText is not used
  under every menu picture.
- Attribute headers of the four menu tile sets: bit 7 has no role there.
- RAM and constants: AreaIndex on menus, MetaspriteIndex, TickDivider, ObjCountdown, PPUMASK_SHOW (three emphasis bits),
  SUPPLY_LIMIT.
- KnifeDrop starts at entry 19; the grenade flickers for 19 frames; ClearInputUnreferenced clears $12-$28;
  StaleHelperFragments holds the ends of two helpers; the stunned palette is the other one of the pair; LoadPalettes
  darkens the player's two sprite palettes.
Five more were misleading labels, misplaced notes or unclear wording (checkNoiseSlot, two notes in the sound driver,
FarCallUnreferenced, headings in constants.inc).

## 3. Editorial audit
Recorded as reviewed in review.json; it survives rendering. Four stale names in comments were fixed, no internal working terms or
spelling errors were found, and several plain numbers were named or explained.
Commands: verify, read and audit all succeed: byte_identical true, 588 regions, 279 units, editorial_audit true. ROM hash unchanged.

## 4. Leads
None that affects classification. Two observations of no expected bytes: @sustain in both envelopes is reached only from an instant decay;
the effect driver would misread a triangle period high byte or noise pitch of zero, which no present track produces.

## 5. Remaining gaps
- The accuracy check read code; it did not run the game. The audit was done by the editor of the notes, not by an independent reader.
- Purposes the ROM does not record stay open: see commentary/uncertainties.md.
- Maps, tiles and phrases are described by format only.
- PIDs 2039013 and 2041926 and scratch/ were left alone.
