# Commentary uncertainties

(Round 4 revision, checkpoint pass-004.  Earlier copies: analysis/round-01/commentary/,
analysis/round-02/commentary/ and analysis/round-03/commentary/uncertainties.md.)

- Pair hooks called by number from fixed code ($80xx entries of the mapped pair): many are
  named from their bodies; the fixed-bank call sites keep raw $80xx operands because the
  mapped pair is not fixed statically at those sites.  CheckStageTimeUp -> $8075 is resolved
  (round 3): an artificial time-up run reached JT_GameOver in pair $0E.
- AreaMusicOrKind ($F4): used as an area-kind selector (2 = scripted walk areas, 3 = menu-like,
  8+ = no enemies/shops); a music meaning is not confirmed.
- Stage timer (resolved in round 2): StageTimerDigits $06A8-$06AB are m:ss digits counted
  down once per second (CountdownTimer reload 60; 9/5/9 cascade); stage 1 starts at 10:00.
  The round-1 name CheckAllPlayersOut for bank 31 $F15F was wrong: it tests these digits
  and is now CheckStageTimeUp.
- ItemFlags bits: 3 auto-revive, 4/5 warp items, 1/2 protection timers ($06FA/$06CB); other bits unknown.
- LadderCellId ($06E9) and the "ladder" routines in bank 26 are named from cell-matching logic;
  the in-game object may be stairs or another climbable feature.
- Boss identities per stage are by StageNumber/room only; no visual confirmation.
- pass-002 code with no known caller (structural classification only; reachability not
  claimed): names describe the mechanics.  Tentative purposes: StageClearToArea40 (18:$869F,
  stage-clear exit to area $40), MergeAttributeRect (30:$D4A1, buffer layout inferred from the
  code alone), RideSlowSpeedCheck (16:$82D5), ReloadAreaVar82Down/Up (28:$8105/$810A,
  probably debugging leftovers), EvtGotoPageExit8 (28:$8EA6, not in the event command table).
  Several fragments have no known path into them (named *_Unreached or described as unreferenced); dead code is not claimed.
- 18:$992F is a 1-byte padding byte skipped by the preceding JMP (decodes as RTS; not code).
- ExitFreeze ($07EE) is named from its few readers and writers.  $0139 is resolved (round 3):
  FramePhase, stepped 0..3 by UpdatePlayers; bit 0 alternates the enemy AI step.
- Local branch labels: ~2,500 labels in the earlier banks are derived from the local control
  flow (Call<Routine>, Check<Var>, Set<Var>To<value>, Ret<value>, Loop, Next ...).  They are
  accurate descriptions of the branch target, not invented game meanings; hand names exist
  where a branch has a clearer game role (e.g. JumpStageMachine, UpdateEnemies, bank 10/16-23).
- Data tables named <Reader>Data<n> are named after their consuming routine; record layouts
  are explained where established, otherwise the table stays generic.

## Round 3 (lead L012 / L011 facts applied)
- ItemCount ($06A2) is now KeyCount (GiveKey/UseKey, formerly GiveItemLevel/TakeItemLevel): a
  locked exit (record flag bit 7) needs it nonzero, and the stage-8 key pickup raises it.  The
  shop and pickup-reward paths call the same routine, so they are assumed to give keys too.
  This was not checked visually for every source.
- AreaSoundA ($04D9) is now AreaEventScript: it indexes the stage's event script pointer table
  (LookupEventScriptPtr), $FF = none.  No sound use was found.  The related routines were renamed
  too: ReadAreaHeaderSound -> ReadAreaEventAndSpawnList and LookupSoundPointerB ->
  LookupTextScriptPtr ($04E2 is probably a message id).
- Area kind 7 = boss arena ($2D, $3C, $51, $88).  The arenas for stages 2/4/5 were reached only by
  artificial warps using the exit-record entries $3D/$52/$68 (StageExitTables).  The stage-5 tent
  fight did not start, so its entry contract stays unknown.  (Resolved in round 4, see below.)
- Stage 8 (StageNumber 7): SeqTimer bit 4 = pitfall off.  The static writer is EvtCmd_F9 $10 in
  event script 9 (pair-8 $AA6E).  Which natural action runs script 9 is not tied down (the
  locked-door entry $B9 is a candidate).  (Resolved in round 4, see below.)
- Stage-8 event scripts: only the pointer table ($A9EB, 16 words) and the script start addresses
  are labelled.  Script ends and the remaining bank-17 area data stay generic.  (Script block
  bounded in pass-004, see below.)
- PushPlayerThroughGate's purpose (pulling the lagging player into the final room) is inferred
  from the code.

## Round 4 (pass-004 L014 splits, lead L015)
- AreaRecordPtr ($D3) was a wrong premise: there is no "area header record" behind it.  It is
  ExitRecordPtr, written only by FindExitRecordsForPage (page list start) and SearchAreaExit
  (record step).  After a transition it still points at the exit record used to enter, and
  ReadAreaEventAndSpawnList reads bytes 4/5 of that record (destination event script and spawn
  list).  Open detail: in the 4-byte ExitSearchMode layout bytes 4/5 would belong to the next
  record; when that mode is active at a transition was not examined.  (Resolved in round 5, see below.)
- Stage-5 tent fight (resolved): exit record $B741 (entry $68) carries script $0D, which chains to
  dialogue $0F and runs EvtCmd_DE_StartBossPhase.  An artificial warp that also set ExitRecordPtr
  to $B741 started Boss5Init (round-3 redirect run s5a).  The earlier failure came from a stale
  ExitRecordPtr.
- Stage-8 pitfall off (resolved): exit records with byte 4 = 9 (entries $B9 and $BD) start script
  9, which waits for a player in a screen box and then sets SeqTimer = $10 (run p8b, after a door
  warp to entry $B9; the locked-door walk itself was not replayed).
- Event-script blocks of stages 3, 4, 5 and 8 are bounded (pointer table, contiguous script
  block).  Only the start of each text-script pointer table is known; its length and the
  rest of those regions stay generic.  (Text tables bounded in pass-005, see below.)  The stage-3 script $0D has the boss-trigger shape, but
  the exit record or handler that uses it was not identified.  Entries 0, 1, 5, 6, 8 and 9 of
  ObjectPairTable do not have the clean layout and are not labelled.
- F4 ... F7 script sequences are read as message boxes (EvtCmd_F4/F7 start the message effect);
  the message bytes between them are not decoded.

## Round 5 (pass-005, lead L016)
- Text-table lengths (resolved): the text pointer tables of stages 3/4/5/8 have 30/17/28/27
  words.  The lowest target is the table end, every word points at a $80-preceded string
  start, and the message ids used by the bounded scripts stay inside the table.  The string
  blocks are labelled (Stage{3,4,5,8}TextStrings; stage 5 crosses the bank-16/17 seam).  Shared
  strings: stage-4 word 14 uses the last stage-3 string ($BC77), and stage-5 word 15 and stage-8
  word 12 use SharedTextString (bank 16 $99D3), which has the same bytes.  $04E2 is now MessageId
  (event-script bytes < $D0 and EvtCmd_D7's argument).  The character codes inside the strings
  are not decoded.  ObjectPairTable entries 0, 1, 5, 6, 8 and 9 are still unlabelled.  The data
  around $99D3 and after the stage-5/8 strings stays generic.
- Exit-record bytes 4/5 under ExitSearchMode (superseded in round 7, see below; still true for
  the SearchAreaExit path): a match in 4-byte mode sets
  AreaSpawnListId = $FF and AreaEntryMode 2.  ReadAreaEventAndSpawnList skips the record reads
  in mode 2, so bytes 4/5 are never read on that path.  Only EvtCmd_F2_TakeExit (mode 1) could
  read them, and F2 does not occur in the bounded scripts of stages 3/4/5/8.  Checked in
  source; it was not exercised at runtime.
- The F4 ... F7 message sequences are now partly decoded: their bytes < $D0 are MessageId
  values.  The CheckActorCommand special case (id 0 in area kind 9 starts event script $14) is
  described from code only.

## Round 6 (pass-006, lead L017)
- Remaining script/text tables (resolved): ObjectPairTable entries 0, 1, 5, 6, 8, 9, 10 and 11
  are now labelled with exact extents: Stage1/2/6EventScriptPtrs, ...EventScripts,
  ...TextScriptPtrs and ...TextStrings; Stage7EventScriptPtrs/Stage7EventScripts (one script,
  no text table of its own); Interior* (bank 15, entry 8); Entry9* (area $AB); Entry10*
  (special screens); and StageMapTextLists/StageMapTextListData/StageMapTextPtrs/StageMapTexts
  (bank 12, entry 11 = stage clear, shared with DrawStageMapText).  The round-4/5 items
  "entries 0, 1, 5, 6, 8 and 9 are not labelled" are closed.
- 16:$99D3 is stage-1 message 3 and is now labelled Stage1Msg03_SharedText (was
  SharedTextString).  Stages 2/5/6/8 and entry 9 reuse it.
- Interpreter facts checked in source: E7 is "sel posA posB" and reads the positions only for
  sel 0-3; E8 and FA take one argument; DF id,mode with mode other than 2 ends the script
  (mode 1 chains to script id); PlayersSelectButtons_ShopJump14 sets script position $14 in
  area kind 9.  Three single $FF bytes after a halting DF (16:$9AAB, 16:$9ABD, 17:$A463) are
  never read on a decoded path.
- Caveat (not reached): when EvtCmd_D6_PickActorByEntry finds no EntryActorTable match it uses
  the byte after the $FF terminator, the opcode $C9 of RunPlayersSelectScreen, as MessageId.
  That id is beyond every text table.  The bounded interior scripts do not reach this case.
  Interior text id $2C has no known user.
- E8's stage-2 ending condition (done once neither player is above the Y limit) is read from
  code; its gameplay meaning is not checked at runtime.  The game role of area $AB (entry 9) and
  of the single entry-10 message is not established.
- EvtCmd_F2_TakeExit occurs in the stage-6 and interior scripts (a bounded static decode with
  the r05-a decoder).  The round-5 note that F2 cannot read bytes 4/5 of a 4-byte exit record
  therefore depends on ExitSearchMode being clear when those scripts run; this is not checked.  (Closed in round 7.)
- Still generic, with boundary notes: 16:$9429-$9774, 15:$A159-$AE5D, 15:$B69C-$BFFF (starts
  with a word list) and 12:$88CB-$8A54.  Text character codes are not decoded.

## Round 7 (pass-006, lead L018)
- ExitSearchMode is not a layout flag.  LoadEntryRecord loads it from byte 1 of each entry
  record (141 entries nonzero), and FindExitRecordsForPage uses ExitSearchMode-1 to pick a fixed
  list from the row's second table instead of a list by screen page.  Checked in source.
- EvtCmd_F2_TakeExit ignores whether FindExitRecordsForPage found a list, takes the first record
  without a cell match and enters with AreaEntryMode 1, so the destination reads bytes 4/5 after
  that record.  The round-5 claim "bytes 4/5 are never read" holds only for SearchAreaExit.
- Observed only in artificial warps (redirect r06-a, scenario S32): entry $1F (area $7A) script
  $0F -> F2 -> list $BA50 -> entry $34 (area $79) with script $10; entry $8C (area $71) script 1
  -> F2 -> list $B8DD -> entry $7D with no script ($FF terminator) and the next list's first byte
  as spawn list; a failed lookup reused the stale record and re-entered the same area.  Whether
  normal play reaches these scripts with the other player slot in state $E0/$01 was not checked.
