# Round 4 — disassembly handoff

- Input: pass-003. Output: **pass-004**, verified (maps/pass-004.json, generated/pass-004,
  analysis/pass-004-verification.json: ok=true, byte_identical=true, map sha256 7dbfa44fb240ca0c...).
- ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown). Byte counts per kind and per bank
  are unchanged from pass-003. Regions: 824.
- **L-010 verified.** I re-checked the extents independently.
  - Bank 6 (old region 87) is now 17 RLE screen Data regions, ids 809-825:
    - Bank06_MapScreen0-6;
    - Bank06_SceneScreen1-5;
    - Bank06_CockpitQualTop/Bottom/RaceTop;
    - Bank06_TrackPreviewMap01/2.
  - The $FF pad (region 88) is kept.
  - MapScreen6, SceneScreen3 and the three Cockpit streams are Observed: all their bytes were read in the
    artificial race end. The others are Static.
  - Banks 0/1 (old regions 2/3) are now Bank00_PcmScene1, Bank01_PcmScene2 and Bank01_PcmScene3
    (ids 826-828), Static. Bank 1 has runtime corroboration; bank 0 is static via the same consumer.
  - Data regions cannot carry views, so the CPU window and prg_banks are given in the evidence text.
- **L-011 verified.**
  - Region 219 (12:$A253) is now confidence 0.5, map label `IntroLoneRts`, with neutral "no reference found;
    reachability unknown" text.
  - The comment on region 808 (7:$B912) is neutralised the same way.
- **Commentary todo:**
  1. Rename `IntroNmiUnused` to `IntroLoneRts` (notes.txt line 837).
  2. Change "never runs" at `@unreachable_rts` (notes.txt lines 2381-2400) to wording that says no reference
     was found and reachability is unknown.
  3. Update the bank 0/1/6 headers so they use the new region labels and drop the claim that bank 6 was
     never mapped.
- No gameplay this pass. Remaining: S-012 is deferred (unchanged). Leads: none open from this pass.
- Toolkit: no toolkit issues found (analysis/toolkit-issues.md).
- Recommendation: run commentary for the todo above, then final acceptance and the editorial audit.
