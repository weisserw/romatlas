# Handoff: round 1 commentary

Phase complete. Input: pass-002. The map and analysis/state.json are unchanged.

- Scope: header, PRG banks 0 to 15 and CHR. Names and explanations live in commentary/notes; commentary/tools/build.py renders commentary/source/game.asm.
- Verification: byte-identical. commentary/reading-after.asm matches the verified source.
- Review: 3,217 of 3,217 regions reviewed, 2,256 units. Bulk data was reviewed by structure and consumer, not byte by byte. Editorial audit pending.
- Resumed once: the 161 stretches of 40 or more instructions without a comment were reread. 133 have new notes (286 inline notes); 28 are
  listed in commentary/progress.md as needing none. No scene variable is still shown as a bare SceneRam offset.
- Code outside those stretches (13,765 of 23,989 instructions) had one reading only. The second reading corrected about 30 names or
  descriptions, so the editorial audit should sample the shorter routines for wrong details.
- Good starting points in the source: ScreenDescriptors, MenuInitTable, Sound_ParseEvent, UpdatePadsAndAi, FinishGroupStage, SelectNameTablePage.

Questions for redirect (details in commentary/uncertainties.md):

1. Reclassify 09:ABE4-ABF6 and 0A:916A-916E as unreferenced code?
2. R1-L01: does any scroll position read the bank 2 tiles at $8000-$86FF?
3. Name-table selection through CHR bank bit 7: confirm in an emulator run.
4. Super Cup bracket: does the 17th or 18th qualifier really fall outside the 16 slots in a run?
5. Which action does each of CHR pages $10 to $17 show?

After changing notes, run build.py, review.py, verify and read in that order.
