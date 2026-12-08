# Investigation ledger

## Round 1 disassembly (checkpoint pass-001)

Method summary (details: analysis/handoffs/round-1-disassembly.md):

1. Observed code: 7290 unique ROM opcode addresses from bounded traced scenarios (analysis/scenarios.json)
   merged in traces/observed.json (local). All observed instruction runs annotated Code/Observed with
   effective bank views ([2n,2n+1,14,15] for 16K bank n in the switch window; [null,null,14,15] for fixed bank 7).
2. Static code: analysis/tools/sa.py recursive descent from observed roots and vectors (RESET $C000, NMI $C0BE).
   Rules: follow branches/JMP abs/JSR; fall through after JSR except JumpTableDispatch $C63E (pulls its return
   address); stop at RTS/RTI/JMP/BRK/undefined opcode; branches preceded by LDA/LDX/LDY #imm or SEC/CLC that are
   always taken end the block; fixed-bank JSR into $8000-$BFFF only with bank from a preceding `LDA #n; JSR $C223`.
   No static path hit an undefined opcode/BRK (0 diagnostics) and no instruction overlap occurred.
3. Inline dispatch tables after JSR $C63E (13 tables, word entries at JSR+3) sized to the first following
   instruction start / lowest target; entries used as static roots; tables annotated Data.
4. Structural data: iNES header; CHR ROM (Image); 16K-bank vector copies; power-on reset stubs (4-byte Code,
   view $C000 with that bank, confidence 0.7) + 12-byte tails; $FF runs >=16 bytes (Padding); $FF-terminated
   text strings in the game encoding (Text, >=3 consecutive strings, >=50% letters).
5. Generic data: remaining gap intervals where no linear decode starting at any byte reaches RTS/RTI/JMP or a
   conditional branch after >=12 bytes without an undefined opcode/BRK (Data, Static, confidence 0.6).
   Sensitivity check: the same test marks 96% of bytes of known code regions as code-plausible, so code is
   unlikely to be hidden in these intervals; bytes covered by any plausible decode (+2 bytes margin) stay unknown.
   Spot check: all 36 code->generic-data boundaries end with RTS or JMP.

Reachability: Observed regions were fetched in round-1 scenarios (some artificial: forest, battle, ending; see
scenarios.json). Static regions are structural inference only; no unused/dead claims are made.

Open items: leads L-001..L-008 in analysis/leads.json. Specific roles of most generic data (pointer tables at
$8010 of each bank, map/graphics data, text consumer) are not yet identified.

## Round 2 disassembly (pass-002)

Scripts/evidence: analysis/r2/ (common.py RPC helpers; l010c.py, apply_l010.py, apply_l011.py, apply_data.py, apply_resid.py,
s14b.py; changes.json = every map edit with lead/id/range; changed_ranges.txt; s14_*.json).
- L-010: toolkit analysis.discover_context from the L-009 table entries + $BA3B/$89AE with explicit prg_banks ([2n,2n+1,14,15];
  fixed-bank roots [null,null,14,15]). Toolkit stops after JSR and indirect/indexed stores (TK-003), so roots were closed over JSR
  targets and non-terminal fallthroughs (stores verified to hit RAM: $F2 = sound track pointer into $0400). Result 1178 B, identical
  to redirect disc.py. $ECF5-$ECFF = "MASTER"/"LEVEL" text (LDA $ECF5,X/$ECFB,X); preceding BNE $ED0B always taken (after ORA #$30).
- L-011: each fragment disassembled and checked: complete instruction sequences using documented RAM/IO, ending in RTS/branch or falling
  into existing code; xref found no references. Code Static conf 0.55, reachability unresolved (not claimed unused). $876F-$8770 Data.
- L-012..L-016: proposal ranges checked to contain no Code/Text; unknown gaps inside the independently delimited structures were
  annotated as Data (Padding for the $FF fill $9829-$982F) with structure role in evidence; existing regions untouched.
- Residual 649 B (25 gaps): hex review showed palettes, tile rows, coordinate pairs, word tables, box layouts, and the 3-byte tail of
  SndControlHandlers; all annotated generic Data (conf 0.6) with per-gap rationale.
- Gameplay S14 (artificial): inn save writes PRG-RAM $6004-$603D; battle victory with $5C=$7F (Exp 0->1); guild level-up not reached.
  Probe with tracing on exceeded its time budget (TK-002) and was killed; reruns used tracing off (no new coverage claims).
