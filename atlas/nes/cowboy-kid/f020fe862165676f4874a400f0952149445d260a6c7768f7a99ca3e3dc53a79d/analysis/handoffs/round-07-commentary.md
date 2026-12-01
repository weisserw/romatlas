# Round 7 commentary handoff (Cowboy Kid, NES MMC3) - pass-006

Status: COMPLETE. No new checkpoint this round; commentary stays synced to pass-006 (100%
classified). L018 is applied, a fresh byte-identical verification passed, the reading copy is
refreshed and the final editorial audit passed.

## Scope
Commentary-only correction of the exit-search contract (lead L018, 0 bytes). Edits go through
commentary/notes/ (bank17, bank28, bank29, bank31a, ram) and `tools/annot.py build`/`review`.
I checked each claim in code first, and checked the stage-6 list bytes ($BA50, $B8DD, $BA57)
against the ROM.

## Edits
- **ExitSearchMode ($85):** this is byte 1 of the entry record (LoadEntryRecord; 141 entries are
  nonzero). 0 selects the page-indexed lists. N selects fixed list N-1 from the row's second
  table (Var82*4+4). It is not a "4-byte layout, no event/spawn bytes" flag.
- **LoadEntryRecord:** the header now names entry-record bytes 0-2.
- **SearchAreaExit:** the header now lists the skip conditions (including StageNumber 6). Its
  stride-4 / AreaEntryMode-2 path still never reads bytes 4/5. The text that said F2 "could"
  read them is replaced.
- **FindExitRecordsForPage:**
  - Documents the two row tables.
  - Documents the other-player-slot state check ($E0/$01 unless AreaId $41), which fails without
    touching ExitRecordPtr.
  - Corrects the result description: Z clear / A=$FF when found, Z set when not.
- **EvtCmd_F2_TakeExit:** new header. It ignores a lookup failure (and then uses the stale
  ExitRecordPtr), takes the first record with no cell match (byte 2 unmasked -> EntryPointId,
  byte 3 -> AreaEntryId) and enters with mode 1, so the destination reads the next two bytes.
  - For a plain 4-byte record + $FF, that gives no script and the next list's first byte as the
    spawn list.
  - List $BA50 holds a 6-byte-format record (script $10, spawn $3E).
  - F2 occurs in stage-6 scripts 1/$0F and interior script $12.
  - The $BA50/$B8DD outcomes are labelled as observed only in artificial warps (r06-a, S32).
- **StageExitTables and ReadAreaEventAndSpawnList:** these comments now match the above.
- **uncertainties.md:** the round-5 "bytes 4/5 never read" item is marked superseded (still
  true for SearchAreaExit). The round-6 F2 item is closed. A Round 7 section is added.
  questions.md and commentary/progress.md are updated.
- **leads.json:** L018 is marked consumed, with a round-7 commentary attempt.

## Verification / audit
- `commentary.py verify`: ok, byte_identical (game.asm sha256 96b80b99...).
- `commentary.py read`: reading-after.asm refreshed.
- `commentary.py audit` (run once): ok, byte_identical, 1928 regions and 2521 units reviewed,
  editorial_audit true.
- review.json: 16 entries were re-reviewed because the edits changed them. All other entries
  differ only in source line numbers.
- input/game.nes is unchanged (sha256 f020fe86...). The toolkit was neither modified nor rebuilt.

## Remaining open items (not gaps)
- Normal-play reachability of the stage-6 F2 chain ($7A -> $79).
- Text character codes, the area $AB role and interior text id $2C.
- Generic remainders with notes: 16:$9429-$9774, 15:$A159-$AE5D, 15:$B69C-$BFFF,
  12:$88CB-$8A54, plus the bounds of the per-stage tables inside 29:$AE6A-$BF39.
- Accepted limitations are carried over: control-flow-derived local labels, `<Reader>Data`
  tables and raw RAM operands with unknown roles.
