# Round 1 commentary handoff

Source baseline: checkpoint pass-001, structural map unchanged.

## Scope
- 1,674 of 1,674 regions are named and explained: 1,160 code, 444 data, 5 text, 33 padding, 32 CHR pages. 1,160 of 1,160 code units are marked reviewed. No ranges remain.
- Every code routine was read in a compact disassembly listing. Data was reviewed through its readers. Tables of up to about 24 bytes were read in full; larger ones (scene layouts, sound sequences, sprite frames, wall strings, dialogue) by format and samples, not record by record. CHR pages were viewed as tile sheets.
- Routine, branch, RAM, field and constant names are in place. No default label is left in the source.

## Where to edit
- The names and comments live in commentary/annotations/. `python3 analysis/tools/cm_apply.py write` rebuilds commentary/source/ and review.json from them and from commentary/before/; then run `python3 analysis/tools/cm_finish.py`. Edits made directly in source/ are lost on a rerun.
- Data regions now carry `.org`/`.reloc`, as code regions already did, so that their labels have CPU addresses.

## Verification
- `commentary.py verify`: ok, byte identical, ROM SHA-256 4c9fc081...197d77. `read`: ok, reading copy refreshed. `audit`: ok, 1,674 regions, 1,160 units, editorial audit present (analysis/r01-commentary-audit.json).
- Input ROM hash unchanged. Nothing new was run in the emulator in this phase; behaviour described in comments comes from reading the code, plus the existing captures and decoded sprite sheets.

## Findings
- Bank 4 is a grid maze with 18 maps, two wall bits for each side of a cell. It holds object lists for each cell and direction, enemies that keep their place when the player turns, breakable walls, trapdoors, beams that show only with goggles, and one hidden trapdoor opened by a sequence of seven moves.
- Bank 5 steps are sorted into introduction, title, two sniper missions, ending, continue screen and game end. The staff roll depends on having played the first sniper mission.
- The sound driver format (channels, envelopes, commands) is described at SoundData.
- CHR register 0 serves sprites and register 1 the background.

## Structural leads (analysis/leads.json; map not changed)
- L-008: the two-pointer table in bank 1 starts at 1:800C, which is mapped as padding.
- L-009, L-010: splits at 7:DFFF, 1:9FFF, 1:A800 and 6:B200 come from mapper writes or from reads of another bank.
- L-011: 7:C90B/C90F and 7:C347/C34D are single tables.
- L-012: the boundary near 7:FE8A belongs at 7:FE8C. L-013: 2:86AC holds two structures.
- L-014, L-016: uncertain table ends. L-015: code entered inside BIT operands.
- Notes added to L-001, L-002, L-003 (five of the listed routines do have callers) and L-005.
- No code region was found to be data.

## Unresolved meanings and gaps
- Listed in commentary/uncertainties.md: identity of a few side-view objects and boss parts, disabled Japanese captions, purpose of two written-only variables, some CHR page names.
- Large data tables have no record-by-record notes.
- Maze behaviour and item roles were not confirmed by play.
