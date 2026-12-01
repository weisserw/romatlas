# Round 1 - disassembly handoff

## Scope
Fresh workspace (Darkman, Ocean 1991, NES USA; MMC1, 128 KiB PRG + 128 KiB CHR). One disassembly pass: baseline,
static bank-aware code discovery, debugger-driven scenarios (boot, menu, story, HI SCORE, natural level 1 incl. game over,
and all 23 stage-table entries via RAM patch incl. the ending), jump-table resolution, generic data classification.
Ended at easy-gain exhaustion (not interrupted).

## Checkpoint and verification
- Checkpoint `pass-001`: maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json
  -> ok=true, byte_identical=true (map_sha256 0542e7bcd086e940cd9a558082dd5172611e3a874ea894f2d7c1a9c1780a092b).
- Internal store analysis/state.json (900 regions, map.validate ok); export maps/current.json.
- Baseline maps/baseline.json + generated/baseline verified byte-identical.

## Classification

ROM classification: 97.33% (255165 / 262160 bytes classified; 6995 bytes unknown).

| Section | Code | Data | Unknown |
|---|---|---|---|
| Header (0x0-0xF) | 0 | 16 | 0 |
| PRG 16K bank 0 (8K 0,1; 0x00010) | 3827 | 12113 | 444 |
| PRG 16K bank 1 (8K 2,3; 0x04010) | 5691 | 10370 | 323 |
| PRG 16K bank 2 (8K 4,5; 0x08010) | 3355 | 11929 | 1100 |
| PRG 16K bank 3 (8K 6,7; 0x0C010) | 2804 | 11956 | 1624 |
| PRG 16K bank 4 (8K 8,9; 0x10010) | 13667 | 2398 | 319 |
| PRG 16K bank 5 (8K 10,11; 0x14010) | 153 | 15270 | 961 |
| PRG 16K bank 6 (8K 12,13; 0x18010) | 2038 | 12406 | 1940 |
| PRG 16K bank 7 (8K 14,15; 0x1C010) | 13055 | 3045 | 284 |
| CHR ROM (16x8K) | 0 | 131072 | 0 |
| Total | 44590 | 210575 | 6995 |

Status: incomplete (6995 unknown PRG bytes in 179 gaps; 25 gaps >= 64 bytes).
Code provenance: 27,917 bytes Observed (instruction starts fetched), 16,673 Static (walk model). Execution coverage is separate:
analysis/observed-contexts.json (16,177 opcode/context records; artificial RAM-patched stage visits included).

## Evidence/method (details: analysis/investigation.md)
- Bank model: PRG mode 3 ($C000 fixed bank 7); switching only via `lda #n; jsr $FFE2` stub present in every bank; far-call
  trampolines restore $03FB. tools/walk.py reproduces every observed instruction context with 0 decode conflicts/BRK/illegal.
- Jump tables: analysis/jump-tables.json (6 word + 1 split lo/hi) and analysis/jump-tables-auto.json (13), each closed by its lowest target.
- Reset stub copies $FF60-$FFF8 in banks 0-6: Static code, byte-identical to observed bank-7 stub, MMC1 power-on safety contract.
- CHR ROM (16 x 8 KiB): Data, PPU-only pattern storage per iNES layout.
- Generic data (tools/build_data.py): rule A = runs >= 32 bytes with no >= 12-instruction legal linear decode
  (0 false positives on 44.5K known code bytes); rule B = observed CPU data-read clusters (analysis/observed-reads.json).
  Roles mostly unresolved (level maps in bank 5, music data bank 6, graphics/attribute tables bank 7 tail, etc.).

## Scenarios exercised (analysis/scenarios.json, inputs analysis/captures/inputs-round01.log)
Boot/legal/title menu; STORY pages; START briefing (snapshot analysis/snapshots/story.json); natural warehouse level 1 with
macro play, game over and name entry; HI SCORE screen; stage index $0499 = 0..22 patched from `story`: platform sections
(warehouse, park, carnival, Chinatown, construction), vertical pipe sections, photo minigames (Pauley, Skip, Smiley, Durrant),
helicopter rope-swing stages, ending text (22). Contact sheets in analysis/captures/.
Not visited: bosses, mask use, CONTINUE, 2-player, credits beyond ending text, natural progression past level 1.

## Findings
- $0499 = stage index; table $F4C4 (3 bytes: type/param/extra, $FF end); dispatcher $F304-$F391 (type0 bank1 $A85F,
  type1 bank2 $8000, type2 bank3 $8060). Controller read $C0B5 (double-read compare at $C0DE), bytes $17/$18, $03F4/$03F5.
- NMI $F5DC, IRQ $F633 (APU frame/DMC ack only), soft reset via `jmp ($FFFC)` at $C20C.
- Object system in bank 4: init table $8789 and per-frame table $8A95 (54 types each) plus inline state tables.
- Sprite-format dispatch $DE64/$DEF0/$DF38 via split table $DD5C/$DD64 (8 OAM writer entry points).

## Largest unknown residuals
  0x0DF7C-0x0E19C (544 B) bank3 cpu $9F6C
  0x0E37C-0x0E59C (544 B) bank3 cpu $A36C
  0x1A3BA-0x1A4B8 (254 B) bank6 cpu $A3AA
  0x09F92-0x0A069 (215 B) bank2 cpu $9F82
  0x19923-0x199F6 (211 B) bank6 cpu $9913
  0x1A65C-0x1A70B (175 B) bank6 cpu $A64C
  0x0A192-0x0A240 (174 B) bank2 cpu $A182
  0x09D44-0x09DE2 (158 B) bank2 cpu $9D34
  0x18F5F-0x18FE4 (133 B) bank6 cpu $8F4F
  0x198AE-0x19922 (116 B) bank6 cpu $989E
  0x19ECD-0x19F33 (102 B) bank6 cpu $9EBD
  0x174F3-0x17553 (96 B) bank5 cpu $B4E3
  0x1619A-0x161F9 (95 B) bank5 cpu $A18A
  0x1941A-0x19479 (95 B) bank6 cpu $940A
  0x011E2-0x01240 (94 B) bank0 cpu $91D2
  0x0A091-0x0A0E2 (81 B) bank2 cpu $A081
  0x19F60-0x19FB0 (80 B) bank6 cpu $9F50
  0x14829-0x14877 (78 B) bank5 cpu $8819
  0x19AC3-0x19B10 (77 B) bank6 cpu $9AB3
  0x09045-0x09091 (76 B) bank2 cpu $9035

## Leads (analysis/leads.json)
Produced: L001 bank-6 music dispatch/pockets; L002 bank-3 twin 544-byte pockets; L003 bank-2 photo-minigame pockets;
L004 semantic roles for generic data; L005 (deferred) bosses/mask/continue/natural progression; L006 stage 18 anomaly.
Consumed: none (fresh workspace).

## Unresolved questions / deferred work
- Are the code-plausible pockets data that happens to decode (likely for bank 3/6) or unreached code? Needs consumer search.
- Bank 6 `jmp ($000C)` music command dispatch semantics.
- Generic data roles/labels (commentary/redirect); observed reads were captured only for 3 frames per stage.
- Rule-A data relies on a statistical non-code criterion; a redirect review may want consumer evidence for large blocks.

## Toolkit findings (analysis/toolkit-issues.md)
1 confirmed bug: NES-001 emulator.input ignores documented button/pressed (use buttons array).
2 missing features: NES-002 MMC1 static discovery stops at every JSR/indexed store (local walker used);
NES-003 tracing ~13x slowdown even with filters. No blockers.

## Local tooling (workspace tools/, not toolkit)
broker.py/rpc.py (persistent serve over /tmp unix socket), play.py/auto.py/stages.py (inputs), reads.py, collect_obs.py,
walk.py/m6502.py/jtdetect.py/build_code.py (code), plaus.py/gaps.py/build_data.py (data), build_map.py (compose -> map.load).
Rebuild: collect_obs -> build_code -> (move data-regions aside) build_map -> build_data -> build_map -> map.load/save/export.
