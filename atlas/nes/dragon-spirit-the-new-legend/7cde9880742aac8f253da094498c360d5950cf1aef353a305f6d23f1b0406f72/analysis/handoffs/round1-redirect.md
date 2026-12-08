# Round 1 redirect handoff - FINISHED (proposals ready; another round warranted)

Attempt: r1-a1 (analysis/redirect/r1-a1/; research record notes.md). Input checkpoint pass-002
(map sha256 72c549...33d9, 23339 B unknown) - unchanged; ROM, map, state and source not modified.

## Ready leads for the next disassembly pass (analysis/leads.json)
- L009 (high) code, 7655 B, 157 runs (bank 11: 448, 13: 1333, 14: 1006, 15: 4868), Static.
  Recipe: `python3 analysis/redirect/r1-a1/tools/closure2.py` (read-only; 0 conflicts, 0 undecodable,
  0 unproven JSR fallthroughs, 0 unresolved targets) and annotate proposals.json `code_main` runs with
  their `context_prg_banks`. Roots: complete tables ObjOp 256 / ObjOpX 54 ($E2D2-$E53D), PatternOp
  ($EAC8), DeathEffect 1..32 (Lo/Hi/Sfx = 82-byte gap exactly; entry 32 = $AD4B), StageOp $E0-$FA,
  PpuCmd $00-$36, NtStep 1..8, plus commentary targets. Fallthrough rule: stack-depth contract proof
  (PLA;PLA abort exits allowed), mapper helper bank effects, MMC3 register semantics.
  Runtime check: boss/clear traces (r1-a1/traces/trace_bt0.json, trace_end1.json) executed 740 new
  opcodes inside L009, all at predicted instruction starts -> those may be marked Observed (contexts
  in the trace files; artificial RAM-patched scenarios S09/S11).
- L010 (high) data, 15502 B, 64 ranges with per-range rationale (proposals.json `data_main`): tables
  with named consumers, bank-1 $8990 layout pointer table + text records + $FF fills, $FF fill
  $FF9A-$FFD0, ID string $FFE0-$FFF9, 16-direction vector table $EBC5-$EC04 (no consumer found;
  pattern evidence). Every range: no control-flow reference from the 11176-instruction closure,
  max terminated decode run <= 26 B, no observed execution in new traces.
- L011 (medium) bank 14 $D9D9-$DA8A (178 B): unreferenced pad-2 debug routine; code 153 B + tables
  $DA48 (12) / $DA54 (13) bounded by its cmp limits and exactly filling up to jsr target $DA61.
  Structural only; no caller. Accept or leave unknown on review.
If L009-L011 are accepted: 23335 / 23339 bytes classified; residual 4 B (bank 13 $B618-$B61A
`stx $0F; rts` skipped by jmp $B61B, no reference; bank 14 $C15C one byte before NtAddr_Step, no
reference) - genuinely ambiguous code-vs-data; keep Unknown with that note.

## Coordinator review items
1. Data banks 0, 2-10, 12: no code evidence. No JSR/JMP into $8000-$9FFF anywhere; $A000 targets only
   with banks 1/11/13 mapped; bank 2 (only data bank mapped at $A000) is only read via (ptr),y; all 13
   JMP (ind) vectors come from code-bank tables or a saved return address; 0 fixed-entry JSRs, 0
   LDA#/STA idioms, 0 hardware-register accesses in 90 KB; longest code-like run 38 B (sound data).
   Classification stands on positive non-code evidence (L007 verified). No reclassification lead.
2. Bosses/ending: contract found - 0<$4D<$20 skips the hit check, $50 bit7 disables terrain death
   ($81:$80 is MapPpuAddr, not progress; use $84/$85 and $A6/$A7). Area-1 boss reached and killed
   naturally with bombs (A shots do not damage it) -> area clear -> area 2 (S09, traced). Area 9
   stalls in a stone room (StageScriptPtr $9601, S10). Ending path statically: state 12 ($D935) with
   blue dragon and area 8 -> $D980[8]=9 -> state 13. Patch $47=8 during state 12 shows a maiden text
   scene that never advances (joypad not polled) (S11). Credits not reached.
3. L008/L006/L001-L004 resolved into L009/L010/L011 above.

## Remaining frontier / next redirect
- Ending: (a) decode the stage-script op parked at bank-8 script $9601 (stage op handlers are in
  L009) to release the area-9 room, then kill the area-9 boss with boss_fight.py ... auto bomb;
  or (b) analyse the state-12 object scripts (types $E1/$E7) for the op that exits state 12.
  Reaching state 13 would execute ending/credits code and upgrade provenance; no unknown bytes depend on it.
- Untested shortcuts from commentary (pad-2 A+B+Up at power-on, title area-select code) - not needed
  given RAM warps; left untested.

## Another round?
Yes: disassembly should validate/annotate L009-L011 (~23.3 KB), then commentary for the new code
(object-script opcode handlers, stage ops, death effects), then redirect for the ending frontier
and the 4-byte residual. No terminal rejection review is needed now (not a terminal handoff).

## Artifacts
analysis/redirect/r1-a1/: notes.md, proposals.json, closure2.json, closure2_dbg.json,
gaps_after_closure2_*.json, databank_scan.json, unknown_complement_initial.txt, tools/ (lib, closure2,
tables, proposals, covcheck, route_invuln, boss_fight, advance_text), traces/, snapshots/ (same-build).
