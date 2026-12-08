# Commentary progress

## Round 1 (first commentary pass; baseline = pass-001, map sha 8ffa8221...)

Scope: all currently classified source in commentary/source/game.asm (12,577 instructions in
PRG banks 0, 2, 3, 4, 5, 6 and fixed bank 7, plus all data/text/padding/unknown region notes).
Status: current-source readability pass complete for round 1; final editorial audit still pending.

Method: names/comments are kept as a spec (analysis/tools/commentary/spec/*.txt) and applied by
analysis/tools/commentary/annotate.py to the frozen prepared listing (before/game.asm), writing
source/game.asm. Only labels, symbols, comments, `.org/.reloc` placement and `.addr` renderings of
known word tables change; `commentary.py verify` confirms byte identity. review.json is filled by
analysis/tools/commentary/review_update.py from annotate's index (all 1373 scaffold entries
reviewed with summaries/source lines; 893 units). Edit the spec and re-run both scripts (do not
hand-edit source/ unless the spec workflow is abandoned; then stop using annotate.py).

Done:
- RAM/IO/mapper symbols (~230) with comments; overlaid zero page ($A1-$A9, $C5-$C7, $39, $AB)
  uses scoped aliases (spec `Z` lines) so story/ending/menu code shows its own meaning.
- Every JSR/JMP target, jump-table target and code entry has a descriptive global label
  (589 globals; 0 address-only routine names remain); branch targets use descriptive cheap
  locals (@loop/@skip fallbacks only where no better name was given).
- 13 inline jump tables rendered as `.addr Handler` lists; fixed-bank vectors as `.addr`.
- Cross-bank JSRs named where the bank is set just before (Bank0_Combat, Bank2_VblankUpdate,
  Bank3_BuildSprites, Bank4_BuildSprites, Bank5_Init/SaveGame, Bank6_SoundUpdate, ...).
- Block comments for the reset/NMI frame model, MMC1 helpers, GameState/GameMode/substate
  machines, view renderer, walking, NPCs, shops/guild/inn, command menu, combat, sprite
  builders, VBlank updater, sound driver (track record layout), save/load.
- Data: referenced tables labelled (≈150 names); every data/padding/text/unknown region
  carries a header note (generic data = consumer/format not identified).

Changed interpretations vs. the disassembly handoff (L-006):
- Bank 6 $8010 is the sound driver (not game logic); bank 2 $AB00 is the VBlank PPU updater.
- $DB is the HP of the monster/NPC in front (FoeHP), not a player stat.
- GameMode 3 substates: $0A/$0B are the inn (paid stay = save game), $0E/$0F town,
  $10/$11 outdoor, $1A/$1B death/game over (full list in source at GameMode3_Dispatch).
- $4F = SaveCount (paid inn saves) and also scales monster strength.

Verification: fresh `commentary.py verify` byte_identical=true after the final batch;
reading copy refreshed with `commentary.py read` (commentary/reading-after.asm).

Deferred / not done this round: per-instruction commentary inside long routines (renderer
helpers, panel writers, sound commands) is limited to headers + branch names; sound ids,
message ids and item ids remain numeric; final editorial audit not run.
