# Commentary uncertainties (round 1)

Investigated limitations; source comments carry the local detail.

## Structural questions for redirect

- Q1 Observed "code" at 16K bank 4 $A4EE (physical 75006..75024): unofficial NOP/ISC, SED, BRK
  inside a generic-data bank. Probably runaway execution from the artificial StageIndex 7/8
  warps (scenarios S08/S09), not real code. Bounded check: re-run S08/S09 with a trace and see
  whether the fetch follows a bad JMP/RTS; if so reclassify as data.
- Q2 Sound driver SndReadByte (16K bank 3 $803A-$806B) writes $07/$18, $07/$17 to $8000/$8001
  (MMC3-style bank registers from Capcom's shared driver) when a data pointer is >= $C000. On
  MMC1 these are serial-port writes. Contradicts the round-1 note "no mapper writes outside the
  fixed bank". Check whether any sound header pointer is >= $C000 (static) or trace one.
- Q3 PlayerSt14_DoorTransition ($D9B2) ends with JSR DrawNametableScript with no classified
  continuation; the following fixed-bank bytes are part of the unknown islands of lead L-002
  (around $D9DE). The follow-on code (likely the warp into the boss section) is unclassified;
  a bounded static follow of that fall-through is a concrete easy gain.
- Q4 Unknown fixed-bank islands near $D86C-$D9DE sit between player-state handlers $D838 and
  $D994; they are probably more of the stage-clear/ending sequence (lead L-001/L-002).
- Q5 Bank-1 object handlers (types $47-$7F) are boss and late-stage gimmick objects (spawn lists
  place boss doors $70-$7D, two per stage). They were never executed in round 1; boss fights
  are the route to observe them (L-001). Boss door table $970C/$971A/$9728 gives the boss
  section numbers - a direct warp input for redirect experiments (SectionWarp $5B).

## Semantic uncertainties kept tentative in source

- Player state names for states 2/3/4/$0A/$0D/$0E (crouch/up/hang/climb) are inferred from
  input bits and animations, not from observed gameplay labels.
- Tile collision class meanings (ProbeTileCollision Work10 0-7) are inferred from callers.
- HUD layout: $05B2-$05B8 health units, $05BE/$05C0 displayed ammo, $05C4-$05CC score digits,
  $05E4/$05E6 lives - inferred from pickup handlers; exact on-screen order not checked.
- Special gas types 1-3 (object types 2-4) behaviour is read statically; game names unknown.
- Many object type game roles (which enemy sprite) are unknown; source gives the mechanical
  behaviour, the stages whose spawn lists place the type, and template animation/hitbox/health.
- Spawn list lengths per stage are taken as "until the next array starts" (layout-based).

## Readability limitation (updated pass C)

- Every branch label in all classified code now has a hand role name, a recurring role name
  (AUTO_ROLE: @Initialised, @EntryPauseOver, @Defeated) or a shared-exit name (@Done /
  <Routine>_Done).  A few pointer-increment/carry labels stay mechanical (e.g. @SndPtrNonzero).
- Unknown gaps between code runs (inline dispatch tables, unobserved handlers) now carry a
  "; UNKNOWN physical ..." note in source.

## Sound driver (16K bank 3) - pass C corrections and open points

- Pass A had the two channel paths swapped: X = 0..3 with $0700-$0727 and the $D0 script is
  the sound-EFFECT engine (priority, channel mask SndFxChannels); X = $28..$2B with the
  $0728-$077B arrays and four track pointers is MUSIC.  Routines were renamed accordingly
  (SndUpdateFxChannel, SndUpdateMusicChannel, SndFxTick, SndReadFxByte, SndReadTrackByte,
  SndMusicCommand, SndFxParamCommand, SndFxNote, SndMusCmdFlags, SndMusCmdLoop).
- Tentative: SndFlags bit 1 = music paused; SndFadeSpeed bit 7 direction; flag bit 3 octave
  half; commands $12-$15 "alternate ending"; SndPitchScale ($D8) has no setter in classified
  code; driver commands $F3-$F7 ($821E-$8251) and music command $0B ($8515) are unclassified.
- The encoded period format (octave in the high byte, shifted out by SndOctaveThresholds) is a
  static reading only.
