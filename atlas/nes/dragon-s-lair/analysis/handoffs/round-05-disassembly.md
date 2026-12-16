# Round 5 — disassembly handoff (pass-005)

Status: **done** (narrow pass). Every byte is classified, but the ROM is not declared complete: the commentary for
the changed regions and the final editorial audit are still to do.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

## Scope
- **Input:** map pass-004 / commentary-005, plus analysis/handoffs/round-04-redirect.md and analysis/redirect/r04-a/.
- **Changes:** map region evidence and boundaries only. No Code/Data kind changes and no gameplay runs.
- **Script:** traces/round-05/scripts/apply_pass005.py. It runs a dry check by default; `--apply` was used.
- **Outputs:** apply_pass005.out, changed_regions.tsv (with the new region ids) and counts.out.

## Checkpoint and verification
- `map.validate` passed.
- Map saved to analysis/state.json and exported to maps/current.json. maps/current.json is byte-identical to
  maps/pass-005.json.
- Checkpoint **pass-005**: ok=true, byte_identical=true.
  - Map sha256: efe730a67d78cb74eb7a173706dfec00da04b5acadc9688705574ce84f099491
  - Verification report: analysis/pass-005-verification.json
  - Generated source: generated/pass-005
- input/game.nes is unchanged (sha256 636a3110...).
- Region count went from 1040 to 1059. Code is 26695 bytes and data is 104393 bytes; per-bank counts are in
  analysis/progress.md.

## Leads
- **L-032: verified and applied.**
  - I re-ran item_walk.py and strip_walk.py; the output is identical to r04-a.
  - The source confirms the consumer: CollectItem_Finish and RevealItem both call MapBank6, then DrawItemTiles,
    which reads (SrcPtr),y for y=0-3.
  - All 73 distinct item quad pointers fall inside the labelled item tables, and none falls in the generic residue.
  - The optional artificial L3 read watch was not run.
- **L-033: verified and applied.**
  - hit28_rewalk.py output is identical to r04-a.
  - PairFound's -4 step is confirmed in the source.
- **L-034: map part applied; the commentary part is still ready.**
- No new leads.

## Changed regions (for commentary)
Physical offsets and lengths are in traces/round-05/changed_regions.tsv.

**Bank 6, formerly region 2546 ($81E2-$84C1):**

| Range | Label | Confidence | Notes |
|---|---|---|---|
| $81E2-$825E | (none) | 0.8 | LevelDescPtrLo/Hi + LevelDesc0-7. The wrong "lists they point to" claim is corrected; the old evidence is kept as "Previously". |
| $825F-$8286 | **ItemRevealTilesL1** | 0.9 | Slot table indexed by record; slots 1/3/6/8 unreferenced |
| $8287-$82AE | **ItemCollectTilesL1** | 0.9 | |
| $82AF-$82B4 | generic | 0.8 | No known reader |
| $82B5-$82C4 | **Lvl1StripRowsA** | 0.9 | |
| $82C5-$82CA | generic | 0.8 | No known reader |
| $82CB-$82D8 | **Lvl1StripRowsB** | 0.9 | |
| $82D9-$82FC | **ItemRevealTilesL2** | 0.9 | Slots 3/5/6 unreferenced |
| $82FD-$8304 | generic | 0.8 | |
| $8305-$8330 | **ItemCollectTilesL2** | 0.9 | |
| $8331-$8390 | **ItemRevealTilesL3** | 0.9 | 12 interior slots unreferenced |
| $8391-$8398 | generic | 0.8 | |
| $8399-$83FC | **ItemCollectTilesL3** | 0.9 | |
| $83FD-$8403 | generic | 0.8 | |
| $8404-$840F | **ItemCollectTilesL5** | 0.9 | Includes the blank quad $840C used by levels 0 and 5 |
| $8410-$84C1 | (none) | 0.8 | HubWallRows, HubPanelTiles, start of PpuRowData |

- The strip-row reads were observed only in the **artificial** level-1 warp (rw_b6_L1.json). The map evidence says
  so and does not claim natural reachability.
- The generic regions have no known reader. They are not claimed to be unused.

**Bank 5, formerly regions 3316-3319:**

| Range | Label | Notes |
|---|---|---|
| $8878-$8879 | generic | |
| $887A-$8885 | **Hit28SpotsLevel0** | |
| $8886-$8887 | generic | |
| $8888-$898B | **Hit28SpotsOther** | |

- The code immediates at $C718/$C723 now point to label+2.

**Bank 4, formerly region 2437:**

| Range | Label | Notes |
|---|---|---|
| $9292-$92DF | **Lvl1StripFrames** | 26 records |
| $92E0-$92E1 | generic | |
| $92E2-$9306 | **Lvl1StripScriptA** | |
| $9307-$9331 | **Lvl1StripScriptB** | |
| $9332-$934E | step lists | Unlabelled in the map; commentary already names StepList_9332/9339/9341/9348 |

**Bank 6, region 2536:** the label changed from Bank6_Entry8029 to LevelIntroScreen (the same name the notes use).

## Commentary to-do (L-034 and related)
- **CollectItem record-layout doc:** the 9-byte record is +0/+1 X, +2 Y, +3/+4 reveal pointer, +5/+6 collect
  pointer, +7 attribute bits, +8 kind.
- **Bank-6 notes:**
  - Replace the "no consumer was found" note at LevelDesc0 with the item/strip roles.
  - Document the new tables.
- **Lvl1_StepStripA / Level1ColumnUpdate:** the bank is now traced (bank 6, artificial watch).
- **Hit_Class28_Special doc:**
  - Entries are [VRAM, X limit] from base-2.
  - Symbolize the immediates as Hit28SpotsLevel0+2 and Hit28SpotsOther+2.
  - Replace the two "unreferenced 4-byte record" notes with notes on the 2-byte words.
- **Duplicate-label risk:** check that the new map labels do not clash in annotate.py; it raises an error on
  duplicate names.

## Toolkit
No toolkit issues were found this pass. See analysis/toolkit-issues.md; TK-006 from r04-a still applies.
