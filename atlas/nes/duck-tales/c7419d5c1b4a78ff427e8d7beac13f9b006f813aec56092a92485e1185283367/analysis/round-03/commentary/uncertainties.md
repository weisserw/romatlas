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
- Sub-maps are maps 7 and 8 only (SubMapRequest is only ever set to $81/$82; corrected in
  round 3 from "sub-maps 6-8"). Map 6 is never selected, so LandGfxBankTable's entry 6
  (bank 0, which holds only CHR pages at $B300-$BFFF) is an unused slot, and
  SubMapSpawnIndex's index-0 byte (the RTS at $DFCE) is never read. The game role of maps 7/8
  is still inferred.
- The ending (FinalSequence, ShowEndingScreen, bank-5 ending scripts) and the boss-treasure
  land clear were observed only under RAM patches (scenarios S05/S08: ending followed to the
  "End." screen; Himalayas treasure -> land clear -> land select). Boss defeat by damage
  (DamageBoss reaching 0) was never observed; that path is static reading.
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
  JumpTableInline, SetObjSpeedYFromTable, EndTask/EndCurrentTask and (raised from 0.6 in
  round 3) LatchSlideFromJoypad, all confidence 0.8. A search of every word/immediate
  encoding found no reference and none executed in recorded runs: reachability is unknown,
  but they are not established as dead. Possibly unused leftovers.
- ObjSpeedTable holds one word; HoppingThief (bank 6, call at $ACEA, A = 1) reads entry 1 from
  $F332-$F333, the first instruction of FindSolidObjectX. Confirmed at run time with an
  injected thief: effective initial speed $00A9 (the $01 stored first is overwritten). Data-in-
  code overlap; whether intended is unknown.
- Bank 5 FramePtr entries pointing at RAM $04C0 (4 entries) and bank 4 block $B840-$B887 (an
  unreferenced 72-byte record) have no established role.
- $FFEC-$FFF9 (14 bytes before the vectors) and bank 3 $8512-$8513 (unknown) have no consumer.
