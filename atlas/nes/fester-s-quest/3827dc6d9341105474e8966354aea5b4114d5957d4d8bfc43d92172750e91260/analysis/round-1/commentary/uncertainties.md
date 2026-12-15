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
