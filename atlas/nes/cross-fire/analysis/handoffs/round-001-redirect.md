# Round 1 redirect handoff

Scope: round-1 redirect over checkpoint pass-001 plus the complete round-1 commentary. Attempt directory:
**analysis/redirect/r1-a/**. Map, ROM, source and configured binary were not changed (maps/current.json still
identical to maps/pass-001.json; input/game.nes untouched). Only research/lead/scenario records were written.

Recommendation: **next: disassembly round 2** (ready leads L-RD1-001..004).

## Checkpoint identity
pass-001: maps/pass-001.json, analysis/pass-001-verification.json (byte_identical), 260508/262160 classified,
1652 B unknown in 62 ranges (analysis/round1-unknown-ranges.json).

## Method
Static, bank-aware review of every unknown range (pair model: even bank $8000 + odd bank $A000, fixed 14/15):
classified-code operand references (ledger.py, opref.py), word and immediate lo/hi pointer search (ptrsearch.py),
commentary notes, neighbouring region kinds, consumer index bounds. Then followed the boss-initialiser question
through KindInitTable and the spawn lists, and ran bounded boss experiments (boss.py).

## Findings
1. **All 62 unknown ranges have a disposition** (analysis/redirect/r1-a/unknown-ledger.json, generated and
   tiling-checked by make_ledger.py): 592 B code, 1059 B data, 1 B kept unknown (bank2 $8E6E lone RTS).
   Groups: pushed return-address words (8 B); consumer-indexed tables/scripts with extents from index bounds,
   terminators or sibling strides (672 B); referenced code from handler tables / JMP / JSR (99 B code + 70 B tables:
   ShotHandlerTable $9B9F has 5 words, EnemyShotHandlers $8A70 8 words, SoundCommandTable $95EC 16 words via
   AND #$0F, PaletteEditor JSR $A350 with its 32-byte cursor table); boss initialisers D/F/G (207 B code + 72 B flash
   tables); boss wreck object scripts (68 B); pattern data inside data blocks (146 B); coherent unreferenced
   routines (262 B: blink timer $9387, demo recorder $AFE5, BcdSubtract $C488, $D68A, $EB99->$ED51 row-update
   variant, RetreatColumnRing $EDEC mirror of AdvanceColumnRing, palette-editor far stub $F401) and dead
   instruction fragments after unconditional jumps (24 B).
2. **KindInitTable (bank 2 $904A, 65 words) is the missing caller** of the boss far stubs $FE35/$FE4F/$FE69/$FE83/
   $FEB7/$FED1 and of 7 bank-1 "unreferenced" inits. Boss kinds: B $11, A $21, F $25, G $28, E $2E, C $33, D $34;
   each boss init writes its own kind number. Boss spawn records (5 B [col, row, kind, param]) exist in the
   layer-1 spawn lists: round idx0 B col 132; idx1 C 175, D 271; idx2 A 160/row 15; idx4 F 257/row 30; idx5 G 265.
   Boss E is initialised by JSR $FE9D at bank0 $8312 (not in a list).
3. **Boundary errors in classified code** (analysis/redirect/r1-a/boundary-corrections.json): bank10 $8A7F (table
   byte), $8C2A (table byte before BossB_Init $8C2B), bank9 $B72C-$B737 (data before boss A init $B738), bank10
   $8F27-$8F4C (boss B wreck object script; 7 identical colour+script blocks exist, 5 already fully Data).
4. **Bosses visited** (artificial column patch, natural spawn path): boss C and boss D in round 2 (S09/S10).
   Observed fetches in proposed code: $8BCC-$8BD2 (3 roots) and BossD_Init $9EB6-$9F06 (32 roots); Far_BossC_Init
   $FE4F and Far_BossD_Init $FE69 fetched. Bosses B and G attempts blocked by terrain after the jump (S11/S12).

## Ready leads (analysis/leads.json)
- **L-RD1-001** unknown-range proposals: expected +1651 B classified (99.37% -> 99.9996%); recipe: run
  make_ledger.py, spot-check each cited reference with analysis/tools/d65.py, map.annotate each proposal with the
  listed prg_banks context, rebuild/verify. Review G3/G5 (no-caller code) as static structural claims.
- **L-RD1-002** boundary corrections: 52 B Code->Data, no unknown change; split at $8A80, $8C2B, $B738.
- **L-RD1-003** evidence/comment update for 13 table-referenced "unreferenced" routines (0 B).
- **L-RD1-004** boss shortcut recipe (0 B; progression/observability).
Updated: L-R1-001/002/003/005 resolved or superseded, L-R1-007/010 partially resolved, L-C1-001..003 superseded.

## Rejected / deferred avenues
- bank2 $8E6E (1 B): lone RTS between RTS $8E6D and SpawnSetChrBank $8E6F; no word/immediate reference; a single
  return opcode does not discriminate code from data (evidence-policy) -> keep unknown unless new evidence.
- Bosses B/G: column jump leaves the player blocked by terrain (MapCol stuck at 115 / 241). Missing fact: a
  player X/Y or checkpoint contract; next try other start columns or patch player position.
- Bosses A/F: records need Layer1 row in range (MapRow $78, ColLen 8): untested, deferred (row contract).
- Boss E: no spawn record; caller JSR $FE9D at bank0 $8312 not yet traced to a round state.
- Remaining 20 "unreferenced" Static regions (list in L-R1-007 history) keep their classification; callers
  not searched further (no classification impact).
- L-R1-009 cheat sequences 1/2 and L-R1-008 heuristic-data spot checks: not pursued this pass (no concrete
  unknown-byte connection found; still open).

## Disk
Free ~2.0 GB. New scratch: 4 small PNGs (analysis/scratch/redirect_r1a_boss*.png, cited) ; no traces on disk.
