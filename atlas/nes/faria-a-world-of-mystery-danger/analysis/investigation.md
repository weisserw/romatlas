# Investigation ledger

## Round 1 disassembly (checkpoint pass-001)

### Platform model (verified)
- MMC1 in 16K PRG mode with 16K bank 7 (8K banks 14,15) fixed at $C000. All 18,178 observed context roots
  had prg_banks [2k,2k+1,14,15] and cpu addresses matching this model (scratch check, see progress.md).
- MMC1 serial writes: $C889 (A=value, $84 = register 0..3 -> $9FFF/$BFFF/$DFFF/$FFF9).
- Far call: `LDA #idx; JSR $C075` -> tables $D2F4 (lo), $D36E (hi), $D3E8 (16K bank), 122 entries; return trampoline
  pushes $C0B3 so callee RTS lands at $C0B4 which restores the previous bank.
- Dispatcher $E3C9: index (A-$F5)*2 into 11-word table $E3DD, `jmp ($0002)`.
- Joypad: $CA92 raw read (8 bits each pad, $4016|bit1 via $6809 scratch), $CA7F debounced (repeat until equal), result $F7.
- Frame wait: $CA5E (inc $E9, spin until NMI clears).

### Method
- tools/closure.py: recursive descent per 16K bank with official opcodes; roots = reset, NMI, 122 far-call
  targets, DispatchF5 table, all observed opcode addresses. Rejects paths that hit illegal opcodes/BRK or that
  overlap other instructions (BIT-skip overlaps accepted when inner instructions lie inside the BIT operand);
  honours `LDx #imm` + branch and CLC/SEC/CLV + branch always-taken idioms. Every observed instruction (14,015)
  was already inside the static closure except 5, i.e. the closure is consistent with runtime.
- Self-consistency: no absolute data-load operand in code targets classified code (only BIT-skip operands).
- Data: gaps between code; generic data where linear decode hits illegal opcodes (density 0.30-0.60 per gap) and
  no code-like run (>=8 official instructions ending RTS/RTI/JMP) is present; such runs and small fully-decodable
  gaps left Unknown. Uniform runs labelled as fill-like generic data (role not asserted). CHR ROM (128 KiB) and the
  iNES header classified as data by section role.

### Lead outcomes
- No prior leads (fresh workspace). Produced L-001..L-006 (analysis/leads.json).
- Rejected candidates: far-call entries 117/118 (bank 5 $9F7C/$9F92) - static paths hit illegal opcodes; left as data (L-003).

### Remaining unknowns
- 1,522 bytes in 50 ranges: analysis/round-001/unknown-ranges.txt.

## Round 1 redirect r001-a
See analysis/redirect/r001-a/notes.md and analysis/handoffs/round-001-redirect.md (L-001 verified-static; L-002 consumed;
L-003 rejected (no immediate far-call of $75/$76); battle-kill runtime attempt blocked by no weapon / WRAM not writable).

## Round 2 disassembly
Applied r001-a P1-P5 after re-verification (analysis/progress.md "Round 2 disassembly"); P6 lone RTS bytes rejected
(no references; policy) and left unknown: phys 0x0C555 (b3 $8545), 0x0DF1A (b3 $9F0A), 0x18010 (b6 $8000), 0x194DA
(b6 $94CA), 0x1D1CA ($D1BA). L-011: weapon shop not found among 5 visited start-town buildings; record at phys 0x1755D.
Remaining unknown: those 5 bytes only.

## Round 3 disassembly
L-012 (redirect r002-a R2-P1) independently re-assessed and applied: the five lone $60 bytes are 1-byte Static Code
(RTS), reachability not claimed (analysis/round-003/assessment.md). Four follow an unconditional barrier inside a code
stream (StairsStepAnim RTS, AnimateDoorRight JMP, SceneSlideshow JMP-self, UploadPalette JMP); bank-6 $8000 is the weaker
bank-start case (conf 0.6). Rejection review: the round-2 rejection's calibration was circular and its decisive evidence
(no reference) bears on reachability, not on code-vs-data; the data alternative has no reader, filler or bank-id support.
Artificial-scenario fetches from r002-a (2651 opcode starts in Static code, static_observed_union.json) recorded here, not
promoted to Observed. Unknown bytes: 0. Checkpoint pass-003 byte-identical.
