# NES adapter

NES runs alongside Game Boy and SNES. `.nes` selects it automatically;
`--platform nes` selects it for other filenames. Install pinned ca65/ld65 with
`bash scripts/setup-nes.sh` (also called by `scripts/setup.sh`). Build with Rust
1.90.0 using `cargo build --locked --release`.

```sh
target/release/romatlas inspect owned.nes
target/release/romatlas map init owned.nes --output /tmp/owned.json
target/release/romatlas map validate /tmp/owned.json --rom owned.nes
target/release/romatlas generate owned.nes --map /tmp/owned.json --out /tmp/source
target/release/romatlas verify owned.nes --generated /tmp/source
target/release/romatlas serve --rom owned.nes
```

Generation and verification use the existing timeout budget and staging contract.
Failed generation publishes no final directory; retry the same new path. Verify
reassembles game.o before linking and comparing the whole file. Headers, optional
trainers, PRG, CHR and trailing bytes are retained. Empty maps rebuild exactly but
leave every byte unknown. This does not satisfy structural or editorial completion.

## Debugger

The selected [jgenesis core](nes-evaluation.md) runs NTSC with ordinary two-port
controllers. Execution checks both mapper and submapper. iNES files use
submapper 0. The debugger keeps the original header and full image SHA-256.

| Mapper | Supported submappers | Behavior |
|---|---|---|
| 0 | 0 | NROM |
| 1 | 0, 5 | MMC1, with fixed 32 KiB PRG on submapper 5 |
| 2, 3, 7 | 0, 1, 2 | UxROM, CNROM, AxROM. Submapper 1 disables bus conflicts and 2 enables them. The default enables them on CNROM only. |
| 4 | 0, 1, 3 | MMC3, MMC6 with 1 KiB internal RAM, MC-ACC respectively |
| 34 | 0, 1, 2 | NINA-001 on 1, BNROM on 2. Submapper 0 selects NINA-001 above 8 KiB CHR ROM and BNROM otherwise. |
| 5 | 0 | MMC5 with CHR ROM up to 256 KiB, four PRG modes, ExRAM and split sprite/background banking |
| 9 | 0 | MMC2, two independent graphics latches. iNES defaults to no PRG RAM. |
| 11, 66 | 0 | Color Dreams (conflict-free default for Free Fall), GxROM (bus conflicts) |
| 13 | 0 | CPROM, fixed 32 KiB PRG, conflicts, 16 KiB CHR RAM implied for iNES |
| 69 | 0 | Sunsoft FME-7/5B with CHR ROM. iNES assumes 8 KiB PRG RAM. |
| 47 | 0 | MMC3 multicart, paired 128 KiB halves of both ROMs. $6000–$7FFF selects the half only when $A001 enables writes. |
| 105 | 0 | NES-EVENT, 256 KiB PRG, 8 KiB each of PRG RAM and fixed CHR RAM (implied for iNES) |
| 118 | 0 | TxSROM, CHR A17 selects CIRAM. iNES assumes 8 KiB PRG RAM. |
| 119 | 0 | TQROM, CHR bank bit 6 selects 8 KiB RAM (implied for iNES) alongside up to 64 KiB ROM. |
| 206 | 0 | Namco 108 |

On conflicting boards the latch receives the written value ANDed with the
currently mapped ROM byte. See the NESdev references for
[NES 2.0 submappers](https://www.nesdev.org/wiki/Submapper),
[MMC6 RAM protection](https://www.nesdev.org/wiki/MMC6) and
[mapper 34](https://www.nesdev.org/wiki/INES_Mapper_034).

MMC5 follows [NESdev's SRAM chip selection](https://www.nesdev.org/wiki/MMC5).
NES 2.0 supports no RAM, one 8 or 32 KiB chip (volatile or battery),
or two 8 KiB chips with only the first battery backed. Bit 2 selects
the chip. An absent chip leaves the window disabled. For iNES, byte 8
selects 1, 2, 4 or 8 banks. Zero defaults to 64 KiB because iNES cannot
reliably identify the board. The battery flag retains the first 8 KiB
of a two-chip 16 KiB layout or the entire allocation otherwise.
Snapshots retain both kinds. Reset discards volatile contents.
The pinned core approximates scanline detection and expansion sound.
Vertical splits and hardware-specific ExRAM corruption remain unverified.

[NES-EVENT](https://www.nesdev.org/wiki/INES_Mapper_105) starts on the first
32 KiB. Serial writes to $A000 with bit 4 clear then set unlock switching.
Bit 3 selects the upper chip with MMC1 PRG modes. Otherwise bits 1–2 select
a 32 KiB page on the lower chip. Only competition switches DCBA = 0100
(C closed) are modeled. The threshold is $20000000 + (4 << 25) = $28000000
(671,088,640 emulated CPU cycles). Clearing bit 4 runs the counter. Setting
it acknowledges the latched IRQ, clears the count and holds it at zero.
Reset relocks the board. Snapshots retain the timer and serial state.

Other combinations and trainer execution fail explicitly. Runtime PRG and CHR
ROM sizes must be powers of two and use linear size encoding. NES 2.0 images
without CHR ROM must declare volatile CHR RAM. Reconstruction remains independent
of these execution restrictions and supports exponent-encoded section sizes.
Unsupported console types fail explicitly. PAL is outside the baseline.

Use the same JSON-RPC transport as docs/protocol.md. `api.describe` enumerates
supported methods. `rom.open/info/read/regions`, `emulator.start/capabilities/state`,
`emulator.step/run/reset/input`, memory, snapshots, frame/audio capture, trace,
analysis and map/disassembly calls are provided by the NES CommandAdapter.
`emulator.step` uses unit `operation`, `cycle` or `frame`, count, max_operations
(core CPU ticks, at most 100000000) and timeout_ms (1..300000). Operations finish
at an instruction boundary; cycle stepping may stop mid-instruction. A KIL stops
operation stepping with an explicit error; frame/cycle stepping remains bounded.
State exposes main CPU registers, frozen/mid-instruction flags, CPU cycles,
frames and effective PRG slot context. Input buttons are a/b/start/select/up/down/
left/right, with port 1 or 2. Reset preserves battery RAM and clears output sinks.
RTC/host-time behavior is absent.

`emulator.memory` accepts CPU mapped space or PPU mapped space plus address and
length (at most 4096 in RPC). CPU I/O peeks fail explicitly; they never read/clear
hardware registers. MMC5 cartridge registers $5010, $5015, $5204–$5206
support immutable reads, including pending flags. Other MMC5 register
peeks fail. NMI vector and sample reads have effects only during execution.
PPU inspection uses a detached bus copy.
`emulator.physical_memory` requires backing space: rom (whole file), ram,
prg_ram, chr_ram, vram, palette, oam, prg_rom, chr_rom or MMC5 exram (1 KiB). Physical file
ROM offsets include the header/trainer. Mapped CPU RAM aliases collapse onto the
2 KiB backing. PPU reads in traces have origin ppu; unresolved PPU mappings remain
PPU addresses. Writes to mapper registers stay CPU addresses, never immutable ROM.

CPU registers can be edited at instruction boundaries with
`emulator.registers.set` and `{registers:{pc,a,x,y,p,stack}}`. `emulator.memory.write`
currently edits backing internal RAM (space ram or cpu, range 0..2048). Debug
edits mark subsequent state/evidence artificial and split successor chains.
These APIs do not inject natural execution coverage.

Trace configuration/filtering, bounded detail buffers, JSONL streaming, summary,
coverage, contextual roots and observed edges use the shared implementation.
Zero detail capacity retains bounded aggregates. A next PC is not coverage.
DMA requests and actual DMA bus reads have separate provenance; the baseline
reports OAM/DMC requests, not a cycle-exact inventory of all internal DMA signals.
BankSwitch reports effective PRG-slot changes; CHR-only mapper changes remain
visible as CPU writes and subsequent physical PPU reads.

Snapshots save/load by name in memory, or export/import through files. Use a path
for durable snapshots because serialized resampler state can exceed the transport's
1 MiB inline response limit. These are same-build snapshots, not a stable external
emulator format. Core state includes the local raw image copy; keep snapshot
files local alongside other generated artifacts. Invalid identity/checksum/trailing bytes are rejected before state
adoption. Captures clear on restore; trace sequence/evidence stays session-local.
Framebuffer is 256x240 RGB8 or local PPM; audio exports 48 kHz stereo PCM16 WAV,
with bounded buffers and dropped-sample reporting. No window/device is initialized.

## Mapping, decoding and analysis

The ROM-free format is `romatlas-nes-map`, version 1, with image_sha256,
image_size, next_id and regions. A code annotation example:

```json
{"id":0,"offset":16,"length":3,"kind":"Code","provenance":"Static",
 "label":"Reset","evidence":"Document the actual structural evidence here",
 "views":[{"cpu":"main","cpu_address":32768,
            "context":{"prg_banks":[0,1,2,3]}}]}
```

Call map.annotate with `{region:...}`, then map.validate and map.export/save.
Existing regions must be split before adding overlapping smaller regions. Rejected
edits preserve state. IDs, labels, comments, evidence and explicit execution views
survive save/load. Maps contain no ROM byte payloads. Uploaded execution views are
currently rejected; RAM execution does not prove immutable upload origins.

prg_banks holds effective physical 8 KiB PRG banks for the four CPU windows
$8000/$A000/$C000/$E000. Mappers 5 and 69 add optional `prg_6000` for $6000–$7FFF.
Values are `{"rom":2}`, `{"ram":0}` (physical 8 KiB indices) or `"disabled"`.
Only mapper 69 can select ROM there. MMC5 also supplies a parallel
`prg_ram_banks` array for the four high slots. When present, a null entry
in both arrays means disabled. A physical RAM bank excludes ROM in that
slot. Older maps without this array retain unknown null slots.
An absent `prg_6000` field leaves that window unknown. RAM fetches provide no ROM coverage.
NROM, CNROM, CPROM and fixed 32 KiB MMC1 submapper 5 can
resolve static aliases without explicit banks. Other boards require context. Context must resolve every instruction and
operand byte to the specified physical file region. The decoder covers all 256
NMOS 6502 encodings with bounded operands, control successors and references.
`decode --offset N --count N --cpu-address N` is physical decoding; without an
explicit CPU address only unambiguous static mappings are accepted. JSON-RPC
analysis.decode/references additionally accepts context. Indirect/indexed operands
are explicitly marked and are not proven final effective targets.

analysis.discover/discover_context produces bounded hypotheses through code/unknown
regions, preserving data barriers and unresolved bank diagnostics. Effective observed
contexts and successor edges can supplement static paths; use_observed=false
selects static-only traversal. Mapper-affecting stores/calls conservatively stop
static bank propagation. analysis.pointers accepts 16-bit little-endian tables,
explicit stride and slot context; results remain hypotheses and do not change maps.
Unvisited bytes remain unknown. All original structural/reachability, whole-ROM
classification, readable current-source and editorial gates continue to apply.

Generated `game.asm` uses ca65, `layout.cfg` fixes physical output order, and local
`image.nes` supplies undecoded data ranges. Official instructions use mnemonic
assembly with explicit address widths. Unofficial aliases and wrapping branches
use byte directives with decoded mnemonic comments. An exported map plus an
independently supplied identical ROM and pinned tools reproduces the source.

New disassembly/commentary/archive/port workspaces select the NES JSON/ca65 profile;
existing Game Boy and SNES workspaces are not rewritten. Native helper APIs and
limits are in [nes-native.md](nes-native.md). Run `python3 scripts/test-nes.py`.
Synthetic tests do not establish full hardware/game compatibility.
