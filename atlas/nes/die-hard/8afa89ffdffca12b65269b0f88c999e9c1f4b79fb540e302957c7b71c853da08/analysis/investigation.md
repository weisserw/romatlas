# Investigation ledger

## Round 1 disassembly (2026-12-06) — checkpoint pass-002

Methods (scripts in analysis/evidence/round1/):
- Observed coverage: trace contexts/edges from startup+attract+intro (cov1.json) and first-floor play (cov2.json); 7,832 unique ROM instruction starts, all with PRG context [2k,2k+1,14,15] (MMC1 mode 3, 16K bank 7 fixed at $C000).
- Bank switching: $C469 (main, retried if NMI intervened via $73/$74) and $C495 (NMI) write A as 16K PRG bank to $E000 serial port; $C3E5/$C411/... write control/CHR registers.
- Own block-level recursive descent (analyze.py): same-bank targets for $8000-$BFFF code, fixed bank for $C000+, fixed->switchable only after constant `lda #n; jsr $C469/$C495`; blocks containing BRK/unofficial opcodes rejected with propagation (none occurred). No callee pops its return address (checked all JSR targets).
- Jump tables (plan.py JT list): $C05D(18), bank2 $AA24(21), bank3 $8E5A(5), bank5 $9524(16), bank6 $80EE(4)/$80F6(10, conf 0.8), bank5 $AB9B(8, ptr -> $049C, jmp ($049C) at $F426), script opcode tables $E502/$E799/$EBA3 (20 each). Extents end at first target or overlapped jmp operand except $80F6 (first invalid word).
- Extra static root $C97B: unreferenced bank-5 trampoline identical to neighbouring ones.
- Generic data (datagaps.py): remaining PRG gaps split; spans with a >=16-byte linear decode ending in rts/rti/jmp (or falling into code) kept unknown with 2-byte guards; other pieces (>=4 bytes) annotated Data, Static, conf 0.8, with data-operand references listed.
- Banks 0-1 (32K) generic data: no execution, data-only consumers ($D636 lda $8000,y; $F452 reads via ($2E),y), observed data reads in bank 0 (reads3_offsets.json), 17-38% $00 and max valid linear run <= 57.
- Per-bank power-on stubs $xFF0 (code, view $FFF0), filler byte $xFF9 and vectors $xFFA (data); header and CHR ROM data.

Results: 99.76% classified; 633 bytes unknown (residues, see leads L1-001..L1-003).
Rejected/untested: none rejected. Reachability: Static regions are not claimed executed; Observed regions only.
Open questions: leads.json L1-001..L1-006.

## Round 2 disassembly (2026-12-06) — checkpoint pass-003

Input: pass-002 (633 unknown). Restored analysis/state.json (backup scratch/r2/state.pass-002.backup.json);
existing regions preserved except the three explicit reclassifications below. Server: scratch/r2/daemon.py
(store analysis/state.json); scripts scratch/r2/apply.py (all annotations), chk_sliver.py, rdis.py.

Independent re-checks before annotating (evidence-policy: role, exact bounds, bank context; reachability separate):
- L1-001 $EF32-$EFAC (0x1EF42/123): full decode re-read; official opcodes; internal targets $EF49/$EF4D/$EF88/$EF8C
  on instruction starts; rts at both ends; jsr $C5C9 Multiply16 x2; reads LevelSize $0493/4, $0495, $048B/C.
  Accepted Code Static 0.9. Reachability: none known (not claimed).
- L1-004 bank 6 $845B (12) / $879B (5): decoded against SndChannelSkipArgs $86B8 and handler $877B (lda #$02; jmp $86B8)
  and noise loop $83FC (reads $0C/$0D). Twins of established code; both preceded by terminal jmp. Data->Code Static 0.9.
- L1-007 $C2E4: bank-7 vector bytes $FFFA-$FFFF = 07 C2 00 C0 E4 C2 -> IRQ $C2E4; byte $40 rti. Code 1.0; data region
  1005 shrunk to $C2E5 (214 B), evidence preserved.
- L1-003 slivers (27 x 3 B) + $BC85: chk_sliver.py confirmed every sliver is `jmp abs` immediately after an unconditional
  jmp/rts of the preceding classified routine, with target = a Code instruction start in the same routine (the $BC7F
  target is the 1-byte rts $BC85). Accepted Code Static 0.85 in the neighbour's CPU view/context; reachability not claimed.
- L1-002 (8 spans, 302 B) and L1-003 data ($AFDC text, $BB3A OAM records, $8F09/$9542 music, $FF6B filler): bytes
  inspected (tile values / ASCII "Gentlemen, we are now..." / Y-tile-attr-X records / stream bytes / sparse bits);
  consumer/pointer partitions and observed data reads from r1-a1 reused (not repeated). Accepted Data Static 0.8-0.95.
- REJECTED $C7D0 (0x1C7E0, 1 B lone rts after RestoreScratch rts $C7CF): no reference of any kind (searched words
  $C7D0/$C7CF, branches, lda#-pha); an unreferenced return opcode lacks structure on its own (evidence-policy).
  Precedent $ED4A/$ED4B (rts;rts) is not analogous: $ED4B is a jump-table target (7 words at $EBB6). Not data either
  (no pattern evidence for one byte). Kept unknown. Retry only with a reference or observed fetch.

Result: 262159 / 262160 classified; 1 unknown byte. pass-003 verified byte-identical.

## Round 3 disassembly (2026-12-06) — checkpoint pass-004 (map identical to pass-003)

Input: pass-003 (1 unknown, 0x1C7E0 / $C7D0, fixed bank, prg_banks [-,-,14,15]). Restored analysis/state.json via
map.load (backup scratch/r3/state.pass-003.backup.json); map.validate ok; state saved; maps/current.json exported
(sha256 b9306eca...9731, unchanged). Script: scratch/r3/session.py.

Lead L2-001 (independent review) — REJECTED, byte kept Unknown (not classified as data):
- Re-ran `python3 analysis/redirect/r2-a1/rtspairs.py`: same 8 rts;$60 cases; no LE/BE word $C7CF/$C7D0 except the
  cpx/bne operand hit 0x1F659; no lda/ldx/ldy #$C7/#$CF. Independent operand scan over all Code: the only absolute
  (non-jump) operand in $C600-$C7D0 is `lda $C6FD,x` (SfxHoldTimes). The facts hold.
- Evaluation (evidence-policy "evaluate the claim", "several restatements ... are not independent"): constraints 1
  (bounds), 3 (no data consumer/pointer) and 4 (no fill/alignment) are exclusions equally true for an unreachable
  rts and for a stray non-instruction byte; they do not discriminate. Constraint 2: every other second-rts in the
  census is established by a jump-table reference, which $C7D0 lacks, so the precedent does not transfer. Constraint 5:
  the dead jmp slivers were accepted on operand consistency (target = instruction start in same routine); a 1-byte rts
  has no operand. Remaining positive evidence = value $60 decodes as rts, which is the policy's explicit insufficient
  case ("An unreferenced return opcode ... lacks sufficient structure on its own"; "legal decoding alone still does
  not prove code"). Code vs stray byte stays materially ambiguous -> retain unknown (goal.md).
- Reopen only with: a reference or fetch, or an independent discriminating structural constraint (e.g. source/linker
  evidence or a recoverable stub/jump-table slot convention covering $C7D0).
Gameplay: not re-run (all scenarios.json milestones visited; floor-30 run in r2-a1 already shows no $C7D0 fetch; no
coverage gain expected).

Result: 262159 / 262160 classified; 1 unknown byte. pass-004 verified byte-identical (map sha256 b9306eca...9731).

## Batch exception — manual fallback for 0x1C7E0 (2026-12-06, checkpoint pass-005)
At the user's explicit authorization (at most 10 residual bytes), the single remaining unknown
byte 0x1C7E0 ($C7D0) was annotated generic Data, meaning unknown, provenance Manual (region 1056).
This is not an observed or statically proven data role. The code-vs-data ambiguity recorded above
is unchanged and no new evidence was produced. Record: analysis/handoffs/final-fallback.md.
