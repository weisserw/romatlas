# Round 1 disassembly handoff (Cowboy Kid, NES MMC3)

## Scope
Fresh workspace: baseline created and verified; one disassembly pass: static recursive
descent with MMC3 fixed-bank and pair-select contracts, observed coverage from natural
startup/town play and RAM-warp scenarios, dispatch/far-call/JMP-vector tables, and
code-versus-data classification of the remaining PRG. CHR ROM classified as Image.

## Checkpoint
- **pass-001**: maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json
  -> ok true, byte_identical true. maps/current.json and analysis/state.json match it.
- Earlier intermediate: pass-001-wip (code-only, verified).

ROM classification: 99.44% (521370 / 524304 bytes classified; 2934 bytes unknown).

## Per-bank summary
Full table: analysis/progress.md "Round 1 disassembly". Unknown bytes by PRG bank:
0:134 2:22 3:62 4:66 8:46 9:189 10:138 11:78 12:32 15:55 16:420 17:92 18:469 19:340
21:25 23:53 24:15 25:19 26:164 27:44 28:87 29:32 30:320 31:32 (others 0; header/CHR 0).
Code 72475 B, Data 186751 B, Image 262144 B.

## Scenarios visited (analysis/scenarios.json)
S01 title/start, S02 stage-1 town play (natural); S03 stage-2 map via $84; S04-S11 area
warps ($40 WANTED board, $81, $A6, $AC, $20, $30, $42-$47 map screens); S14 stage
starts 3/4/6. S12 crash run discarded. Later stages, bosses, ending: not reached (S13 deferred).
Base snapshot: traces/snap_base_title_start.bin; observed contexts:
traces/round1-observed-contexts.json.gz.

## Findings
- MMC3 PRG mode 0 throughout; banks 30/31 fixed at $C000/$E000; $D2F9 maps pair 2n/2n+1.
- $C000-$C113: 92-entry JMP vector table (fixed API for banked code).
- Far-call dispatcher $EA0F with 36-entry table $EA52 (pair, word index) -> JSR via RAM stub $008B.
- Indexed dispatchers writing $8C/$8D then JMP $008B (banks 18, 23, 24/25, 27, 28);
  bank-17 inline-table dispatcher $BAD8 (pops return address).
- RAM: $84 stage, $86 area id, $81 game state (4 = area transition), $9A area data pair,
  $92/$93 controller bytes. See analysis/gameplay.md.
- Data banks: PRG 0-9, 11, 13-15, 20 (area/graphics/record data; no execution).

## Leads produced (analysis/leads.json)
L001 fixed-bank unreferenced code-like fragments; L002 switchable-bank code islands without
entry; L003 area-table format; L004 later stages/bosses/ending via $84/$86 recipe;
L005 islands inside data banks; L006 table-extent residues. No leads consumed (none existed).

## Unresolved questions
- Entry mechanism for L001/L002 fragments (RTS-trick or computed jumps?).
- Whether stages 2-6 really start in the same town graphics (S14) or the warp skipped setup.
- Specific formats of the generic data spans (classified generic, not labelled).

## Deferred work
- Commentary/labels (only INesHeader, ChrRom, CpuVectors labelled).
- Gameplay beyond stage starts (L004); ending/credits.
- Toolkit issues TK-001..TK-003 recorded in analysis/toolkit-issues.md (no blockers).

Status: pass completed; ROM classification incomplete (2934 bytes unknown).
