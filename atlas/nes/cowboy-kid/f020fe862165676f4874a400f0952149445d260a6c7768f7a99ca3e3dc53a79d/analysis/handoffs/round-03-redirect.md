# Round 3 redirect handoff (Cowboy Kid, NES MMC3) - attempt r03-a

Status: COMPLETE. Recommendation: one more short cycle (annotation-only disassembly for L014,
then commentary for L015). Not terminal yet. Classification is already 100%, and nothing found
here contradicts the map.

## Scope and checkpoint
- Input checkpoint: pass-003 (100.00% classified, 0 unknown, verified byte-identical).
  The commentary gate is met (round-03-commentary.md, audit ok).
- Research is in analysis/redirect/r03-a/:
  - tools/: emu.py, run.py, p8.py, s5probe.py, scanexits.py, exitscript.py, scripts.py,
    scriptext.py
  - scratch/: 14 MB. Kept snapshots: s5a_end.bin (stage-5 boss fight active) and p8b.bin
    (stage 8 after pitfall-off). Also coverage and frames.
  - leads.before.json and scenarios.before.json
- No map, state, source, ROM or toolkit change. input/game.nes is unchanged (sha256 f020fe86...).
  The configured binary was used through `run.py serve`. All servers I started are stopped.
  Disk is about 1.9 GB free.

## Findings
1. **Corrected premise: the "area record" is the exit record.** AreaRecordPtr ($D3) is set by
   FindExitRecordsForPage and advanced by SearchAreaExit. ReadAreaEventAndSpawnList (31:$E32F)
   reads bytes 4 and 5 of the matched 6-byte exit record: the destination event script and the
   spawn list. The current commentary calls it an "area header record". AreaEnterKind7's
   "other stages keep the area's own script" really means the exit record's script.
2. **Stage-5 boss fight reached (closes the S27 gap).**
   - Why S27 failed: the round-3 warp set $E6/$E9 but left AreaRecordPtr stale, so the game
     read script 0 (dialogue only, ending with F7 FF).
   - The real exit record $B741 (StageNumber 4, entry $68, flags $26) carries script $0D.
     Stage-5 script $0D is ChainScript $0F (the "Rider of the winds" dialogue) followed by
     EvtCmd_DE.
   - Rerun s5a: the same warp plus $D3/$D4 = $41,$B7. The background drew correctly (the
     tent interior). BossPhase went 0 -> 4 by frame 100 (Boss5Init). The mounted boss
     attacked and the player lost health (s5a_1.png, s5a_2.png).
   - Coverage: 8545 unique offsets, 362 of them new. All are in Code, and none is in a stub.
     6 Static regions, including Boss5Update 22:$8DE1, have no L013 note yet
     (scratch/s5a_newcov.json).
   - Side fact: entry $9D -> area $76 (CheckStageEventAreas increments BossPhase) belongs to
     the StageNumber 5 exit table, not stage 5.
3. **Stage-8 pitfall-off natural trigger identified and exercised.**
   - Exit records whose byte 4 is 9 start script 9:
     - entry $B9 from Var82 $12/$13, page 3, cells $08/$09. Flags $AD (locked) or $2D.
     - entry $BD from Var82 $15/$16, page 5.
   - What script 9 does:
     - EvtCmd_DB waits until a player is in the box X $88±$18, Y $70±$10 (area $87, the
       machine room).
     - Then: dialogue, D0 05, BG CHR animation, more dialogue.
     - Then EvtCmd_F9 00 10 sets SeqTimer to $10.
   - Run p8b: a door warp to entry $B9 using record $BF15, then walking up into the box.
     SeqTimer went 0 -> $10 at script position $38, and the script ended at $3A.
   - Together with r02-a WD (SeqTimer bit 4 -> script $0B -> Boss8 fight), this completes the
     chain. Walking the locked-door route with a key was not done, because it adds nothing
     structural.
4. **Stage-8 script extents and the same structure elsewhere (static).**
   - Stage 8:
     - The script table $A9EB holds 16 words.
     - The scripts run contiguously from $AA0B to $AAF5. Each script's last byte is $FF and
       sits right before the next script's start.
     - $AAF6 is word 21 of the pair-8 $8000 table, the text-script table read by
       LookupTextScriptPtr.
   - ObjectPairTable entries 2, 3 and 4 have the same clean structure
     (tools/scriptext.py).
   - Entries 0, 1, 5, 6, 8 and 9 do not: they have null or odd words, $FF inside arguments,
     or gaps. They stay as they are.

## Leads (analysis/leads.json)
- **L014 (ready, disassembly, annotation only, 0 bytes):**
  - Split and label the event-script table, script block and text-table start for entries
    2, 3, 4 and 7, using the contiguity and terminator proof.
  - Replace the "script ends not established" notes in bank 17.
- **L015 (ready, commentary):**
  - The exit-record byte 4/5 contract (AreaRecordPtr).
  - The stage-5 boss trigger.
  - The stage-8 script-9 pitfall-off trigger.
  - Mark both uncertainties resolved.
  - Optionally, the L013-style evidence note for the 6 regions.
- **L011:** attempt appended (stage-5 gap closed).
- Scenarios: S27 is now visited. S28 is new (pitfall-off event).

## Rejection review of the remaining avenues
- **Low-confidence stubs (30:$CB82, 17:$B3A8, 17:$B9BD; map ids 1788/1803/1804).**
  - Claim: each is a short code exit with its neighbour's return contract.
  - Decisive evidence:
    - The r01-a xref/checkprop decode: legal, no overrun, no data reader.
    - Coverage: 0 fetches across r01-a, r02-a, round 3 and r03-a (s5a included).
  - This rules out nothing. Lack of execution does not prove padding, and no reader supports
    data.
  - Strongest competing interpretation: dead filler. It has no independent support (no
    uniform fill, no table shape).
  - The bytes are classified either way. There is no new method: a caller search has already
    been done, and a further artificial call would only show mechanics. Keep the round-2
    acceptance.
- **18:$992F 1-byte pad:** a JMP skips this byte, and it decodes as a lone RTS. Generic data
  stays, per policy.
- **Control-flow local labels (about 2500) and raw RAM operands (about 620):** editorial,
  with no structural question. The commentary audit already accepted them as limitations.
  Renaming them in bulk without new semantics would invent meaning.
- **Other script blocks (entries 0, 1, 5, 6, 8, 9):** the contiguity proof fails, because of
  $FF inside arguments and odd or null words. A per-command argument-length decoder would be
  needed. The bytes are already classified generic, so the gain is only labels. This is
  deferred as diminishing.
- **Gameplay:** the title, stage 1 and stage-select starts for stages 3, 4, 6 and 8 are
  visited, as are the bosses for stages 2, 4, 5, 8 and the final room, plus the ending and
  credits. Stage 3/6/7 bosses (RunBossForStage handlers) were not visited in their real rooms.
  This round did not check how much of their handler code was executed. All bytes are
  classified, and no open structural question depends on these visits. The recipe is now general: door warp with the
  matching exit record, i.e. set $D3/$D4 to the record (tools/exitscript.py).

## Recommendation
Run one short cycle: disassembly applies L014 as an annotation-only checkpoint (no byte
change). Commentary then applies L015 together with the L014 labels. After that, final
acceptance can be terminal. No classification gap remains, and no correction lead exists.
