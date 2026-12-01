# Investigation ledger

## Round 1 disassembly (2026-11-30)

### Bank model (basis for all static code claims)
- MMC1, PRG mode 3: reset stub writes control $1E via $9FFF ($FF95: `lda #$1E; jsr $FFBA`), i.e. 16 KiB PRG switching at
  $8000 with bank 7 (8 KiB banks 14,15) fixed at $C000; CHR 4 KiB mode. Observed contexts always show prg_banks [2n,2n+1,14,15].
- Every 16 KiB bank ends with a byte-identical stub $FF60-$FFF8 (reset init, MMC1 serial-write helpers $FFBA/$FFCE/$FFE2),
  one filler byte $FFF9 and vectors NMI=$F5DC RESET=$FF60 IRQ=$F633. `$FFE2`: `sta $03FB` then five `sta $FFFF`/`lsr`
  = select 16 KiB bank A at $8000 ($03FB = current bank shadow).
- Bank changes happen through `lda #n; jsr $FFE2` (or with A from a table in level loaders, e.g. $F309/$F346 etc.).
  Far-call trampolines in bank 7 ($ECDB-$EDB7 etc.) push $03FB, switch, JSR into $8000 code, then `pla; jmp $FFE2`
  (restore). Model in tools/walk.py: a JSR returns to its fallthrough with the caller's bank; `jmp $FFE2` returns.
  The model reproduced every one of the observed instruction contexts (0 observed starts missing) with 0 decode conflicts.

### Jump tables
- Manual: analysis/jump-tables.json (bank1 $80AD/$8722/$8BD5, bank4 $8789 (54 init handlers) and $8A95 (54 per-frame
  object handlers), bank6 $8464; split lo/hi sprite-format table $DD5C/$DD64 used by `jmp ($0024)` at $DE64/$DEF0/$DF38).
- Auto (tools/jtdetect.py, analysis/jump-tables-auto.json): `lda T,i; sta zp; lda T+1,i; sta zp+1; jmp (zp)` with the
  table ending exactly at its lowest target. 13 found (bank 2 x2, bank 4 x11 inline state tables after object handlers).
- Unresolved: bank 6 `jmp ($000C)` dispatchers at $8373/$83D4/$8461(resolved)/$88C9 use split tables whose values are
  not plain code addresses (music driver; needs semantic work). `jmp ($FFFC)` at $C20C = soft reset via vector.

### Generic data rule (tools/build_data.py)
- Rule A: unknown PRG bytes in a run >= 32 bytes not covered by any linear decode of >= 12 official non-BRK
  instructions. Calibration on the 44,576 bytes of identified code: 109 bytes fail coverage, 0 runs >= 32 (5 runs >= 16).
- Rule B: clusters of observed CPU data reads (analysis/observed-reads.json, reads outside code).
- Code-plausible pockets inside data areas remain Unknown (residuals listed in progress.md / handoff).

### Stage index experiment
- $0499 = stage index into the 3-byte table $F4C4 (type, param, music?). type 0 -> bank 1 $A85F (platform engine,
  param 0..15 = section), type 1 -> bank 2 $8000, type 2 -> bank 3 $8060, $FF terminates (stage 22).
  Patch recipe: at the "THE STORY SO FAR" screen (snapshot `story`), write $0499=S, press A.

## Round 2 disassembly (2026-12-01) - pass-002

- Independent gap check (analysis/disasm/r02/verify_gaps.py -> gap-check.json): decoded every Code region with its bank view; 0 control-flow
  targets and 0 observed opcode fetches in the 179 pass-001 gaps; 56 gaps read by indexed loads. Hex review of the most decode-plausible
  gaps confirmed text/tile/attribute/pointer content.
- Bank-6 dispatch tables re-decoded (X = raw command byte, bases +$80/+$F0); handlers $8430, $85F8, $8714, $88EA annotated as code
  ($8714/$88EA corrected from rule-A Data). Command tables labelled; NotePeriodTable split.
- Music data (music.py), StopSoundEffect $8077 + wrapper $ED96 (Static, no caller), and L010 routines (Static, no caller) annotated;
  `jmp $C206` stubs and lone rts bytes kept unknown (single unreferenced instruction; no discriminating evidence). Lead outcomes in analysis/leads.json.
- Result: 9 unknown bytes; checkpoint pass-002 verified byte-identical.

## Round 2 redirect (r02)
- L012 residuals: jmp stubs -> L013 (code, Static, dead stub); lone rts x3 remain unknown (analysis/redirect/r02/residual-review.md).
- Rule-A re-check (cf_into_data, fallthrough, ruleA_calls): negative; no further targeted re-check proposed.
- Q1-Q3 -> L014/L015 (role refinements). derm stage-select cheat confirmed (scenarios S-r02-derm-stage-select).

## Round 3 disassembly (2026-12-01) - pass-003
- L013: the bank-4 `jmp SoftReset` stubs (0x12DCF-0x12DD1, 0x12E16-0x12E18) are Code, Static, conf 0.6, prg_banks [8,9,14,15]. The
  structural evidence is target identity, exact fit, type-9/type-36 copy correspondence and the $F62A idiom. Reachability: no known entry.
- L014: bank-6 0x1A70B-0x1A79C is music patterns 94(tail)-100. pattern100 ends with $80 at $A78C. 0x1A79D-0x1BF6F is unused fill
  (generic data).
- L015: bank-7 tail: Padding 0x1F653-0x1F68F; DpcmSample0 0x1F690-0x1F88F; DpcmSample1 0x1F890-0x1FDA0; generic continuation
  0x1FDA1-0x1FE3C; fill 0x1FE3D-0x1FF6F. The sample bounds come from the DMC tables $88FD/$88FF.
- Unknown: 3 lone $60 bytes 0x001EA, 0x184DC, 0x1EF1D (r02 review retained).

## r03 redirect (round 3, pass-003)
- Lone $60 residuals: immediate-pair/pha-push, indirect-jmp vector, RAM-code and skeleton-copy searches negative
  (analysis/redirect/r03/avenues.json); unchanged r02 rejection; remain unknown.
- Boss arena (section 5) reached via artificial pit bridge; fight blocked by missing arena floor collision in patched state.
