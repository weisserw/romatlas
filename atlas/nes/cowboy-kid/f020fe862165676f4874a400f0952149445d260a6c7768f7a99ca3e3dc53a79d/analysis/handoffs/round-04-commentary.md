# Round 4 commentary handoff (Cowboy Kid, NES MMC3) - pass-004

Status: COMPLETE. pass-004 is 100% classified. Current source is readable, a fresh
byte-identical verification passed, the reading copy is refreshed, and the final editorial
audit passed.

## Sync method
- pass-004 changed only Data region boundaries in banks 3/16/17 (L014) and the evidence text of
  6 Code regions. commentary.py has no rebase (TK-004), so the round-3 route was reused:
  1. The round-3 commentary was moved intact to **analysis/round-03/commentary/**. That subpath did
     not exist; the round-3 research files there (l013-regions.json, scratch/, tools/) are untouched.
  2. `commentary.py prepare` on pass-004: byte-identical, 1894 regions.
  3. notes/, tools/annot.py, uncertainties.md and progress.md were carried over. review.json was
     rebuilt by `annot.py review` on the new scaffold. Same-range entries kept their status,
     summary and units. Only 15 entries changed, all through this round's renames.
- annot.py: Round-4 map comments are suppressed (curated `?` notes replace them).
  TextScriptPtrs units cover only the established first word.
- input/game.nes is unchanged. The toolkit was neither modified nor rebuilt.

## Edits (verified against code / ROM tables)
- L014 names, each with .org and notes on format and bounds:
  - Stage3/4EventScriptPtrs, EventScripts and TextScriptPtrs (bank 3; new notes/bank03.txt;
    bank 2/3 banners).
  - Stage5* (bank 16) and Stage8* (bank 17).
  - Stale notes removed: the bank-17 "script ends not established" notes. The old
    region-1856 note no longer exists.
- L015:
  - AreaRecordPtr -> **ExitRecordPtr** ($D3). Only FindExitRecordsForPage and SearchAreaExit
    write it.
  - SearchAreaExit now documents the 6-byte exit record: cells, EntryPointId+flags, destination
    entry, script, spawn list.
  - ReadAreaEventAndSpawnList reads bytes 4/5 of the record used to enter. Its entry-mode 2/3
    behaviour is described.
  - EvtCmd_DE_Set06AC -> **EvtCmd_DE_StartBossPhase**.
  - AreaEnterKind7: other stages keep exit-record byte 4. The local labels _Stage3/_Stage1 are
    now _Stage4/_Stage2 (1-based).
  - Stage-5 tent trigger: record $B741 (entry $68) -> script $0D -> chain $0F ->
    EvtCmd_DE_StartBossPhase. Script $0E is EvtCmd_EC goto $68.
  - Stage-8 pitfall-off chain: exits to entry $B9/$BD (byte 4 = 9) start script 9
    ($AA3A-$AA74). EvtCmd_DB waits for a player in the box X $88±$18 / Y $70±$10 (area $87 in
    the run), then EvtCmd_F9 00 10 sets SeqTimer to $10.
  - Kind8Stage0 is shared by StageNumber 0/6/7.
  - The LookupEventScriptPtr/LookupTextScriptPtr comments are refreshed.
- No old names remain in the source. uncertainties.md has a Round 4 section, and the tent and
  pitfall items are marked resolved. notes/questions.md is updated.
- leads.json: L015 is status verified, with a commentary attempt (consumed). L014 has a
  commentary attempt appended.

## Verification / audit
- `commentary.py verify`: ok, byte_identical. game.asm sha256 8654cae2da59...
- `commentary.py read`: reading-after.asm refreshed.
- `commentary.py audit` (run once): ok, byte_identical, 1894 regions / 2484 units reviewed,
  editorial_audit true (commentary/audit.json).

## Remaining open items (not gaps)
- Text-script table lengths (the $04E2 range).
- Exit-record bytes 4/5 under the 4-byte ExitSearchMode layout.
- The user of stage-3 script $0D.
- Message bytes inside the F4..F7 sequences are not decoded.
- Accepted limitations carried over: control-flow-derived local labels, `<Reader>Data` tables
  and raw RAM operands with unknown roles.
