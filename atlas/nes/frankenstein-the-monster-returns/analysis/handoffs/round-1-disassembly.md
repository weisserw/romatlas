# Round 1 disassembly handoff — COMPLETED (ROM incomplete)

- Scope: first pass. Baseline created; static discovery from vectors and all 8 PRG 16 KiB banks
  with MMC1 mode-3 bank context; broad gameplay (boot, title, menu, name entry, story, stage 1,
  password route to stages 2/3/4/last); RAM-shortcut tour of main-loop modes incl. staff credits;
  generic-data classification of non-code gaps.
- Checkpoint: `round1-disasm-final` (verification analysis/round1-disasm-final-verification.json:
  ok, byte_identical). `round1-disasm` is superseded.
- ROM classification: 96.33% (252527 / 262160 bytes classified; 9633 bytes unknown).
- Artifacts: analysis/progress.md (per-bank counts), analysis/investigation.md (method, evidence
  rules, residual table), analysis/leads.json, analysis/scenarios.json, analysis/gameplay.md,
  analysis/toolkit-issues.md, analysis/round1-tools/ (local traversal/classification scripts;
  paths inside are absolute to this host), analysis/evidence/round1/ (frames, inputs.log,
  same-build snapshot exports snap_menu/stage1_play/stage2_play/stage3/stage4/last).

## Findings
- Far-call contract `JSR $D2F2|$C007; .word target` (A = 16K bank) and dispatch contract
  `JSR $D2D0|$C01F; .word table...` (no return) — these govern static traversal.
- $28 = NMI mode (table $DA4C, 17 entries); $29 = main-loop mode (table $C1D0); $74 bit0 ends
  the idle loop; $65 current PRG bank; $38/$3C joypad held/new.
- Main-loop mode 10 = staff credits ("PROGRAMMER MR.RICE..."), reachable artificially by
  $29=10,$74=1 from gameplay.
- Toolkit: TK-001 (NES `emulator.input` ignores `button/pressed`, needs `buttons` array),
  TK-002 (NES discovery stops at every JSR/indexed store; no NES call profiles), TK-003 (trace
  slowdown). No blockers with workarounds.

## Leads produced / consumed
- Produced: R1-L01..R1-L13 (all open). Highest value: R1-L02 (bank 13 tail likely code, 2 KiB),
  R1-L01 (bank 5 tail 3.5 KiB), R1-L06 (fixed-bank unreached snippets), R1-L08 (unknown-bank
  calls at $DE02/$DE05 and dispatch $DEA9), R1-L03 (duplicated bank 9/11 tails).
- Consumed: none (first round).

## Unresolved questions
- Who calls the code-like tails of banks 13, 5, 9/11 and the fixed-bank snippets? (pointer
  tables in data, unknown-bank calls, or dead code)
- Exact extents of the 10 dispatch tables not bounded by a handler start (R1-L10).
- Natural boss/ending routes; stage/room RAM layout (R1-L11).

## Deferred work
- Commentary: labels/semantics for routines and the large generic-data banks (R1-L12).
- Redirect: R1-L01..L10 with targeted traces (observed bank context for $DE02/$DEA9 in $28 modes
  8/13), pointer-word searches for unreached addresses.
