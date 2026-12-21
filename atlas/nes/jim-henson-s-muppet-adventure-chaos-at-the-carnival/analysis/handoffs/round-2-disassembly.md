# Round 2 disassembly handoff

**Result:** ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

## Scope
This was one disassembly pass. It covered:
- Verification and application of the round-1 redirect batch: leads L007-L015, 573 items in analysis/redirect/r1-a/proposals-all.json, plus the 5 L014 residuals.
- Bounded traced gameplay verification across all stages.

Commentary source was not edited.

## Checkpoint
| Item | Value |
|---|---|
| Input checkpoint | pass-001b (66.81%, 43,508 unknown) |
| Output checkpoint | **pass-002**: maps/pass-002.json, generated/pass-002 |
| Internal store | analysis/state.json (exported to maps/current.json) |
| Backup of the pre-apply store | analysis/disasm-r2/state-pass-001b-backup.json |

## Verification
- `python3 run.py checkpoint pass-002` reported ok and byte_identical=true. The report is analysis/pass-002-verification.json, with map sha256 025508177a36d63cee5483771624cd47a9f8fac7697600ebb4fa300317f55234.
- map.validate returned ok.
- Counts:
  - 29,758 code bytes, 15,302 of them Observed;
  - 101,330 data bytes;
  - 1,426 regions.
- Per-bank counts are in analysis/progress.md "Round 2 disassembly".
- Medium (0.6) static confidence covers 1,327 bytes in 119 regions.

## Findings
- **Batch re-checked independently** (analysis/disasm-r2/tools/verify_props.py; manual checks in analysis/investigation.md):
  - No proposal was rejected or downgraded.
  - Medium-confidence items keep 0.6.
  - L014 stray-RTS handling was reviewed against evidence-policy.md: Code only inside code streams, with idiom support; Data between data objects.
- **Kind corrections applied:**
  - FIX-07: bank 8 $956B-$956D changed from Code to Data. It is the space stream table plus an empty stream.
  - CAVE-75/76: the page-cross shadow "Observed data" became Code 91644..91676, followed by the HUD list from 91676.
- **Merges:** existing Observed Data chunks inside the river, maze and space items were preserved. Only the unknown sub-gaps were annotated.
- **Gameplay (R2-* in analysis/scenarios.json; coverage and PNGs in analysis/disasm-r2/evidence/):**
  - All 14,110 executed-opcode offsets (7 new runs plus 4 r1-a files) land on decoded instruction starts in Code regions. No Data is contradicted.
  - New milestone: the Space Ride stage clear and key award. The start snapshot is artificial.

## Unresolved questions
- **L016:** natural reachability and semantics only. This covers:
  - the maze final key;
  - the push boss 256-hit nudge;
  - the natural boss hit (shot aiming contract);
  - NEWS FLASH Start handling;
  - nmiFlags bits 4/5;
  - unreferenced static items.

  None of these block classification.

## Deferred work
- **Maze final level/key.** The r1-a attempt failed, and the missing fact is the item-cell coordinates or the level-link contract. No classification prospect remains, so it goes to redirect if useful.
- **Commentary (L017).** The readability/editorial gate must be re-run on pass-002. Two changes drive this:
  - 634 new regions;
  - the corrections listed in analysis/handoffs/round-1-redirect.md, among them:
    - the VRAM helper $E95B;
    - car goal handler end 37124;
    - cave spawn pointers: 30;
    - Space_ScreenSpawnPtrs: 34 entries;
    - the SFX engine identity;
    - the $956B stream table.
- **Overall completion:** the ROM is not complete until commentary passes.

## Leads
- Consumed: L007-L015.
- Produced: L016 (open, low) and L017 (ready, commentary).

## Toolkit
- See analysis/toolkit-issues.md. There are no new toolkit issues this round.
- One API rule was observed: NES Data regions must carry `views=[]`.
- TK-003 (slow trace) still applies.
