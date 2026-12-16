# ROMAtlas core fork

Upstream: https://github.com/jsgroth/jgenesis
Revision: 7b3cc06196f9cb9ac5cb067ffb3cdbc8c4efe282 (v0.11.4).
License: GPLv3; see LICENSE. Preserve all upstream attribution.

Only core/config dependencies are included. No frontend, commercial game ROM,
external coprocessor firmware, extracted game assets or binary fixture is included.
Unsupported enhancement cartridges are rejected by ROMAtlas before core creation.
The minimal workspace manifest pins the Rust 1.90 compatible time dependency.

Local changes: deterministic initial WRAM, typed optional bounded instrumentation,
actual opcode hooks, immutable debugger inspection and state access. Instrumentation
is outside hardware snapshots. The adapter owns identity/versioning and transactional
restore. See docs/snes.md for capabilities and measured limits.


NES extension (same upstream revision): backend/nes-core, backend/ym-opll,
config/nes-config and cpu/mos6502-emu. Local changes initialize CPU RAM to zero,
observe actual opcode/bus/backing accesses with optional bounded probes, expose
immutable baseline mapper inspection, detached PPU peeks, backing storage and
CPU register access. The NES fork preserves immutable submapper selection with
the ROM across snapshot loads, handles discrete board bus conflicts, fixed MMC1
PRG, MMC6 RAM protection and mapper 34 register decoding, and sizes CHR RAM
banking from CHR storage. The adapter owns cycle/frame counts, ROM identity,
transactional snapshots, effective bank views and output limits. See docs/nes.md.
No GPL implementation was copied into the independent MIT romatlas-port helpers.

SMS extension (same pinned revision): backend/smsgg-core, config/smsgg-config,
cpu/z80-emu. Local hooks expose architectural/shadow CPU registers, deterministic
backing inspection/edits, actual first-fetch/memory/I/O/interrupt probes and T-cycle
progress. SMS adapter owns contexts, snapshots and output budgets. Upstream
instruction-driven timing remains unchanged; no cycle-exact hardware claim.

Game Gear extension (same revision): SMS/GG adapter now selects GameGear hardware.
VDP probes report both committed CRAM bytes on an odd-address write; even writes
remain latch-only and are retained in core snapshots. Peripheral timing is unchanged.
See docs/gg.md for hardware selection, Start, stereo PSG and deferred link support.

Genesis extension (same pinned revision): backend/genesis-core,
config/genesis-config and cpu/m68000-emu. Local hooks record accepted 68000
instructions after STOP/interrupt handling and retain the opcode prefetch's
backing identity/context. CPU buses, Z80, committed VDP backing writes, DMA,
interrupts and effective mapper states use optional bounded probes. Debugger
inspection/edits and detached I/O reads are exposed without live read side effects.
Snapshot changes include instrumentation-independent prefetch metadata and elapsed
master clocks. Native runtime helpers are separately authored MIT code; no GPL
implementation was copied. See docs/genesis.md and docs/genesis-evaluation.md.

NES mapper extensions (same pinned revision). ROMAtlas exposes immutable CPU
reads on GxROM, MMC2 and Sunsoft, models GxROM conflicts and extends the
discrete latch for CPROM's split CHR RAM. Mapper 11 defaults to no conflicts
for the Free Fall variant. See docs/nes.md for iNES defaults.

MMC3 variants share the existing A12 IRQ counter. Local changes preserve raw
CHR address lines for TxSROM CIRAM and TQROM RAM selection, allocate TQROM
RAM alongside ROM and gate mapper 47's paired outer bank through $A001.

MMC5 inspection shares the core's PRG and register translation but leaves
PCM, vector and scanline effects to hardware reads. ROMAtlas honors NES 2.0
zero-RAM layouts, selects physical SRAM chips even in 16 KiB modes, retains
only the battery chip of mixed boards and instruments ExRAM separately.

NES-EVENT reuses MMC1 serial writes and mirroring, with isolated startup,
PRG chip selection, fixed CHR RAM and a CPU-cycle competition IRQ. The
mapper-tests feature is a dev dependency for near-deadline replay tests.
