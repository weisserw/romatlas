# Round 1 disassembly handoff

- Scope: fresh workspace; baseline created; one disassembly pass (static bank-aware traversal +
  traced gameplay scenarios + data/padding review). Game: Power Pad "Dance Aerobics" (MMC1, 64K PRG, 32K CHR).
- Checkpoint: `pass-001` — maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json. Internal store analysis/state.json = maps/current.json.
- Verification: map validate ok; generate + verify ok, byte_identical true
  (map sha256 e21613d3084277d407ecad89f1ec0e8fa690e0ccb9e706d16eb7ec61cf7b99c3).
- ROM classification: 99.99% (98307 / 98320 bytes classified; 13 bytes unknown).
- Per bank (classified/unknown): header 16/0; PRG0 8192/0; PRG1 8192/0; PRG2 8192/0; PRG3 8180/12;
  PRG4 8192/0; PRG5 8192/0; PRG6 8192/0; PRG7 8191/1; CHR 32768/0.
  Kinds: Code 9435 (Observed 7207 / Static 2228), Data 34123, Padding 21981, Image 32768.
- Status: incomplete.

## Findings
- Bank model, trampolines, task scheduler, RTS-dispatch tables, DPCM layout, RAM stub: analysis/investigation.md.
- Power Pad has no debugger device; presses injected at PC $F906 into `$10-$12` (artificial).
  Autoplay from pose table $9B82 passes the judge; RAM map (`$25` state, `$26` mode, `$28` routines,
  `$29` level, `$2A` mistakes left): analysis/gameplay.md.
- Pass Stamp 5,3,9,7,4,8,10 + 6 reaches level 8 naturally; `$28`=1 patch at level 8 reaches the
  "RELAX AND ENJOY." end sequence (artificial). Routes: analysis/scenarios.json; logs/screens:
  analysis/evidence/round-001/.
- Helper scripts (not toolkit changes): analysis/tools/ (annotate.py rebuilds the whole map deterministically
  from regions_data.py + static traversal + scratch/observed.json; observed.json copy kept in
  analysis/evidence/round-001/observed.json — copy it back to scratch/ before re-running annotate.py).

## Unresolved questions
- 13 unknown bytes: $B14E-$B154 (L001), $AE9E-$AEA2 (L002), $F858 (L003).
- Static-only code (2228 bytes) incl. caller-less $FD41, $F99A, $FA5B needs review (L004).
- Generic data sub-structure (sound data, pose table end, bank 4/5 graphics) not split (L005).
- Natural level clear and post-ending state not observed (L006). IRQ vector into DPCM (L007, note).

## Leads
- Consumed: none. Produced: L001-L007 (analysis/leads.json).

## Toolkit
- analysis/toolkit-issues.md: TK-001 (confirmed bug, emulator.input ignores button/pressed),
  TK-002 (missing feature, MMC1 discovery stops at JSR/indexed stores), TK-003 (missing feature,
  trace slowdown). None blocking.

## Deferred work
- Commentary of all Code regions (labels/comments are minimal; only data regions carry labels).
- Lead L006 gameplay continuation; L001-L003 small classification decisions in redirect.
- All emulator/server processes started this round were stopped; scratch/ was cleaned.
