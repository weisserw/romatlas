# Round 1 commentary handoff

- Status: **complete for round-1 current-source readability** (final editorial audit not run, by design).
- Baseline: checkpoint pass-001 (maps/current.json = map sha 8ffa8221...; frozen copy in commentary/before,
  commentary/baseline.json). Prepared with `python3 /root/romatlas/scripts/commentary.py prepare <ws>`.
- Source: commentary/source/game.asm (authoritative). Reading copy: **commentary/reading-after.asm** (refreshed).
- Verification: fresh `commentary.py verify` → ok, byte_identical=true (source sha256 b5dd3a9f...).
- Inventory: commentary/review.json - all 1373 scaffold entries reviewed with summaries + source lines,
  893 units (589 named routines/entries + continuation parts); editorial_audit pending.
- Workflow: spec files analysis/tools/commentary/spec/*.txt → `python3 analysis/tools/commentary/annotate.py`
  (writes source/game.asm from before/game.asm) → `python3 analysis/tools/commentary/review_update.py`
  (restore the prepared review.json scaffold first, as done this round) → verify/read. Later rounds should edit
  the spec rather than the generated source.

## Scope covered
All classified code (12,577 instructions: banks 0, 2, 3, 4, 5, 6, fixed bank 7), all jump tables,
vectors, and header notes on every Data/Text/Padding/Unknown region. ~230 RAM/IO/mapper symbols,
589 descriptive global labels (no address-only routine names left), ~1080 local branch labels,
~150 data-table labels, block comments for every meaningful routine family.

## Readability assessment
Good at routine level: frame model (Reset/Nmi/EndGameFrame sprite-0 split), MMC1 helpers, state machines
(GameState → GameMode → 28 GameMode3 substates → ModeStep), view renderer, walking, NPCs, buildings, command
menu, combat formulas, sprite builders, VBlank updater, sound driver (track-record layout documented), save/load.
Lighter inside long helper families (wall-slice variants, panel writers, sound commands): headers and branch names
rather than line comments. Sound/message/item ids stay numeric.

Examples: `GameMode3_Dispatch` table now reads `.addr G3_OpeningScene, G3_OpeningWait, G3_TalkStart, ...`;
`Bank0_Combat` documents FoeHP/attack/defense formulas; `Snd_Start` documents header mask/priority;
`ComputeViewCells` explains indoor/outdoor offset tables.

## Changed interpretations (vs disassembly handoff L-006)
Bank 6 $8010 = sound driver; bank 2 $AB00 = VBlank PPU updater; $DB = FoeHP; $4F = SaveCount (paid inn stay
saves via bank 5 $9F00, also scales monsters); GameMode3 substates $0A/$0B inn, $0E/$0F town, $10/$11 outdoor,
$13 transition, $1A/$1B death/game over; $4A level, $4B/$4C experience, $42/$45 food/water, $43/$44 load.

## Structural questions for redirect (lead L-009)
Indirect tables point into unclassified bytes (probable code): bank 7 $F82D-$F84E, $F854-$F858, $F871-$F939
(EffectHandlers $F788); bank 6 $88A2-$88FD (+ $89AE in a Data region); bank 2 $BE55-$BF65 (StoryVblankJobs);
bank 3 $B8CC-$B8F9, $B9BD-$BA27; bank 5 $BC00 (called from $FAEB). Bank 7 $ECF5-$ECFF is text mis-classified
as Code. Unclassified ranges containing referenced tables were labelled without reclassification.

## Unresolved meanings
Area types for substates $14-$19; status-effect and spell/rune semantics; progress-flag bits ($46-$49, $69);
sound/message/item id meanings; $0E reader. Details: commentary/uncertainties.md.

## Remaining gaps
None in classified-source scope for this round. Not done (separate gates): final editorial audit; whole-ROM
classification (13,927 unknown bytes unchanged).
