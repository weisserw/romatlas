# Round 1 commentary handoff

Status: **complete** for current-source readability (classification unchanged; editorial audit
not run, reserved for final acceptance).

Input: checkpoint pass-001 (maps/current.json identical to maps/pass-001.json). Prepared with
`commentary.py prepare`; frozen baseline in commentary/before, reading-before.asm.

## Scope covered
All 16 PRG banks, header, vectors and CHR (phase-1 descriptions kept). Every routine reached by
JSR/JMP/branch, dispatch table or far stub has a descriptive label; 2308 labels (315 of them
automatic `<Routine>_LoopN/_SkipN/_ReturnN` branch labels), 294 RAM/register symbols, controller
bit constants, MMC3/PPU/APU register names, ~2850 comment lines. All 62 unknown ranges have
specific boundary/uncertainty notes. Data-only banks 3, 4, 8, 13 have role/uncertainty banners.
review.json: 1344/1344 scaffold entries reviewed with summary + source line, 781 units.

## Method / reproducibility
source/game.asm is generated from commentary/before/game.asm by the local overlay
commentary/tools/annot.py + commentary/annotations/*.txt (labels, equates, symbolic operands with
identical values/forced sizes, comments). Rebuild: `annot.py farmap`, `annot.py build`,
`tools/review.py`, then commentary.py verify/read (see commentary/progress.md).

## Readability assessment
Good: fixed banks 14/15 (scheduler, NMI/IRQ splits, VRAM queues, scroll/map engine, object script
interpreter, movement, metasprites, collisions), bank 0/1 (game flow, game loop, player state
machine, shots, enemy AI script interpreter and turret/hatch handlers), bank 2 (spawner, aiming
math, sound driver with stream commands), banks 6/7/12 (screens, cutscenes, title cheats, demo
input, ending typewriter, palettes, score, hit boxes, hidden items).
Coarser: bosses B-G in banks 10/11 use template names/comments by analogy with the bank-9 boss.

Examples: `TaskYield`/`Scheduler` (cooperative tasks, $D3+8n records), `NmiProcessVramQueue`
(4 transfer modes), `RunObjectScript` + `ObjCmd_*` ($80-$93 commands), `PlayerState_*` (34-entry
table at $855D), `RunEnemyAi` + `AiCmd_*`, `SoundReadStream` + `SndCmd_*`, `TitleScreen_CheckCheats`,
`RevealHiddenItem`/`CheckItemPickup`, `Far_<Target>` stubs with symbolic targets.

## Verification
Fresh `commentary.py verify`: byte_identical=true (source sha256 a094e06f...7a78,
commentary/verification.json). Reading copy refreshed: commentary/reading-after.asm.

## Unresolved meanings (commentary/uncertainties.md)
Weapon names (knife + two guns assumed), some player state roles (diagonal/upward firing,
ladder top/bottom), GameFlags bit0/bit1 cheat effects (L-R1-009), which rounds use bosses
B-G, mode-dependent object fields, internal layouts of large data blocks (banks 3/4/5/8/13).

## Remaining gaps
None in current-source readability. Classification gaps unchanged: 62 unknown ranges / 1652 bytes
(analysis/round1-unknown-ranges.json).

## Questions for redirect (added as leads L-C1-001..003 in analysis/leads.json)
1. Referenced code inside unknown ranges: bank0 $9C82-$9C8C (5 JMPs), $9C4C-$9C63 (ShotHandlerTable
   entry 3), bank10 $8BCC-$8BD2 (EnemyShotHandlers entry 4), bank5 $A350-$A386 (JSR $A350),
   boss initialisers at bank10 $9EB6 and bank11 $ABFB/$B3F3 (far stubs $FE69/$FEB7/$FED1),
   bank2 $960C-$960D (SoundCommandTable entry 12).
2. Static code region boundaries that look wrong: bank10 $8C2A (real entry $8C2B), bank9 $B72C
   (entry $B738; first 12 bytes look like data), bank10 $8F27-$8F4C (implausible decode, probably data).
3. Unknown ranges with known consumers (should become data): bank0 $8DAD, $8E3A, $84F9-$855C,
   return-address words $83A0/$9D0F/$9D70 and bank2 $8C20; bank1 $A152, $A867, $B2D6; bank2
   $95EC-$960B; the 8-byte tables overlapping a BPL in banks 9/10/11; boss flash tables.
Suggested bounded check: decode from the stated entries with the bank-pair context and confirm
against the referencing instructions before re-annotating.
