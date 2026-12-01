# Round 6 redirect handoff (Cowboy Kid, NES MMC3) - attempt r06-a

Status: COMPLETE. Recommendation: **one final, commentary-only correction cycle for L018**
(0 bytes, no map change needed). After that the workflow is **terminal**: whole-ROM
classification is complete, and the rejection review below leaves no avenue with a credible
prospect.

## Checkpoint and scope
- **Input:** pass-006. It is 100.00% classified (524304 / 524304 bytes; the unknown complement
  is empty). The commentary gate is met: round-06-commentary.md, audit ok.
- **Bytes:** 0 proposed, so none accepted.
- **Research directory:** analysis/redirect/r06-a/. All of it is ROM read-only.
  - tools/entries.py: entry records and stage exit tables.
  - tools/f2scan.py: which scripts reach F2. It reuses the r05-a decoder.
  - tools/f2ctx.py: 6-byte records that select F2 scripts. This scan is unbounded and contains
    overlap artefacts. Only $B8D1 and $BA49 are verified, via bounded page tables and runs.
  - tools/f2read.py and tools/f2census.py: what F2 reads for each search-mode entry.
  - tools/emu.py, tools/f2run.py and tools/f2run2.py: the bounded runtime tests.
  - Outputs: entries.txt, f2scan.txt, f2read.txt, f2census.json, f2ctx.json, f2runs.txt.
  - Two cited screenshots in scratch/, plus the leads/scenarios .before copies.
- **Changes:** only leads.json (L018 and the pass record), scenarios.json (S32 added, S31
  updated) and this record. Map, state, source and toolkit are untouched. input/game.nes is
  unchanged (sha256 f020fe86...). The emulator servers are stopped. Disk is about 1.8 GB free;
  r06-a is about 200 KB.
- **Housekeeping:** I deleted a regenerable `__pycache__` folder from r05-a/tools.

## F2 question: resolved, with no classification impact
**Static facts** (source plus ROM):
- **ExitSearchMode is per-entry.** LoadEntryRecord loads it from byte 1 of the entry record;
  141 entry records have it nonzero. It is a 1-based **fixed list selector**, not a layout
  flag: FindExitRecordsForPage reads the row's second table (Var82*4+4) and indexes it by
  ExitSearchMode-1 instead of by the player's page.
- **What EvtCmd_F2_TakeExit (28:$8DA7) does:**
  1. It calls FindExitRecordsForPage and **ignores the result**.
  2. It takes the **first** record of the list, with no cell match: byte 2 gives EntryPointId
     and byte 3 gives AreaEntryId.
  3. It enters with TransitionMode1, i.e. AreaEntryMode 1.
  4. As a result, the destination's ReadAreaEventAndSpawnList **does read bytes 4/5** after
     that first record, even in search mode.
- **Where F2 occurs** (f2scan): stage-6 scripts 1 and $0F, and interior script $12.
  - Script 1 runs in area $71 (entry $8C, ExitSearchMode 2), entered through record $B8D1.
  - Script $0F runs in area $7A (entry $1F, ExitSearchMode 1), entered through record $BA49.
- **What the search lists hold** (f2census):
  - **Most lists:** a 4-byte record `00 00 ep dest` followed by $FF. F2 then reads byte 4 as
    $FF (no script) and byte 5 as the first byte of the next list (the spawn list).
  - **Stage-6 list $BA50:** holds a **6-byte-format** record (`FD FD 27 34 10 3E`, then $FF)
    that gives F2 a real script ($10) and spawn list ($3E).
  - **Stage-6 list $BA57** (area $79) is also 6-byte-format.

**Observed** (artificial warps, details in f2runs.txt / scenario S32):
- **Entry $1F:** script $0F → F2 → ExitRecordPtr $BA50 → entry $34 (area $79) with
  AreaEventScript $10. Spawn byte $3E; AreaSpawnListId reads $3D after the load.
- **Entry $8C:** script 1 → F2 → $B8DD → entry $7D (area $62) with script $FF and spawn $00.
  The area loaded normally.
- **Negative control:** from the stage-7 snapshot, FindExitRecordsForPage failed (other player
  slot state was not $E0/$01). F2 reused the stale record and the area looped back into itself.

**Conclusions:**
- **Round-5 conclusion.** It is still correct for SearchAreaExit: a search-mode match uses
  stride 4 and enters with mode 2 without reading bytes 4/5. Its general claim that bytes 4/5
  are never read in search mode is **wrong for F2**.
- **Classification boundaries: none affected.**
  - Every byte F2 can read lies inside the already-classified generic Data region 29:$AE6A-$BF39.
  - The script ids read ($10, $FF) fall inside the bounded Stage6EventScriptPtrs domain.
  - No table extent depends on these reads, so L017 and all earlier extents stand.
- **Current source is substantively wrong here**, which is why I made this a ready lead
  (**L018**). The ExitSearchMode symbol says "no event/spawn bytes", and the SearchAreaExit,
  StageExitTables and uncertainties text state or imply that F2 cannot read bytes 4/5.
  EvtCmd_F2_TakeExit has no header comment. The recipe is in leads.json L018. Disassembly
  needs no map change; commentary rewrites those comments and closes the uncertainty item.

## Rejection review of remaining avenues (closing; premises re-checked against r05-a artifacts)
- **Generic remainders** (16:$9429-$9774, 15:$A159-$AE5D, 15:$B69C-$BFFF, 12:$88CB-$8A54) and
  the exit-table region 29:$AE6A-$BF39:
  - Decisive artifact: r05-a blockext2.json, which shows exact tiling up to these bounds.
  - All are classified Data. No code evidence conflicts.
  - A finer structure claim (for example per-stage exit tables) would need bounded page counts.
    Stage 1's row and page tables overlap, so the lowest target cannot bound them (r06-a
    entries.txt). This would be semantic refinement only, with no classification gain.
  - Outcome: no proposal.
- **Stubs 30:$CB82, 17:$B3A8, 17:$B9BD** (0.6-confidence code):
  - Decisive artifacts: r01-a xref, zero fetches in all coverage files, and the r04-a word scan.
    These rule out only a missed table-driven caller.
  - The competing reading, data, has no support: the bytes are idiomatic exits and nothing
    reads them.
  - Nothing new from F2. Outcome: classified either way; no discriminating test exists.
- **18:$992F pad byte:** generic data behind a JMP. Unchanged.
- **D6 no-match fallback ($C9), interior id $2C, area $AB role, text character codes:**
  these are semantic questions. The scripts do not reach the D6 fallback, and none of the four
  bears on a code/data or extent decision.
- **S31, stage-6 bosses:**
  - Now partly visited through S32: Var82 $0E rooms $7A and $79.
  - The boss fights need further room or BossPhase contracts, and no structural question
    depends on them. Deferred.
- **Naming backlog** (about 2500 control-flow local labels, about 620 raw RAM operands): the
  audit accepted these as limitations. Renaming them without new semantics would invent
  meaning. L018 adds the only new semantics.

## Recommendation
1. **Disassembly:** no-op validation. Optionally reword the 29:$AE6A region comment, then make
   a byte-identical checkpoint.
2. **Commentary:** apply L018 (ExitSearchMode, EvtCmd_F2_TakeExit, SearchAreaExit,
   FindExitRecordsForPage, StageExitTables, ReadAreaEventAndSpawnList, uncertainties), then
   verify and audit.
3. **Then terminal.** No further redirect research is warranted unless commentary review finds
   new evidence.
