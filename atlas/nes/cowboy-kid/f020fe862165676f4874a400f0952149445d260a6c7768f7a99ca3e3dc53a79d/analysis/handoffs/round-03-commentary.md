# Round 3 commentary handoff (Cowboy Kid, NES MMC3)

Status: COMPLETE. Every byte is classified (pass-003), the current source is readable, a fresh
byte-identical verification passed, the reading copy was refreshed, and the final editorial
audit passed.

## Sync method
- pass-003 differs from pass-002 only in the evidence text of 238 Static code regions.
  generated/pass-003/game.asm is identical to pass-002. commentary.py has no rebase or sync
  command (TK-004), so the supported route was used:
  1. The round-2 commentary was moved intact to analysis/round-02/commentary/ (historical record).
  2. `commentary.py prepare` was run on pass-003. It was byte-identical, and before/game.asm was
     the same as in round 2.
  3. notes/, tools/annot.py, uncertainties.md, progress.md and review.json were carried over.
     Before any edit, the rebuilt source was identical to the round-2 source.
- review.json kept every review record. Only the `phase1` metadata (evidence) of 238 entries was
  refreshed from the new scaffold.
- input/game.nes is unchanged (sha256 f020fe86...). The toolkit was not modified.

## Edits (all checked against the code)
- L012:
  - $0139 is now FramePhase. UpdatePlayers steps it 0..3. In UpdateEnemies, bit 0 runs slot $40
    (the boss slot) on even phases and the other slots on odd phases.
  - ItemCount is now KeyCount; GiveItemLevel/TakeItemLevel are now GiveKey/UseKey. A locked exit
    (flag bit 7) needs a key; otherwise sound $26 plays.
  - CheckStageTimeUp -> JT_GameOver is confirmed by an artificial run. Time-up ends the game.
  - AreaEnterKind7 is rewritten: kind 7 = boss arena ($2D/$3C/$51/$88). StageNumber is 0-based.
    In stage 8, SeqTimer bit 4 picks script $0A (pitfall) or $0B (Boss8). EvtCmd_F9 in script 9
    sets that bit.
  - AreaA8ExitCheck, PlayerPastA8Gate and PushPlayerThroughGate are documented: the final-room gate
    at page 6, X >= $3A. With two players, the lagging one is pulled through.
  - BossFightCleared's stage-8 ending path is documented: GameState 5, entry $FE.
    EntrySpecialSetup_EntryFE runs script 3, and EntrySpecialSetup_AreaAC handles the
    ending/credits.
  - PauseFlag values are documented.
  - New labels Stage8EventScriptPtrs (17:$A9EB, 16 words; script 8 is null) and Stage8EventScripts
    (17:$AA0B). The surrounding region notes are curated.
- L011: SetStageExitTableData/2 are now StageExitTables/StageExitTablesHi (29:$AF2B). The table
  format (Var82*4+2/+4 lists per mode, per-page lists, exit records with flags&$3F = EntryPointId,
  bit 6 sound, bit 7 locked) and the arena entries ($3D/$52/$68/$BA) are documented. The bank-29
  $AE6A region note is corrected.
- Consistency fixes found while applying these:
  - AreaSoundA is now AreaEventScript (it indexes the event script table).
  - ReadAreaHeaderSound is now ReadAreaEventAndSpawnList.
  - LookupSoundPointerB is now LookupTextScriptPtr.
  - The stale CutsceneScriptPtr comment is fixed.
  No old names remain in the source.
- Q4/Q5 are marked resolved (commentary/notes/questions.md). The matching entries in
  commentary/uncertainties.md are resolved, and a Round 3 section was added.

## Verification / audit
- `commentary.py verify`: ok, byte_identical.
- `commentary.py audit` (run once): ok, byte_identical true, 1888 regions / 2474 units reviewed,
  editorial_audit true (commentary/audit.json).
- commentary/reading-after.asm is refreshed. Source game.asm sha256 7b34fa0c...
- L012 is marked consumed in analysis/leads.json (status verified, round-3 commentary attempt).

## Remaining open items (optional, not gaps)
- The stage-5 tent-arena fight contract.
- The natural trigger that runs stage-8 event script 9 (pitfall off).
- The ends of the stage-8 scripts.
- Accepted limitations carried over from round 2: control-flow-derived local labels,
  `<Reader>Data` tables and raw RAM operands with unknown roles.
