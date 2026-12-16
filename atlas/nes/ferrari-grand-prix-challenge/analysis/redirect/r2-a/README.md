# Redirect attempt r2-a (round 2)

Status: **complete** (not interrupted). Records only. The map, state, source, ROM and binary are unchanged.

## Checkpoint
- Input is pass-002. maps/pass-002.json, maps/current.json and analysis/state.json all have sha256 8516c2a3....
- Classification is 100.00% (262157/262160). The only unknown bytes are the 3 bytes of L-016.
- Lead file before this attempt: leads.before-r2a.json.

## Method
Static work. All scripts are in tools/ and their outputs in evidence/.
- `stub_tails.py`: compares the 0x95-byte reset stub at the start of each 16 KiB bank and the bytes that follow it. It also takes bit statistics of the bank-12 fill.
- `jmp_rts_sites.py` and `rts_refs.py`: list every `JMP abs; $60` pair in PRG, with its map classification, and check whether the $60 is a branch/JSR/JMP target.
- `dead_after_term.py`: lists every unlabelled classified instruction that follows rts/rti/jmp. This gives the convention for unreferenced bytes after a terminator.
- `indexed_readers.py`: looks for abs, abs,X and abs,Y readers whose base lies at or within 255 bytes below each L-016 byte.
- `obs_check.py`: checks the saved round-1 and r1-a fetch sets against the L-016 bytes and the L-017 fragments.

Runtime work (bounded, ordinary joypad input, no RAM edits):
- A daemon on its own socket (/tmp/ra-0f10d13b-r2a.sock) ran with trace capacity 0, giving the aggregate only and 0 aggregate drops.
- The run started from analysis/snapshots/r1-options.json and went: DOWN, SELECT (restore = YES), START, then name entry (A, RIGHT, A), then START. This reached state 21 and was saved as snapshots/r2a-code-entry.json.
- `type_code.py CODE` then typed a code on the grid. The cursor index is at $0508, directions are sampled every 8 frames, and A is debounced. After typing, START was pressed.
- The observed fetches are in evidence/r2a-observed.json.gz (3337 contextual roots).

## Findings

### L-016, bank 12 $8095 ($60, file 0x180a5): proposal ready, Code (Static, unreachable RTS)
- **The stub is shared.** All 8 even 8K banks start with the same 0x95-byte stub, which is pure code (observed in bank 14). Each stub ends with the SetPrgBank RTS at $x094 and holds a hard `JMP $C096`.
- **Where the byte appears.** What follows the stub differs by bank (evidence/stub_tails.txt). Banks 0, 2, 4, 6, 10 and 14 continue directly with their own body. Only bank 12 and the stale older fixed-bank image in bank 8 (L-001) have an extra $60 at stub+$95.
  - In bank 8 the $60 sits between the stub's RTS and code: `$EA`, then the old ColdStart `JSR $E8F8`, whose operands are +1.
  - The same byte therefore precedes two unrelated successors: bit-noise fill in bank 12 and code in bank 8. It belongs to the stub/body boundary of an older include revision, not to bank 12's following fill.
- **It is not part of the fill.** The fill at $8096-$80FF never sets bit 5 (0 of 106 bytes; bits 2 and 6 are each about 0.43). $60 sets bit 5, so it is not drawn from that distribution.
- **Bank 6 was built on its own.** Bank 6 code (8K 12/13) makes no reference into the fixed bank outside its stub copy. That fits a separately assembled sound bank that kept the older include.
- **No readers or references.** It has no readers (evidence/indexed_readers.txt), no JSR/JMP/branch or pointer reference, and no fetch.
- **The $8095 calls do not reach it.** $8095 is the usual body entry in banks 0-3: JSR $8095 at $C0FD and $C277, and JMP $8095 at $E6D9. None of those calls runs with bank 6 mapped, so this does not show the byte is reachable.
- **Proposed annotation.** Physical 98469, length 1, Code, Static, context prg_banks [12,13,14,15] at $8095, confidence about 0.6. Note: "unreachable RTS left at the end of an older revision of the shared reset-stub include; also present in the bank-8 stale image". The disassembly phase may instead extend ResetStubCopy for bank 12 by one byte.
- **Fallback.** If the reviewer rejects the code role, Padding is the alternative non-code reading. Data is not supported: no reader exists, and the byte is not from the fill's distribution.

### L-016, fixed $C095 ($EA, file 0x1c0a5): proposal ready, Code (Static, unexecuted NOP)
- **It belongs to the fixed bank's own body.** The $EA is not part of the include: bank 12 has $60 followed by fill, and the other banks have no $EA. In both the current fixed bank and the older fixed-bank image (bank 8, shifted +1) the byte directly before ColdStart is $EA.
- **It ran in the older build.** The older include, as shown by bank 12 which carries it, also has `JMP $C096`. In the older layout (stub, $60, $EA at $C096, ColdStart at $C097), the reset JMP lands on this NOP and falls through into ColdStart.
- **It is skipped in this build.** Removing the extra $60 moved the body down one byte. JMP $C096 now lands on ColdStart itself, so the NOP at $C095 is skipped.
- **No readers or references.** It has no readers, references or fetches.
- **Proposed annotation.** Physical 114853, length 1, Code, Static, view $C095 in the fixed-bank context, confidence about 0.65. Note: "NOP before ColdStart; executed as the reset JMP target in the older layout preserved in bank 8; skipped by JMP $C096 in this build".

### L-016, bank 12 $86DC ($60 after `JMP EffectsTick`, file 0x186ec): still materially ambiguous, stays unknown
See the rejection review in analysis/handoffs/round-002-redirect.md.
- It is the only `JMP abs; $60` site in PRG whose $60 nothing targets. The other 8 sites are branch targets (evidence/rts_refs.txt).
- The sound driver exists only once in the ROM. Its 6-12 byte context is unique, so no older copy is available to compare with.
- The ROM does contain unreferenced non-code bytes directly after a JMP: 8K bank 3 $AB8F-$AB92 (`$14 $12 $15 $13`, Data). That gives the data reading a local precedent.
- A JSR-to-JMP tail-call edit would leave such an RTS behind, but nothing in this driver supports that edit (its other 2 `JMP EffectsTick` sites have no RTS after them).
- Code and non-code are therefore equally unsupported. No reader, reference, fetch, fill pattern or alignment reason exists ($86DD is not aligned).

### L-003, restart-code entry: verified, ordinary input
- **Grid alphabet.** The grid reads `4BCD7FGH8JKLMN9PQRST6VWX5Z`: the vowels A, E, I, O, U and Y are drawn as 4, 7, 8, 9, 6 and 5 (evidence/r2a-grid-zoom.png). This explains the digits in the external codes.
- **Monaco code.** `HKVMPJNQFKBWBWBSBPBPB` gave RoundIndex $0358=3 and ChampionshipMode $70=8. The flow was 21 -> 5 -> 9 (restored drivers table, r2a-after-code.png) -> 17 -> 19 -> 2, reaching "MONACO GRAND PRIX, ROUND 4" (r2a-monaco-next.png).
- **Final-race code.** `CZV8LN4FSLJBFRFSFBFBB` gave $0358=$0F and reached "AUSTRALIAN GRAND PRIX, ROUND 16" (r2a-final-intro.png). This was exported as snapshots/r2a-final-round-intro.json.

### Reachability side-result (new lead L-018)
- In this session, 16 regions classified Code/Static had observed opcode fetches (evidence/static_regions_now_fetched.json). They include:
  - the State21 entry and decode paths (bank 7 $A0DF-$A3xx);
  - State09/State02 parts (bank 4 $914C, $93A4, $9429, $95DB);
  - bank 6 $97AE, $996A and $9DFB;
  - sound $844A, $8525 and $8792.
- The disassembly phase can raise these regions' provenance (to Observed, or split them). This does not change classification.
- **The L-016 bytes were not fetched** in this session or in any saved session. The L-017 fragments have no fetches in the saved round-1 and r1-a sets (evidence/obs_check.txt).

## Frontier / continuations
- No remaining avenue on $86DC has a discriminating method. Anything that could decide it would be new evidence: a second copy of the driver, or a reference.
- Manual-transmission driving was not exercised. It only touches classified, observed driving code, so no unknown byte depends on it.
