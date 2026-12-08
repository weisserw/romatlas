# Commentary uncertainties

Carried from round 1 (still valid; see analysis/round-01/commentary/uncertainties.md) and
revised in round 2.

- Game meaning of many object types (bank-6 handlers $01-$42 and fixed-bank $35-$41) is
  described mechanically; names like Cart, Spider, Jumper, Thief are behavioural guesses.
- Pickup kinds (PickupCollected): money/health/extra life/invincibility effects are
  mechanical; which sprite is which item is not confirmed at run time.
- HUD: $0320 record = money digits, $0330 record = second HUD line; exact on-screen meaning of
  the second line and $0361 (assumed lives digit) unconfirmed.
- LayoutWidth/LayoutHeight ($2A/$2B) naming inferred from use (LayoutHeight acts as the number
  of pages per section row).
- Sub-maps 6-8 and the ending (FinalSequence, ShowEndingScreen, bank-5 ending scripts) were
  only reached under artificial state; roles inferred. LandGfxBankTable gives bank 0 for map 6
  although bank 0 holds only CHR pages at $B300-$BFFF; map 6 presumably never uses the
  metatile lookup (unresolved).
- Sound driver channel-record fields (+$09, +$10, envelope details) partly unresolved; the
  individual sound streams are not delimited (only header pointers are known).

Round 2:
- RespawnRequest ($7E, formerly PlayerDying): codes $80-$86 come from ObjType2F door objects
  and restart at camera preset n; read as door warps from HandleRespawn's mechanics. Code $85
  (scroll lock + music 6) is probably a boss-room entry; not observed.
- VerticalSectionScroll step routines: the mechanics (row build, staged second half, neighbour
  half-rows into nametable $2000) are established statically; the purpose of the neighbour
  rows (keeping off-screen pages valid) and SectionStepSecondHalfUp's row-7 case are inferred.
- Uncalled static code (no caller found): DisableNmiOutput/EnableNmiOutput, FillRamPages,
  JumpTableInline, SetObjSpeedYFromTable, EndTask/EndCurrentTask (confidence 0.8) and
  LatchSlideFromJoypad (0.6). Possibly unused leftovers.
- ObjSpeedTable holds one word; the bank-6 caller at $ACEA indexes entry 1, which overlaps the
  first bytes of the next routine ($F332). Intent unresolved.
- Bank 5 FramePtr entries pointing at RAM $04C0 (4 entries) and bank 4 block $B840-$B887 (an
  unreferenced 72-byte record) have no established role.
- $FFEC-$FFF9 (14 bytes before the vectors) and bank 3 $8512-$8513 (unknown) have no consumer.
