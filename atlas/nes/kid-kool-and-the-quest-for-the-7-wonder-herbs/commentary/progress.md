# Round 2 commentary

Both frozen R1 inputs (9fda49a0) changed to e3e086d7. Preserved the entire prior tree in analysis/round-1/commentary. Matched the old instructions to the new baseline by selector, CPU address, physical offset, length and spelling. Only the two alternate audio starts needed replacement. Retained the valid routine notes and table aliases, revised affected callers, split structures and branch names, and rebuilt source locations from the new boundaries.

Reviewed all 1,233 physical entries, including 1,007 code entries, 222 data entries, three text regions and one image. All 45,352 code bytes have review units. The inventory spans 1,371 named units in 1,907 records. Checked the scaffold against the prepared copy, source line bounds and code totals. No pending readability ranges or structural questions. Editorial audit remains pending.

In source/game.asm, UpdateSceneView (1137) and RefreshWorldSpritesWorld4 (9971) cover the switched calls. SkipPitchAdd (4462) and SkipVolumeLoad (4939) preserve alternate starts as symbolic offsets. Branches now use the audio scratch meanings, including TransposeCount. ApplyCreditStream (6210), DispatchWheel (8300), BuildActorProbesWorld4 (10812) and GuideCompanion (23014) explain stream tails, state selection, parallel probe addresses and bounded pursuit. World copies retain separate physical identities. Story aliases distinguish palette, input and turn-count storage from gameplay slots.

Fresh commentary.py verify was byte-identical to fdaab289fd355ffd1ea711b31b096f38f872fa999b6b9a11015aa4b2b74cdd59. Source SHA-256 040b343ea3fb291de56992b596d5807841b1380b632981e085e3e9cb1f6e7772. Refreshed reading-after.asm with commentary.py read. No toolkit issue found.

## R2 final editorial acceptance

Map and state match both frozen inputs at e3e086d7. Reused the physical reviews and r2a checks. No gaps among 1,233 regions and 1,907 unit records. Source line references remain in bounds. No address suffixes found. The only literal forced addresses are the two explained audio BIT overlays. Retained the field aliases, parallel probe layout, stream and generic data notes. See uncertainties.md for unresolved consumers, natural triggers and object roles.

Replaced repeated carry tests and misleading shared destination names in selectors 4–6. CheckTrailTerrainWorld4 (12482) and its copies distinguish side and floor probes. Named 78 terrain comparisons across the three copies. DispatchScene (32303) explains the low-state clamp and unchecked upper index. Updated corresponding summaries.

An initial line-count guard prevented an edit and the pending audit rejected that unchanged inventory. After correction, commentary.py audit passed with a fresh byte-identical rebuild (fdaab289fd355ffd1ea711b31b096f38f872fa999b6b9a11015aa4b2b74cdd59) and refreshed reading-after.asm. Final game.asm SHA-256 9d0a876ed170600ac51509345c6823decdf9bd103e4199375df4cc60174d4b7c. No outstanding editorial ranges or toolkit issue.
