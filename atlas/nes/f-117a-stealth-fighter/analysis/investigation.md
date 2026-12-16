# Investigation ledger

## pass-001 (round 1 disassembly) — 2026-12-09

Method (scripts in analysis/pass-001/):
1. Observed instruction fetches with effective PRG context collected in bounded traced
   bursts (trace kinds=[Instruction], capacity 0) across boot, intro, title, options,
   theater map, briefing, runway, flight, weapons, INS map, landing
   (analysis/pass-001/observed-contexts.json, 13k offset/context pairs).
2. Local recursive descent (trav2.py/build2.py) from observed starts and reset/NMI/IRQ
   vectors. Banks: $C000=bank 30, $E000=bank 31 fixed (PRG mode 0, all observed contexts);
   same-window targets keep the bank; `LDA #n; JSR $E2E6` sets $A000 bank n,
   `LDA #n; JSR $E303` sets $8000 bank n (setters at bank 31 $E2E6/$E303, write R7/R6).
   JSR fall-through assumed to return. Blocks reaching BRK/unofficial opcodes are rejected
   (except observed/idiomatic NOP #imm $89, executed at bank 7 $B702,$B753,$B9AA).
   Cross-window target assumption: bank 3 at $A000 calling $8000 uses bank 2 (dominant
   observed context [2,3,30,31]; callee $967F reads $8E just set by the caller).
3. Dispatch pointers with identified consumers added as roots and classified as data:
   - bank 30 $D089 JumpTableD089 (61 words) -> $CA17 LDA tbl,Y / JMP ($00C2)
   - bank 31 $E7BD NmiStateTable (35 words) -> $E7B0 -> $43/$44, consumed by JMP ($0043) in NMI
   - bank 31 $E56E NmiSubStateTable (8 words) -> bank 7 $BA5B -> $45/$46, JMP ($0045) at $E3B4
   - bank 3 $A0F9 RtsJumpTableA0F9 (3 words, RTS trick)
   - immediate pairs `LDX #lo; LDY #hi; JMP/JSR $E282|$D15B` (SetNmiDispatch) and
     `LDA #lo; STA $41/$43/$45/$C2; LDA #hi; STA zp+1`.
   Table extents bounded by the first target/code start after the table.
4. Data: header, CHR ROM (32 x 8 KiB), CPU vectors; uniform runs >= 12 bytes;
   repeating $F0/$BE 8-byte fill pattern (with sporadic bit noise, often after 8x$41);
   generic data where every byte position linearly decodes into BRK/unofficial opcode
   or a JSR/JMP into $2000-$5FFF before reaching RTS/RTI/JMP and no control flow enters.
   Bytes from which a legal decode reaches RTS/RTI/JMP (>= 3 instructions) or runs
   >= 40 bytes were kept unknown (code-vs-data ambiguous).

Results: 43,976 code bytes (17,743 observed, 26,233 static), 472,970 data bytes,
7,358 unknown. Verification byte-identical (analysis/pass-001-verification.json).

Remaining unknowns and why: see leads L-001..L-010 in analysis/leads.json. Main pockets:
bank 4 (874), bank 21 (849), bank 2 (621), bank 14 (444), bank 24 (406), bank 31 (330:
$FE02.. unreached code stream, $EBE3-$EC22, three dead JMPs), plus ~150-300 bytes per data bank.

Not proven / hypotheses:
- Static code is structurally inferred; reachability unproven for 26 KiB.
- Generic data roles are unidentified except the labelled tables/header/CHR/vectors.
- RAM routine at $078D (L-005): its ROM template may currently sit inside a generic data region.

## pass-002 (round 2 disassembly) — 2026-12-09

Input: checkpoint pass-001 (state.json restored, 7,358 unknown bytes in 660 ranges, identical to the
r1-a ledger). Output: checkpoint pass-002 (maps/pass-002.json, byte_identical=true). Evidence and scripts:
analysis/pass-002/ (verify.py -> ledger-check.json; contract.txt; l014.txt; l015-016.txt;
l017-l011-l012-l018.txt; l020.txt; build_annotations.py -> annotations.json; apply.py; observed-upgrades.json).

Method: per-range re-check against the current map, not a replay of r1-a experiments.
- verify.py decodes every classified Code region, collects direct JSR/JMP/branch targets (fixed-bank calls
  into $A000 resolved through the preceding LDA #n/STA $4A/JSR SetPrgBankA000 to the selected bank), absolute
  operand references, neighbour region kinds, and observed fetches (pass-001 + r1-a, 31,949 contexts).
  Result: none of the 660 ranges is a control-transfer target or contains an observed fetch.
- Bank-level contract (contract.txt): Code exists only in banks 1,2,3,5,7,9,11,13,30,31; fixed-bank calls
  into $A000 resolve to odd banks 1-13 only (44 calls); only cross-window transfers into $8000-$9FFF are bank 3
  JSR $967F; indirect vectors ($41/$43/$45 via SetNmiHandler LDX/LDY immediates $D3xx-$FCxx or fixed-bank
  tables $E56E/$E7BD; $C2 via JumpTableD089); LDA#/PHA pairs push values < $8000.
- Lead-specific checks: L-014 byte diff (7 and 6 operand diffs, +4 shift), $EC27/$E807 mid-instruction;
  L-015/L-016 complete official decodes ending in RTS/JMP to classified instruction starts, no incoming refs;
  L-011/L-012/L-018 consumer index domains; code following each table starts at a referenced entry.

Outcome: all nine ready leads verified and consumed (L-011, L-012, L-014..L-020). 664 annotations:
174 bytes Code Static (L-015 56, L-016 118; reachability unproven, no caller known), 7,184 bytes Data
Static (consumer-bounded tables, stale build images, F0/BE fill, data-bank and code-bank pockets).
Also 39 Static code regions (922 bytes) fully fetched in r1-a runs upgraded to Observed (artificial
RAM-patched scenarios; no natural reachability claim).

Classification: 100.00% (524,304 / 524,304; 0 unknown). Code 44,150 (Observed 18,665, Static 25,485),
Data 480,154.

Limits / not claimed: reachability of the 174 newly classified code bytes and of ~25 KiB Static code;
semantic roles of generic data pockets; the L-014 images are classified as data because they cannot
execute correctly in this build (mid-instruction start/targets), not because their bytes are non-instruction.
Gameplay: no new runs (no byte gain available); L-003 deferred unchanged.
