# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1
- ShotSlotIndex ($D6): the fixed-bank shot update ($E840) stores a slot number 0-5, while the
  bank 6 hit test ($9AE9) notes treat it as a slot offset ($00,$10..$50). Which convention each
  consumer really uses needs one more check.
- BossScrollYBase/BossScrollXBase/BossChrSets exist both in the fixed bank ($CAEC/$CAF2/$CF21)
  and bank 6 ($AE18/$AE1E/$AE84); whether both copies are live is unverified.
- Unknown pieces annotated with probable roles (not classified): bank 6 $B111/$B135/$B1AA boss
  image bytes (L-008); fixed $CE9A whip sound ids (L-009); $D449 PlayerFramesGun tail, $C707
  palette bytes, $F8CA DMC sample bytes (L-010); bank 3 L-003 stream pieces; bank 4 $8631/$9272
  and bank 6 $8BCD/$8C7D/$8D68/$9035/$90B1/$99BE code-like fragments with no known entry (L-001/L-002).
- Many game-level meanings are tentative and worded so in source: object type behaviours
  (Obj00..Obj20 handler names describe observed mechanics), boss script steps, music/sfx ids,
  item effects; no runtime confirmation was done in this phase.
- Generic data blobs (area maps in banks 0-2, music streams, metasprite frames, nametables) are
  labelled and described at structure level; per-byte decoding is not done (L-007).
- Controls: code shows Start opens the status screen and Select pauses (corrects gameplay.md).

## Round 2 (baseline pass-003)
- The round-1 "unknown pieces" item above is resolved by pass-003: all of them except bank 5
  $8244 are now classified (code or data) and their notes were rewritten in source.
- Bank 5 $8244 (phys 0x14254, 1 byte $60) remains the only unknown byte: unreachable after
  BuildingMaze's closing JMP, no reference or fetch; leftover RTS vs filler is undecidable.
- Boss1UnusedPartAndDrop ($8631) and Boss1UnusedSpawnDrop ($9272): no caller found and never
  executed in boss fights 1-5. "Unused boss 1 attack" is an inference from placement and from
  the Boss1Unreached* tables it uses; it could belong to another boss or be debug code.
- ReadJoypadsOnce ($C00D) and DelayLoopY ($C0F1) are unreferenced; their names describe the
  mechanics only. DelayLoopY is medium confidence (phase-1 confidence 0.8).
- Obj0A_TileSensing's solid-tile sequence (ObjAux 1-$41, untouchable on frames 0-3) is static
  reading only; what it looks like on screen (hiding/submerging?) is unconfirmed.
- Correction: the "diagonal" directions 1,3,5,7 used by Obj0B/Obj0C/Obj0D/Obj0F are the four
  straight directions (left, up, down, right) by DirStep*/AimAtPlayer layout; Obj0B was renamed
  Obj0B_WallBouncer. Obj0B_WallBouncer resets ProbeOffsetY/X to 7 after its turn check, which
  has no visible use (the next frame recomputes the probe).
- SFX_BOUNCE ($2A) is named from its only use; not checked by ear.

## Final acceptance (baseline pass-004)
- Bank 5 $8244 (phys 0x14254, 1 byte) is now region 607, kind Data, provenance Manual, label
  b5_ManualFallbackByte_8244. This is a user-directed manual fallback for the last residual
  bytes, not evidence: the byte's meaning is unknown, it would decode as RTS right after the
  JMP that closes BuildingMaze's input loop and may be an unreachable routine end, and no
  reference, consumer or fetch was found (L-013). The Round 2 item above is superseded only in
  classification; the code-vs-data ambiguity itself is unchanged. No further research was done.
- New sound constants are named from their call sites only (not checked by ear): SFX_MAZE_STEP
  "probably a footstep", SFX_SPLITTER_HIT / SFX_PHASED_HIT / SFX_LOCK_ON / SFX_KEY_USED /
  SFX_PAUSE / SFX_HEALTH_UP by the event that requests them. SND_STREET is the AreaMusicTable
  entry for the street; it is also requested on every area entry and on the grid-maze boss
  entry regardless of AreaType. SND_BOSS ($03) doubles as the grid-maze area tune.
- Intro/scene ids $1E, $1F, $20 and the single-use scene palette/CHR-set ids stay numeric: they
  are only "the id this scene requests here", already explained by the routine headers.
