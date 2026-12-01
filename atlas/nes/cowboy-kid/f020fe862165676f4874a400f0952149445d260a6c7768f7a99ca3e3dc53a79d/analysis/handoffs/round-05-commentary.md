# Round 5 commentary handoff (Cowboy Kid, NES MMC3) - pass-005

Status: COMPLETE. pass-005 is 100% classified. All current source is readable, a fresh
byte-identical verification passed, the reading copy is refreshed and the final editorial
audit passed.

## Sync method (same route as round 4; commentary.py has no rebase, TK-004)
1. The round-4 commentary was moved intact to **analysis/round-04/commentary/**. That subpath
   did not exist before; analysis/round-04/scratch/ and tools/ were not touched.
2. `commentary.py prepare` on pass-005 gave a byte-identical baseline with 1903 regions.
3. notes/, tools/annot.py, uncertainties.md and progress.md were carried over.
   - review.json was rebuilt by `annot.py review` on the new scaffold.
   - Every same-range entry kept its status, summary and units, except 4 code entries whose
     header text was edited this round (SearchAreaExit x2, ExecuteEventCommand,
     LookupTextScriptPtr).
   - All 15 changed or new L016 regions are reviewed.
- annot.py:
  - Map comments are suppressed for regions whose evidence contains "Round-5 L016"; the
    curated notes replace them.
  - Text table and string units now span their whole region; before, the tables covered only
    the first word.

## Edits
- **Text tables.** Stage3/4/5/8TextScriptPtrs now have exact counts of 30/17/28/27 words. The
  string blocks are labelled Stage3TextStrings, Stage4TextStrings and Stage8TextStrings, plus
  Stage5TextStrings (16:$9F5C) and Stage5TextStringsPart2 (17:$A000) across the bank seam.
  The format note covers the $80 terminator and TypeTextStep's control bytes. Character codes
  are not decoded.
- **Shared strings.** The shared string at 16:$99D3 is labelled SharedTextString (stage-5 word
  15 and stage-8 word 12). While checking the ROM I also found that stage-4 word 14 points at
  the last stage-3 string, 3:$BC77, which has the same bytes. This is noted in both places.
- **Tail and remainders.** Notes were added for the bank-3 $FF tail ($BF8A-$BFFF, no reader)
  and for the generic remainders at 16:$9429/$99DF and 17:$A2EE/$AE35. The bank 3, 16 and 17
  banners are updated.
- **MessageId.** RAM $04E2 is now **MessageId**. ExecuteEventCommand stores script bytes < $D0
  in it, and EvtCmd_D7 stores its second argument in it. The ExecuteEventCommand header no
  longer calls these bytes "actor/sound commands". The local label is renamed
  ExecuteEventCommand_StoreRam04E2 -> _StoreMessageId.
- **ExitSearchMode.** SearchAreaExit and ExitSearchMode now document the 4-byte mode, checked
  in source: AreaSpawnListId = $FF and AreaEntryMode 2, and ReadAreaEventAndSpawnList skips
  the bytes 4/5 reads in that mode. Only EvtCmd_F2_TakeExit could read them, and F2 is absent
  from the bounded scripts.
- **Records.** uncertainties.md has a Round 5 section; both round-4 open items are resolved.
  notes/questions.md is updated. leads.json L016 has a commentary attempt (consumed).

## Verification / audit
- `commentary.py verify`: ok, byte_identical. game.asm sha256 0bf9144e8b06...
- `commentary.py read`: reading-after.asm refreshed.
- `commentary.py audit` (run once): ok, byte_identical, 1903 regions and 2490 units reviewed,
  editorial_audit true.
- input/game.nes is unchanged (sha256 f020fe86...). The toolkit was neither modified nor
  rebuilt.

## Remaining open items (not gaps)
- Text character codes are not decoded.
- The text tables of ObjectPairTable entries 0/1/5/6/8/9 are not labelled (low prospect).
- The user of stage-3 script $0D is not identified.
- The CheckActorCommand special case (id 0 in area kind 9) is described from code only.
- Accepted limitations carried over: control-flow-derived local labels, `<Reader>Data`
  tables and raw RAM operands with unknown roles.
