# Investigation ledger

## Round 1 disassembly (pass-001, 2026-12-09)

Game: F-15 Strike Eagle (MicroProse 1991), MMC3, PRG mode 0 throughout (all $8000 selector writes
are $80-$87): $C000 = bank 30 and $E000 = bank 31 fixed; R6 -> $8000 via $F561, R7 -> $A000 via
$F548/$FF35 (both take the 8 KiB bank in A). Vectors: NMI $F130 (dispatches `jmp ($0000)`),
RESET $F97C, IRQ $F12F (RTI).

### Method
1. Traced scenarios (aggregate-only instruction coverage + contextual roots): traces/run1 (boot ->
   title -> options -> name -> rank -> mission select -> briefing -> runway -> flight/combat/WSO),
   traces/run2 (all 7 theaters to flight; BASRA fully), traces/run3 (crash -> sortie score -> awards
   -> game over). 10950 distinct observed opcode offsets; all fall inside code banks 1,3,5,16,17,18,30,31.
2. Local bank-aware recursive traversal (scratch/static.py, scratch/grow.py) seeded with every observed
   (address, prg_banks) root plus vectors; tracks `lda #n / jsr $F561|$F548|$FF35`; after any other JSR
   only the caller's own slot is kept (switchable slots invalidated); unresolved $8000-$BFFF targets
   stop. Toolkit discovery could not be used for this (TK-002).
3. Jump tables (scratch/tables.json): SoundCmdJumpTable $CCDE (51 words, consumer $C863),
   ScreenStateJumpTable $FB15 (17 words, consumer $FB03, bank 17 targets verified by decode and
   observed slot context).
4. Gap-start roots: a gap start in a code bank becomes a static root only when its linear decode is
   clean to RTS/JMP (>=6 instructions or calls/jumps into established code) AND the full static
   traversal from it has no illegal/BRK/cross-slot diagnostics. Accepted after all traces (22):
   1:$B317, $B373, $B3A0, $B3B9, $B3D2 (these five are exactly the RTS-dispatch table at $B3D5,
   words = entry-1), 3:$A292, 5:$A000, $A01D, $A059, $A0DD, $A183, 17:$B462, $B4AF, $B62C, $B910,
   18:$8619, $8695, $8973, $89C1, $8A64, $9575, 30:$CB25. Manual roots (scratch/manual_roots.json)
   with recorded reasons: bank 17 $B4EC, $BCAD, $BCCB, $BD28, $BD85, $BE6B, $BF27 (code following
   $FF-delimited text such as PLANES/DOWNED, LANDING SCORE, SORTIE SCORE, YOU ARE PROMOTED/DEMOTED TO),
   bank 18 $93B2/$93B7/$93BC/$93C1 (lda #imm / jmp $93C3 stub family).
   Static code confidence: 0.9 (reached from established code) / 0.75 (gap/manual root).
5. Data: every remaining PRG gap was scanned (scratch/gapscan.py) for clean decode runs (>=4
   instructions with a store ending RTS/JMP); none remain except two rejected repeated-pattern false
   hits (bank 16 $8AE1 `lda ($b1),y` x N, bank 17 $A812 `lda #imm` x N). Data banks were surveyed in
   256- and 64-byte windows; the few code-like windows are uniform runs/fill ($01.., $10.., $F0/$BE,
   $31.., $98.., $0D..). No observed execution in any data bank.
6. PCM: sound handlers in bank 30 call $CAB5 (banks Y/Y+1 at $8000/$A000) and $C947 (stream
   ($C4),y >> 1 to $4011). 13 sample descriptors give exact extents in banks 8/9, 10/11, 12/13,
   26/27, 28/29 (labels PcmSample_BB_AAAA). Tails are $00/xx alternating or repeated fill.
7. CHR ROM: 32 Image regions (2bpp pattern tiles, PPU-only).

### Results
ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).
Code 36483 bytes (observed 22532, static 13951), Data 225677, Image 262144. Per-bank table in
analysis/progress.md. This is structural classification only; formats of most generic data blocks
and natural reachability of static-only code are unresolved (leads L001-L006 in analysis/leads.json).

### Residual uncertainties (for commentary/redirect)
- Static-only code from gap/manual roots (confidence 0.75) could still contain mis-identified data;
  natural reachability is unproven. Highest value checks: bank 17 landing/promotion code,
  bank 18 $8619-$8CF5 and $93B2-$946E, bank 5 $A000-$A27D.
- Generic data blocks have no format claims (e.g. bank 30 $C000-$C34F, $CD44-$D365 likely sound data;
  bank 31 $E774-$EA8D, $F57A-$F97B tables; bank 16 $833C+ pointer-table + records; bank 17 $A000-$B2D7).
- Bank 14 is generic data though its start resembles PCM; no sample descriptor references it.
- Indirect dispatch sites seen: jmp ($0000) NMI handler, ($00B0) $FB12, ($00B6) $FEEB, ($00C2) $C86D.
  Immediate stores to $00/$01 found targets already classified except unresolved-bank $800C/$A27E.

## Pass pass-002 (round 2 disassembly)

- L002 (verified): reused saved r1-a contexts (analysis/redirect/r1-a/exp_*.json) per instruction start
  (scratch/pass002/cov.py -> cov.json). Full fetch -> Observed (artificial noted); partial -> Static + fetched/total
  counts; observed gap roots raised 0.75 -> 0.9. Static callers re-checked in ROM: 1:$B3D5 RTS table (targets
  $B317,$B341,$B373,$B39D,$B3A0,$B3B9,$B3D2), 11 jsr $A0DD in bank 5, jsr $B62C at 18:$95EE, 17:$BC0E-$BC33
  ldx/ldy #$93xx + jsr $FF13 per GameMode $0110. 17:$B462, 17:$BE6B, 30:$CB25 still callerless (static evidence kept).
- Natural run (options GameMode cycling, scratch/pass002/opt_run): 18:$93B2-$946E stubs and 17 region id 474 Observed.
- Artificial run ($0110=3 at precrash, scratch/pass002/twop_run): PlayerStatusScreen two-player paths 18:$8D3D,
  $8E59, 30:$CC6E, 31:$E1FA fully; 18:$8D5C/$8E7B/$8973 partially. Gain small (63 bytes) -> gameplay stopped.
- L007 (verified): consumers re-derived from code: 3:$B4C5/$B4D3 ($B71A index, $EEE9 bank byte); 18:$8BBC ($0109&$E0
  + $8BF6, 8x32); 17:$BDB3 ($9F1D,x, cmp #7, ldy #9); 17:$BE03/$BE1A + ldy #$1D; 17:$B857.. DrawFixedText 2X-1;
  BuildPassword $B556/$B565. DMC: $CA68 path => $4012=$00/$4013=$2D (721 bytes); $CAA5 -> $CA71 with X=$50,A=$C1,
  Y=$20 => $4012=$05 ($C140)/$4013=$20 (513 bytes); carry-in affects only $C9. Computed, not runtime-verified.
- Remaining: 306 Static code regions (11933 bytes) without fetch evidence; generic data banks 6,14,15,19-25 formats
  (L003/L004/L005 open).

## Pass pass-003 (round 3 disassembly)

- L009 (verified, map part): re-decoded ids 445/446/448/450/452/454/455/456/608 against analysis/redirect/r2-a/takeoff_nat_cov.json
  (counts match takeoff_newcov.txt); takeoff_trace_nat.py writes no memory (natural). Fully fetched regions sum to 162 bytes
  (r2-a said 118). 1:$B3D5 RTS words re-read. 17:$B462 ladder X=$10..$60/Y=$B5 -> bank-25 palettes (bytes checked); no PRG store
  to $016E/$016F (only 17:$BE6B lda); 30:$CB25 ldx #$35/lda #$D3 -> stream $D335-$D33E ($FF-bounded). DMC trace: 721 consecutive
  $C000-$C2D0 then 68-read restart, bank 30 at $C000, artificial=false -> DmcSampleA Data/Observed.
- Commentary items of L009 remain pending. Remaining static-only code 11771 bytes; L003-L005 open.

## Pass pass-004 (round 4 disassembly)

- L010 (verified, map part). scratch/pass004/review.py re-decoded the 56 regions against analysis/redirect/r3-a/cov/*.json.gz:
  - Natural set = missile_nat + debrief. Artificial set = lowB, lowctl, pause_alt, pause_alt2. Prior set = r1-a exp_* (artificial), traces/run1-3, pass002 runs and r2-a takeoff.
  - Status and counts match static_coverage_gain.json.
  - No misaligned fetches and no fetches in Data/Image regions.
  - Each region's slot bank matches every recorded run context.
  - missile_nat.py makes no RAM or register writes. exp2 lowB and lowctl patch $1A/$1B = 3,0.
- Result: 6 regions (46 bytes) are natural Observed, 34 regions (958 bytes) are Observed with artificial contribution, and 16 regions (1477 bytes) are partial and stay Static.
- Remaining static-only code is 10767 bytes. L003-L005 are still open. The L010 commentary items are pending.
