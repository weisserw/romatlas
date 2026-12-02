# Round 3 redirect handoff (attempt analysis/redirect/r3-redirect-a/)

Input checkpoint: pass-003 (262150/262160 classified; 10 unknown bytes in 7 runs). Map, state, commentary, ROM,
toolkit untouched. Research scripts: analysis/redirect/r3-redirect-a/*.py (survey, refs, opnd, zp, immpair, vec, tables);
evidence in r3-redirect-a/evidence/. Prior leads/scenarios copies: r3-redirect-a/{leads,scenarios}.before.json.

## Ready leads (for round-4 disassembly)
- **L-024** (high) b14 $C8D1, physical 116961, 1 B -> Data: entry $11 of table $C8C0 (18 entries $C8C0-$C8D1).
  Corrected premise: the round-3 extent used only the $C8AE path (X 0..$10). Classified Code Static $C8AA does
  `LDA #$11 / BNE $C8B9` (always taken) -> `TAX / LDA $C8C0,X`, reading $C8D1. Corroboration: $C899 stores the
  same value $18 into $6C just before. CLC-entry reading of $C8D2 has no reference. evidence/c8d1-consumer.txt.
- **L-025** (medium) b15 $E764-$E765, physical 124788-124789, 2 B -> generic Data: record-2 tail. Bank 15 has two
  parallel units at stride $100 (19-byte stub $E5DF/$E6DF identical except operand pages, then 116-byte records
  $E5F2-$E665 / $E6F2-$E765). 23 marker bytes coincide at identical offsets, including the final `15` at +$73;
  record 1 (ending `E8 15`) is already Data. Against LDX $15,Y: opcode $B6 never occurs in classified code, zp $15
  is never indexed (25 scalar uses), and $E766 expects X = caller's object slot. evidence/e5f2-e6f2-parallel.txt,
  evidence/ldx-zpy-and-zp15-usage.txt.
Expected result if both accepted: 3 B classified, 7 B unknown remain (L-026).

## Searches done this pass (negative, reusable)
- Raw opcode scan of all PRG (any classification) for JSR/JMP/LDA/LDX/LDY abs(,X/,Y) operands equal to every
  residual address (+$B81F,$E7FA): 0 hits. Immediate lo/hi pairs within 16 bytes in classified code: only
  b13 $B1D0/$B1D4 CMP #$D1/#$C8 (coordinate compares, not a pointer).
- All indirect-JMP vectors ($5E,$92,$94,$96,$C3,$D5,$D7,$0752) and their writers listed
  (evidence/indirect-vector-writers.txt); every split dispatch table feeding them checked for entries within +-1 of
  a residual: only ScriptCmd $17/$29/$47 -> $98FD (the routine after $98FC, not $98FC). Script $60 -> $B821.
- No PHA/PHA (RTS-trick) dispatch exists in classified code.
- JMP-followed-by-RTS survey (evidence/jmp-rts-survey.txt): 29 JMP abs + RTS; 25 RTS are branch targets, 1
  unreferenced RTS classified ($AC7E, end of an L-017 orphan range), 3 unknown ($98FC,$CA64,$D042). $AD6A (after
  JMP ($5E)) is a dispatch-table target, not a precedent.

## Rejection review (L-026: 7 B in 5 runs, kept unknown)
Common: claim needed = code (Static) or generic data for the byte(s); bank context is unambiguous (fixed 14/15 or
bank 12/13 by neighbouring code). Decisive evidence for each: no reference of any kind (scans above), not fetched in
S1-S27/T3-T5 coverage, no consumer read. What this rules out: a known entry or a known table read; it does NOT prove
dead code or data.
- b12 $98FC `60`: between tail `JMP $CE56` and script entry $98FD. Code reading = unreferenced 'rts' line after a tail
  JMP (habit visible in 25 referenced cases). Data reading = padding byte; no consumer. Combined constraints (code
  neighbours, habit) only restate "instruction-shaped byte in a code stream"; policy: an unreferenced return opcode
  lacks sufficient structure on its own. Insufficient either way.
- b14 $CA64 `60`: same shape (JMP $CB71 / JSR-target $CA65). Same conclusion.
- b14 $D042 `60`: JMP $CFFC / 3-byte table $D043 (LDX $D043,Y, Y>=0 never reaches $D042) / code $D046. Data neighbour
  exists but no consumer covers $D042; same conclusion.
- b13 $B81E-$B81F `A9 F4`: falls into RTS $B820 (branch target of $B80F). Would be "return A=$F4" like $B818 path,
  but no entry; script table has $B821, not $B81E. Insufficient.
- b15 $E7F9-$E7FA `18 60` (CLC/RTS): after RTS $E7F8, before $E7FB table (read only as $E7FB,Y). No entry, no vector,
  no consumer. Insufficient.
Strongest competing interpretation for all five: unreachable source-level code. A revised test would need a policy
ruling that an unreferenced RTS directly after JMP in a code stream counts as Code Static (precedent $AC7E), or a new
reference. No such test can be run from current evidence; terminal for these unless new evidence appears.

## Gameplay
No emulator run (scenarios.json R3R-gameplay-status). Blimp reward contract found statically (script 22 'Other' path:
touch -> ProgressFlags |= $82, page $87, already visited in S19); blimp damage/spawn condition and boss defeat still
unknown. None of the residuals lies on any control-flow path, so coverage cannot plausibly execute them.

## Next cycle
Justified: one disassembly pass for L-024/L-025 (3 B). After that, remaining 7 B are blocked (L-026); no further
redirect cycle is justified without new evidence. Disk: scratch not used; ~1.3 GB free.
