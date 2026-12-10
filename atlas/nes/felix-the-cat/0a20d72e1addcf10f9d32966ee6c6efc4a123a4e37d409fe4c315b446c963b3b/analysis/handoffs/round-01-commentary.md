# Round 1 — commentary handoff

Status: **complete** (full current-source readability pass; final editorial
audit not run, by design).  Input checkpoint: pass-001 (maps/current.json ==
maps/pass-001.json); classification unchanged at 74.58% (66630 bytes unknown).

## Scope covered
All classified source in commentary/source/game.asm (generated from the frozen
baseline plus curated notes; see commentary/progress.md "Method"):
- Banks 14/15 (fixed): reset, NMI/IRQ splits, main loop, all 8 game modes,
  title/attract demo, VRAM command queue, banking, controllers, object
  dispatcher, text printer, round card/Continue/story screens, camera and
  column streaming, map decoding, spawning, collision, round start/play/death/
  goal, Felix control/physics/power-ups, items, score/lives, sound glue.
- Bank 0 level-header loader and sound driver; bank 2 animation/metasprite
  engine; bank 4 demo input; bank 8 palettes/fade; bank 10 new-game init;
  bank 12 object helpers and all object state handlers (type roles);
  bank 13 projectile spawner.
- Data regions: labels, static readers, phase-1 evidence or bank context.
  Unknown regions: range, static consumers, bank context (role kept unknown).

## Readability assessment
- 823/823 code entry points descriptively named (0 Sub_XXXX), 313 hand-written
  routine headers plus automatic object-handler headers (type/state list),
  700 derived branch labels, 95 data labels, 332 RAM/PRG-RAM symbols (no raw
  RAM operand left), MMC3/PPU/APU register symbols, pad-bit and game-mode
  constants, explicit bank context for 47 cross-bank operands.
- Depth is uneven: fixed banks have inline comments; the sound driver and many
  enemy handlers are explained at routine level only, with derived
  `_Loop/_Skip/_Return` branch labels.  Enemy roles are inferred from code.

## Verification
Fresh `scripts/commentary.py verify`: ok true, **byte_identical true**
(commentary/verification.json).  input/game.nes unchanged.
Reading copy refreshed: commentary/reading-after.asm.
review.json: 1085 scaffold entries filled (reviewed), 916 units; editorial_audit pending.

## Examples
- `RunObject` ($E156): ObjTypeTable[type]+2 -> state list -> JMP (Tmp2).
- `QueueVramCommand`/`NmiRunVramQueue` and the 12-byte command format
  (raw rows, metatile column, RLE).
- `DecodeMapColumn` ($EFB8): literal / run / slice codes into PRG-RAM map.
- `LoadLevelHeader` (bank 0 $80CB): 32-byte header per RoundIndex at $8268.
- `AddScore` ($DDC3), `FelixMove` ($CF92), `UpdatePalettes` (bank 8 $8361).

## Unresolved meanings / questions for redirect
(details: commentary/uncertainties.md)
1. Bank 0 $8268-$8567 is the level header table (24 x 32 bytes, consumer
   LoadLevelHeader) but mostly unclassified — classify as data.
2. Bank 13 $A0E4-$A82B holds per-type tables and the boss handlers reached from
   the type-$26/$27 state lists ($A116/$A12C -> $A12E, $A790, ...): static decode.
3. Bank 0 gaps between sound-effect handlers look like more handlers reachable
   via SfxHandlerTable $92EF.
4. Bank 12 operand tables with static consumers but no trace reads ($80E9,
   $80F5, $84B7-$851E, $8AA5, $8D03, $8F95, $935C, $9FEC).
5. Bank 2 AnimTablePtrs ($81D8, one word per type) to bound animation data.
- Phase-1 correction: MergeStartIntoPad ($C9A4) is called by the type-$1B
  scripted sequence (bank 12 $83C0/$83F7); L004 can drop it.
- Tentative: object type roles, TextMode/$BF46 table (Japanese?),
  RoundInfoTable bit 7, ending path (RoundIndex $17).

## Remaining gaps
No unprocessed source ranges.  Editorial follow-up: hand-named branch labels and
inline comments for the sound driver and enemy handlers; final editorial audit.
