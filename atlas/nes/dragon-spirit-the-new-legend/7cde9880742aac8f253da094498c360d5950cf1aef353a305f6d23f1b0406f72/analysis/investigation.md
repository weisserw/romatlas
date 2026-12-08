# Investigation ledger

## Round 1 disassembly (2026-12-06)

Game: Dragon Spirit: The New Legend (US, MMC3, PRG mode 0: $C000=bank 14, $E000=bank 15 fixed).
Checkpoint: pass-002 (maps/pass-002.json, analysis/pass-002-verification.json).

### Architecture facts established
- Reset $FFD1 (bank 15) -> $C000 init -> $CC14 -> main loop $CF85; main-state dispatcher $CF9E indexes
  35-entry lo/hi table $CFAF/$CFD2 by $36 (jmp ($0000)). NMI $CE2C dispatches via 6-entry table $CE74/$CE7A by $1C,
  then restores R6/R7 from shadows $32/$33.
- Bank switching: R6 ($8000 window) via $C3C0/$C3F5 (shadow $32, value|$30); R7 ($A000 window) via $C3DC/$C3F5/$E540/$C35A
  (values 1, 2, 11, 13). Sound driver bank 1 at $A000 with bank 0 at $8000 ($C35A/$C375 -> $A400).
- Code banks: 1 (sound driver + more), 11 and 13 (JMP tables at $A002, 18 and 21 entries), 14, 15.
  No known code calls into $8000-$9FFF; data banks 0, 2-10, 12.

### Classification decisions
- Code: observed instruction runs + static closure (analysis/tools/closure.py; inputs analysis/traces/trace_r1b.json).
  Provenance Observed = executed (some only in artificial RAM-patched states S03/S05/S06; reachability there is artificial).
  Static = closure from executed code or dispatch tables; reachability unproven.
- Data (whole-bank generic): banks 0, 2-10, 12. Checked: zero instruction fetches; zero JSR/JMP operands to any of the 92
  known fixed-bank routine entries (code banks have 8-285); no code calls into the $8000 window; bytes read as data in
  every one of these banks (analysis/traces/prg_reads.json). Bank 0 is the sound data partner of the driver; bank 2 is mapped
  at $A000 but only read via ($A6),y. Formats unresolved (lead L007).
- Data: iNES header, CPU vectors, main/NMI dispatch tables (exact extents from adjacent targets), bank 1 $A000-$A3FF sound
  sequence data before driver entry $A400. Image: CHR ROM (not CPU-mapped).
- Left unknown (23339 bytes): mixed code/table gaps in banks 1, 11, 13, 14, 15 (leads L001-L004, L006).

### Gameplay/RAM experiments
- $47/$55 area warp verified for all 9 areas (S03). $54 nonzero -> blue dragon. $51 lives. $36 writes ineffective (S07).
- Boss/ending unreached: HP/invincibility contract unknown (S04, lead L005).

## Round 1 commentary findings (2026-12-06)
- Object-script VM (bank 15 $E1FB/$E25E) with 256+54-entry opcode tables at $E2D2-$E53D (Unknown);
  267 decoded table targets fall in Unknown bytes -> lead L008 (analysis/commentary-table-targets.json).
- Data-bank consumers mapped (see L007 note); bank 1 records read via $8000 window at $8990 (L001 note).
- Details: analysis/handoffs/round1-commentary.md, commentary/uncertainties.md.

## Round 2 disassembly (2026-12-07)
- Applied verified r1-a1 proposals L009 (code), L010 (data), L011 (pad-2 debug routine, structural only, reachability unknown). Checkpoint pass-003 (byte-identical).
- Verification artifacts: analysis/round2/verify_proposals.py/.json, verify_targets.py, apply_r1a1.py.
- Remaining unknown (4 B, lead L012): bank 13 $B618-$B61A ("stx $0F; rts" skipped by jmp $B61B; resembles the $B6C4 epilogue but unreferenced) and bank 14 $C15C ($A8 before NtStep dispatch $C15D; no reference).
- Ending (L005/S11): state-12 maiden scene hangs from area0_clear_state12.json even with $47=0; joypad polled ($2A held bits); object-VM button ops $FD75-$FDB4 branch via $F01D. Exit condition unresolved (redirect).

## Round 3 disassembly (2026-12-07)
- L012 accepted (both pieces, independently): bank 13 $B618-$B61A (`stx $0F; rts`, conf 0.6) and bank 14 $C15C (`tay` A-entry of NtAddr_Step, conf 0.5, weaker) as Code, Static; structural claim only, reachability unknown (no caller known; not Observed, not dead). Rationale in analysis/leads.json L012 attempts and analysis/handoffs/round3-disassembly.md.
- Trace conflict check (bounded): analysis/traces/trace_r1b.json, r1-a1 trace_bt0/trace_end1 vs current map: 0 executed ROM offsets outside Code, 0 mid-instruction starts (analysis/round3/trace_conflicts.py/.json). The round-2 redirect ending route (S10-S12) was run untraced; no captures exist, route not repeated.
- Checkpoint pass-004 (byte-identical). 0 unknown bytes remain; L013 (commentary fix) still open for commentary.
