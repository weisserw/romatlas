# Final acceptance (commentary editorial audit), checkpoint pass-005

- **Status: TERMINAL INCOMPLETE, not ROM-complete.** 262158 of 262160 bytes are classified (100.00% rounded). Map, state, ROM and toolkit are unchanged; this pass changed commentary only.
- **Audit:** `commentary.py audit` returned ok=true with byte_identical=true. reviewed_regions = 1194/1194, reviewed_units = 1136, editorial_audit = reviewed. Results are in commentary/audit.json.
- **Verification:** the audit ran a fresh rebuild, and the linked ROM matches input/game.nes (sha256 3685ced5...09f6). Results are in commentary/verification.json. source game.asm sha256 is 9b75b629...d6f3.
- **Reading copy:** commentary/reading-after.asm was refreshed by the audit.
- **Changes** (notes in commentary/notes; built with `cmt.py build`, then `review.py`; `cgaps.py summary` shows all counts at zero):
  - L-018:
    - 8:$9FEB Type0AObjectScript is decoded as: sound $22, animation 0, wait until ObjAnimTimer reaches $10, then delete.
    - 11:$AFEB SpawnPlayerEffect is called on the powered-up touch kill and on form loss. It also marks the spawn-list entry as used.
    - 11:$AFA5 KnockMountOff no longer says "fleeing mount object"; it now names the type $0A effect.
    - 11:$AD54 @ProjectileTypeOneHit: type 1 is the returning weapon and the axe is type 0. Script step 1 stops any further hits.
    - The bank 4 maps at $91EA/$91C5 and the bank 5 bytes at $9669/$9680 are described as leftover maps that no area selects. The notes do not claim they are unused.
    - leads.json L-018 is now marked done.
  - Q3: the StageSkipRoomFixedObjects records are listed, and the $C2 pair is "probably" the hearts. Q4 (naming areas) was not applied, because the 19 previews do not map one-to-one onto the 96 area records.
  - Round-4 editorial list: rechecked, and every item was already resolved in round 5. These were the 8:$8F33 domain, HighType $80-$D7, the TitleLogo/HighType split, IdleObjectScript, the bank 0-5 split notes and VramScripts index 6.
- **Remaining explained unknowns:** 15:$F65E (phys 128622) and 15:$FFDC (phys 131052). Each is a lone $60 with no producer, and both stay unclassified (see round-005-redirect.md, Rejection review).
- **Limits:** the audit does not judge prose quality. No toolkit issues were found.

---

# SUPERSEDING SECTION: final acceptance, checkpoint pass-006 (round 6)

Everything above describes pass-005 and is kept as history. The current status is:

- **Classification:** 262158/262160 bytes evidence-backed, 2 bytes user-authorized Manual fallback, 0 unknown. The map has no
  unknown bytes, but 15:$F65E [128622,1] and 15:$FFDC [131052,1] are not proven. Their meaning is unknown (analysis/residual-fallback.md).
- **Map:** pass-006, sha256 9258a530d354bea6137656383a6f16ef52f54f736b11a70ab701208a202e66e4.
- **Audit:** ok=true, byte_identical=true, 1194/1194 entries reviewed, 1136 units, editorial_audit reviewed (commentary/audit.json).
  game.asm sha256 is f66010d1d742e053b970246c0092898878e3bd3c9a12071ffd52b10a9a4f13d1.
- **Review basis:** all code of banks 10-15 and the RAM notes were read in full in the accuracy pass; data banks 0-9, tables, object
  scripts, sound data and CHR keep carried credit and a spot review. 994 entries match round 5, 200 differ, 0 were dropped.
- **Source changes vs round 5:** comments and symbol names only (52 global symbols renamed); instructions, operand values and data match.
- **Remaining limits:** one read by one reader, so isolated wording errors may remain, mostly in the parts not read in full. Object and
  scene identities that the code does not settle are listed in commentary/uncertainties.md.
- **Handoff:** analysis/handoffs/round-006-commentary.md.
