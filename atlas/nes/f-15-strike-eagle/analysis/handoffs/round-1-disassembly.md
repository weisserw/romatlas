# Round 1 disassembly handoff (pass-001)

**Scope:** fresh workspace. Ran inspect and baseline, then one disassembly pass: traced gameplay,
bank-aware static traversal, jump tables, gap-root code, and whole-ROM data/image classification.
Game: F-15 Strike Eagle (MicroProse 1991), MMC3 PRG mode 0 ($C000=30, $E000=31 fixed).

**Checkpoint:** `pass-001`. The map is maps/pass-001.json (sha256 7e4beed1...588a) and the source is generated/pass-001.
Verification is in analysis/pass-001-verification.json: ok=true, byte_identical=true. map.validate ok.
The store is analysis/state.json and the export is maps/current.json.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

**Per bank** (full table in analysis/progress.md). No bank has unknown bytes.
- Code banks:
  - 1: 8116 code + 76 data
  - 3: 4329 code + 3863 data
  - 5: 1603 code + 6589 data
  - 7: 87 code + 8105 data
  - 16: 828 code + 7364 data
  - 17: 2994 code + 5198 data
  - 18: 7703 code + 489 data
  - 30: 5222 code + 2970 data
  - 31: 5601 code + 2591 data
- Pure-data PRG banks: 0, 2, 4, 6, 14, 15, 19-25.
- PCM sample banks: 8-13 and 26-29 (13 sample regions with exact extents, plus fill tails).
- Header: 16 bytes of data. CHR: 262144 bytes as 32 Image regions.
- Code totals: 36483 bytes (22532 observed, 13951 static-only). Data: 225677 bytes.

**Findings:**
- Three bank-switch helpers set the PRG banks: $F561 (R6, $8000) and $F548/$FF35 (R7, $A000).
- The NMI dispatches via `jmp ($0000)`. The joypad is read at $E1B3 into $11.
- Screen/state dispatch: $0100 is the screen id, $0104 is the state and $0105 the sub-step. ScreenStateJumpTable is at $FB15.
- SoundCmdJumpTable is at $CCDE (51 entries). The PCM player is $C947, which writes $4011; $CAB5 selects the sample banks.
- Bank 1 has an RTS-dispatch table at $B3D5.
- Details are in analysis/investigation.md.

**Leads:**
- Produced: L001 through L006 (analysis/leads.json).
- Highest priority: L001 (RAM contract for screen state, to reach landing/promotion/mission-success/ending) and L002 (confirm the static-only gap/manual-root code).
- Consumed: none (fresh workspace).

**Scenarios visited** (analysis/scenarios.json, traces/run1-3):
- boot/intro, title, options, name entry, rank, mission select
- all 7 theaters to flight
- runway takeoff, flight and air combat (gun, missile, MiG kill), WSO screen
- crash, sortie score, awards, game over

Snapshots are in scratch/snaps/ and traces/run1/.

**Unresolved questions:**
- Whether the static-only code (confidence 0.75 roots) is reached naturally.
- Formats of the generic data (sound data in bank 30, tables in bank 31, data banks, bank 14).
- Two NMI-pointer targets with unresolved bank: $800C and $A27E.

**Deferred work:**
- Not yet reached: mission success/landing, carrier landing, promotion, two-player check, ending. Needs L001.
- Read-trace consumers of the data banks (L003-L005).
- Commentary: labels are currently placeholders (Sub_XXXX / Bxx_Sub_XXXX, plus Reset/NMI/IRQ and the named tables).

**Toolkit issues** (analysis/toolkit-issues.md, none blocking):
- TK-001, confirmed bug: NES `emulator.input` silently ignores `button`/`pressed`; it needs `buttons`.
- TK-002, missing feature: MMC3 discovery stops at every JSR and indexed store.
- TK-003, missing feature: tracing slows the emulator about 10x.

Server processes were stopped. Working scripts are in scratch/ (rpc.py, static.py, grow.py, build_map.py, build_data.py, tracerun.py).
