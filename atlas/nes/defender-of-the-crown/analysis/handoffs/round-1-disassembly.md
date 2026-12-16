# Round 1 disassembly handoff

ROM classification: 77.26% (202548 / 262160 bytes classified; 59612 bytes unknown).

- Scope: fresh workspace; baseline created; one disassembly pass (static discovery from vectors,
  traced gameplay windows, consumer-bounded data tables). Status: incomplete.
- Checkpoint: pass-001 — maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json: ok=true, byte_identical=true
  (map sha256 e1d2f680...7a5a). Internal store analysis/state.json; export maps/current.json.
- Game: Defender of the Crown (NES, Ultra/Konami 1989), MMC1, CHR-RAM. Fixed 16K bank 15 at
  $C000 verified from RESET (INC $FFFF, control $0F). Bank select = `jsr $C08F` with A = 16K bank.

## Per-bank counts (8K banks: code / data+text / unknown)
Banks 0-18: 0 / 8192 / 0 each (picture CHR data and screen records).
19: 0/7402/790 · 20: 173/6470/1549 · 21: 0/3544/4648 · 22: 0/0/8192 · 23: 1234/1334/5624 ·
24: 486/4257/3449 · 25: 0/0/8192 · 26: 471/1182/6539 · 27: 458/0/7734 · 28: 2217/625/5350 ·
29: 683/410/7099 · 30: 5838/2301/53 · 31: 5120/2679/393. iNES header (16 bytes) classified.
Full table: traces/round1/classification-stats.txt.

## Findings
- Inline-text calling convention `jsr $D654` + encoded string (59 strings) — parsed and Text-classified.
- Picture loader tables ($D57C-$D61B) define exact CHR (8 KiB) and screen-record extents for
  pictures 0-18 -> 16K banks 0-8 + half of 9 are data; confirmed by ROM read stream for 2 pictures.
- Jump tables $EC10, $EF0A (mini-game entry stubs), object-script opcode tables $D234/$D260,
  text-control handler tables $D61D/$D62D, many fixed-bank data tables (investigation.md).
- Sound engine in fixed bank ($FB9B/$FDD6/$FF2A) reads song headers at $8004+ of bank $5A.
- Toolkit: TI-001 (NES input param mismatch, confirmed bug), TI-002 (trace slowdown ~12x),
  TI-003 (static discovery stops at every JSR on MMC1). No blockers. analysis/toolkit-issues.md.

## Leads produced (analysis/leads.json)
L-001 music data (banks 10-14), L-002 sprite-set/metasprite data ($CA88), L-003 object-script
data, L-004 picture-record slack / descriptor 19, L-005 fixed-bank residue (incl. $CE94 data
with consumer at $CCC2), L-006 RAM/input contracts for buy/transfer/army/territory (gameplay
progression), L-007 review of unreferenced static routines (confidence 0.7).

## Scenarios visited (analysis/scenarios.json)
S-001 boot/intro/char select, S-002 story -> main menu, S-003 tournament/joust (lost),
S-004 raid sword fight, S-005 conquest/transfer (counts unchangeable), S-006 buy army (gold RAM
patch $05D7=99 works; purchases not made), S-007 pass month, S-008 month-index patch (no ending),
S-009 siege/battle/ending deferred.
Snapshots: traces/round1/snap_charsel.json, snap_menu1.json, snap_raid_start.json (same-build).

## Unresolved questions
- Input contract for Buy Army / Transfer Forces counts (blocks siege/battle play).
- RAM for army counts and territory ownership (needed for later-game/ending shortcut).
- Music stream and sprite data formats (bulk of remaining unknown in banks 10-14).

## Deferred work
Decoding L-001/L-002/L-003 data formats; remaining switchable-bank code reachable only via
indirect dispatch (script interpreter JMP ($000D) at $D211); commentary/labels beyond the
few names added (Reset, NMI, IRQ, SelectPrgBank16K, ReadJoypads, PrintInlineText, LoadPicture,
CopyPpuBlocks16, table names).

## Reproduction notes
Round-1 scripts: analysis/scripts/round1/ (trav.py traversal, regions.py region builder,
apply.py annotate, harvest.py coverage export; they expect a JSON-RPC relay rpcd.py and read
observed contexts from scratch/observed.json — copy traces/round1/observed-contexts.json there).
