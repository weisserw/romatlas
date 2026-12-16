//! Bounded NTSC NES execution with actual bus observations and transactional snapshots.
use crate::{
    Rom,
    decode::{Context, Cpu},
    image::address,
};
use anyhow::{Result, ensure};
use bincode::{Decode, Encode};
use jgenesis_common::{
    frontend::{
        AudioOutput, Color, EmulatorTrait, FrameSize, RenderFrameOptions, Renderer, SaveWriter,
        TickEffect, TimingMode,
    },
    romatlas_debug as probe,
};
use nes_core::{
    api::{NesEmulator, NesEmulatorConfig},
    input::NesInputs,
};
use romatlas_analysis::{Trace, TraceConfig};
use romatlas_core::{
    Address, ApiError, EventKind, TraceEvent,
    execution::{AddressSpace, ExecutionAdapter, ExecutionCapabilities, StepRequest, StepUnit},
};
use serde::{Deserialize, Serialize};
use serde_json::{Value, json};
use sha2::{Digest, Sha256};
use std::{collections::BTreeMap, path::Path, time::Instant};
const MAX_TICKS: u64 = 100_000_000;
const OUTPUT_SAMPLES: usize = 48000 * 2 * 10;
fn invalid(e: impl std::fmt::Display) -> ApiError {
    ApiError::invalid(e.to_string())
}
#[derive(Default)]
pub struct Output {
    pub width: u32,
    pub height: u32,
    pub pixels: Vec<u8>,
    pub frame_hashes: Vec<String>,
    pub discard: bool,
}
impl Renderer for Output {
    type Err = std::io::Error;
    fn render_frame(
        &mut self,
        data: &[Color],
        size: FrameSize,
        _: RenderFrameOptions,
    ) -> Result<(), Self::Err> {
        if self.discard {
            return Ok(());
        }
        self.width = size.width;
        self.height = size.height;
        self.pixels.clear();
        for c in &data[..(size.width * size.height) as usize] {
            self.pixels.extend_from_slice(&[c.r, c.g, c.b]);
        }
        let mut hash = Sha256::new();
        for c in &data[..(size.width * size.height) as usize] {
            hash.update([c.r, c.g, c.b, c.a]);
        }
        if self.frame_hashes.len() == 600 {
            self.frame_hashes.remove(0);
        }
        self.frame_hashes.push(format!("{:x}", hash.finalize()));
        Ok(())
    }
}
// Separate audio sink to satisfy the core's two independent mutable sinks.
#[derive(Default)]
pub struct Audio(pub Vec<i16>, pub u64);
impl AudioOutput for Audio {
    type Err = std::io::Error;
    fn push_sample(&mut self, l: f64, r: f64) -> Result<(), Self::Err> {
        if self.0.len() >= OUTPUT_SAMPLES {
            self.1 = self.1.saturating_add(1);
            return Ok(());
        }
        for s in [l, r] {
            self.0.push((s.clamp(-1.0, 1.0) * 32767.0).round() as i16);
        }
        Ok(())
    }
}
#[derive(Default)]
pub struct Saves(BTreeMap<String, Vec<u8>>);
impl SaveWriter for Saves {
    type Err = std::io::Error;
    fn load_bytes(&mut self, ext: &str) -> Result<Vec<u8>, Self::Err> {
        self.0
            .get(ext)
            .cloned()
            .ok_or_else(|| std::io::Error::from(std::io::ErrorKind::NotFound))
    }
    fn persist_bytes(&mut self, ext: &str, bytes: &[u8]) -> Result<(), Self::Err> {
        self.0.insert(ext.into(), bytes.into());
        Ok(())
    }
    fn load_serialized<D: Decode<()>>(&mut self, ext: &str) -> Result<D, Self::Err> {
        let bytes = self.load_bytes(ext)?;
        bincode::decode_from_slice(&bytes, bincode::config::standard())
            .map(|(v, _)| v)
            .map_err(std::io::Error::other)
    }
    fn persist_serialized<E: Encode>(&mut self, ext: &str, data: E) -> Result<(), Self::Err> {
        let bytes = bincode::encode_to_vec(data, bincode::config::standard())
            .map_err(std::io::Error::other)?;
        self.persist_bytes(ext, &bytes)
    }
}

#[derive(Clone, Serialize, Deserialize, Debug, PartialEq, Eq)]
pub struct CpuState {
    pub pc: u16,
    pub a: u8,
    pub x: u8,
    pub y: u8,
    pub p: u8,
    pub stack: u8,
    pub mid_instruction: bool,
    pub frozen: bool,
}
#[derive(Clone, Serialize, Deserialize, Debug, PartialEq, Eq)]
pub struct State {
    pub artificial: bool,
    pub cpu_cycles: u64,
    pub frames: u64,
    pub main: CpuState,
    pub context: Context,
}
#[derive(Clone, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Snapshot {
    format: String,
    version: u32,
    rom_sha256: String,
    core_sha256: String,
    core: Vec<u8>,
    input: Vec<u8>,
    cycles: u64,
    frames: u64,
    artificial: bool,
}
pub struct Emulator {
    core: NesEmulator,
    pub rom: Rom,
    inputs: NesInputs,
    pub trace: Trace,
    pub output: Output,
    pub audio: Audio,
    saves: Saves,
    pub selected_cpu: Cpu,
    cycles: u64,
    frames: u64,
    previous: Option<Address>,
    artificial: bool,
}
fn config() -> NesEmulatorConfig {
    NesEmulatorConfig {
        forced_timing_mode: Some(TimingMode::Ntsc),
        aspect_ratio: Default::default(),
        palette: Default::default(),
        ntsc_crop_vertical_overscan: false,
        overscan: Default::default(),
        remove_sprite_limit: false,
        pal_black_border: false,
        silence_ultrasonic_triangle_output: false,
        audio_resampler: Default::default(),
        audio_refresh_rate_adjustment: false,
        allow_opposing_joypad_inputs: true,
        dma_dummy_joy_reads: true,
    }
}
impl Emulator {
    pub fn open(path: &Path) -> Result<Self> {
        Self::from_rom(Rom::open(path)?)
    }
    pub fn from_rom(rom: Rom) -> Result<Self> {
        ensure!(
            matches!(
                (rom.info.mapper, rom.info.submapper),
                (
                    0 | 5 | 9 | 11 | 13 | 47 | 66 | 69 | 105 | 118 | 119 | 206,
                    0
                ) | (1, 0 | 5)
                    | (2 | 3 | 7 | 34, 0..=2)
                    | (4, 0 | 1 | 3)
            ),
            "unsupported debugger mapper {} submapper {}",
            rom.info.mapper,
            rom.info.submapper
        );
        if (rom.info.mapper, rom.info.submapper) == (1, 5) {
            ensure!(
                rom.info.prg_size == 32768,
                "fixed MMC1 requires 32 KiB PRG ROM"
            );
        }
        if rom.info.nes2 {
            ensure!(
                rom.bytes[9] & 15 != 15 && rom.bytes[9] >> 4 != 15,
                "debugger does not support NES 2.0 exponent ROM sizes"
            );
            ensure!(
                rom.info.chr_size != 0 || rom.bytes[11] & 15 != 0,
                "debugger requires CHR ROM or declared volatile CHR RAM"
            );
        }
        ensure!(
            !rom.info.trainer,
            "trainer runtime loading unsupported (rebuilding preserves trainer)"
        );
        ensure!(
            rom.info.prg_size.is_power_of_two()
                && (rom.info.chr_size == 0 || rom.info.chr_size.is_power_of_two()),
            "debugger requires power-of-two PRG/CHR storage"
        );
        let prg = rom.info.prg_size / 1024;
        let chr = rom.info.chr_size / 1024;
        let ram = if rom.info.nes2 { rom.bytes[10] } else { 0 };
        let chr_ram = if rom.info.nes2 { rom.bytes[11] } else { 0 };
        let valid = match rom.info.mapper {
            5 => {
                (32..=1024).contains(&prg)
                    && (8..=256).contains(&chr)
                    && chr_ram == 0
                    && rom.bytes[6] & 8 == 0
                    && if rom.info.nes2 {
                        matches!(ram, 0 | 7 | 9 | 0x70 | 0x77 | 0x90)
                            && rom.info.battery == (ram >> 4 != 0)
                    } else {
                        matches!(rom.bytes[8], 0 | 1 | 2 | 4 | 8)
                    }
            }
            11 | 66 => {
                (32..=128).contains(&prg)
                    && (8..=if rom.info.mapper == 11 { 128 } else { 32 }).contains(&chr)
                    && ram == 0
                    && chr_ram == 0
            }
            13 => prg == 32 && chr == 0 && ram == 0 && (!rom.info.nes2 || chr_ram == 8),
            9 => {
                (32..=128).contains(&prg)
                    && (8..=128).contains(&chr)
                    && chr_ram == 0
                    && matches!(ram, 0 | 7 | 0x70)
            }
            47 | 118 | 119 if rom.bytes[6] & 8 != 0 => false,
            47 => prg == 256 && chr == 256 && ram == 0 && chr_ram == 0,
            105 => {
                prg == 256
                    && chr == 0
                    && !rom.info.battery
                    && rom.bytes[6] & 8 == 0
                    && (!rom.info.nes2 || (ram == 7 && chr_ram == 7))
            }
            118 => {
                (32..=512).contains(&prg)
                    && (8..=128).contains(&chr)
                    && chr_ram == 0
                    && matches!(ram, 0 | 7 | 0x70)
            }
            119 => {
                (32..=512).contains(&prg)
                    && (8..=64).contains(&chr)
                    && ram == 0
                    && (!rom.info.nes2 || chr_ram == 7)
            }
            69 => {
                prg <= 512
                    && (8..=256).contains(&chr)
                    && chr_ram == 0
                    && matches!(
                        ram,
                        0 | 7..=13 | 0x70 | 0x80 | 0x90 | 0xa0 | 0xb0 | 0xc0 | 0xd0
                    )
            }
            _ => true,
        };
        ensure!(
            valid,
            "unsupported memory layout for mapper {}",
            rom.info.mapper
        );
        let mut saves = Saves::default();
        let core = NesEmulator::create(rom.bytes.clone(), config(), &mut saves)?;
        Ok(Self {
            core,
            rom,
            inputs: Default::default(),
            trace: Default::default(),
            output: Default::default(),
            audio: Default::default(),
            saves,
            selected_cpu: Cpu::Main,
            cycles: 0,
            frames: 0,
            previous: None,
            artificial: false,
        })
    }
    pub fn run(&mut self, count: u64, timeout_ms: u64) -> Result<State> {
        self.execute(StepRequest {
            unit: StepUnit::Operation,
            count,
            max_operations: MAX_TICKS,
            timeout_ms,
        })
        .map_err(|e| anyhow::anyhow!(e.message))
    }
    pub fn bank_context(&self) -> Context {
        use crate::decode::Backing;
        let mut context = Context::default();
        let backing = |address| {
            self.core
                .debug_peek(address)
                .map(|(_, binding)| match binding {
                    Some(("prg_rom", offset)) => Backing::Rom((offset / 8192) as u32),
                    Some(("prg_ram", offset)) => Backing::Ram((offset / 8192) as u32),
                    _ => Backing::Disabled,
                })
        };
        if matches!(self.rom.info.mapper, 5 | 69) {
            context.prg_6000 = backing(0x6000);
        }
        let mut ram = [None; 4];
        for (slot, bank) in context.prg_banks.iter_mut().enumerate() {
            match backing(0x8000 + slot as u16 * 8192) {
                Some(Backing::Rom(index)) => *bank = Some(index),
                Some(Backing::Ram(index)) => ram[slot] = Some(index),
                _ => {}
            }
        }
        if self.rom.info.mapper == 5 {
            context.prg_ram_banks = Some(ram);
        }
        context
    }
    fn tick(&mut self) -> Result<()> {
        let before = if self.trace.config.enabled {
            Some(self.bank_context())
        } else {
            None
        };
        probe::begin(self.trace.config.enabled, self.cycles);
        probe::context("main", "cpu", self.cycles);
        let effect = self.core.tick(
            &mut self.output,
            &mut self.audio,
            &self.inputs,
            &mut self.saves,
        )?;
        self.cycles += 1;
        let (events, dropped) = probe::drain();
        self.trace.dropped = self.trace.dropped.saturating_add(dropped);
        for e in events {
            let kind = match e.kind {
                "read" => EventKind::Read,
                "write" => EventKind::Write,
                "instruction" => EventKind::Instruction,
                "interrupt" => EventKind::Interrupt,
                "dma" => EventKind::Dma,
                _ => continue,
            };
            let mut location = if e.origin == "ppu" {
                e.physical
                    .map(|b| self.rom.binding(b))
                    .unwrap_or_else(|| address("ppu", e.address.into()))
            } else if kind == EventKind::Write
                && e.physical
                    .is_some_and(|b| !matches!(b.0, "prg_rom" | "chr_rom"))
            {
                self.rom.binding(e.physical.unwrap())
            } else if kind == EventKind::Write {
                if e.address < 0x2000 {
                    address("ram", u64::from(e.address & 0x7ff))
                } else {
                    address("cpu", e.address.into())
                }
            } else {
                e.physical
                    .map(|b| self.rom.binding(b))
                    .unwrap_or_else(|| address("cpu", e.address.into()))
            };
            if self.artificial {
                location.context.insert("artificial".into(), "true".into());
            }
            let mut ctx = json!({"cpu":"main","cpu_address":e.address,"origin":e.origin,"artificial":self.artificial,"cpu_context":before,"clock":"cpu_cycles"});
            if let Some(r) = e.registers {
                ctx["registers"] = json!({"a":r[0],"x":r[1],"y":r[2],"stack":r[3],"p":r[6]});
            }
            if kind == EventKind::Interrupt {
                self.previous = None;
            }
            if kind == EventKind::Instruction {
                let mut traversal = location.clone();
                traversal
                    .context
                    .insert("cpu_address".into(), e.address.to_string());
                traversal
                    .context
                    .insert("cpu_context".into(), serde_json::to_string(&before)?);
                ctx["traversal_source"] = serde_json::to_value(&traversal)?;
                if let Some(previous) = self.previous.take() {
                    let source = address(&previous.space, previous.offset);
                    self.trace.capture(TraceEvent{kind:EventKind::ControlFlow,cycle:e.cycle,address:source,target:Some(location.clone()),value:None,context:json!({"traversal_source":previous,"traversal_target":traversal,"observed":true,"artificial":self.artificial})});
                }
                self.previous = Some(traversal);
            }
            self.trace.capture(TraceEvent {
                kind,
                cycle: e.cycle,
                address: location,
                target: None,
                value: Some(e.value.into()),
                context: ctx,
            });
        }
        if let Some(before) = before {
            let after = self.bank_context();
            if before != after {
                self.trace.capture(TraceEvent {
                    kind: EventKind::BankSwitch,
                    cycle: self.cycles,
                    address: address("mapper", 0),
                    target: None,
                    value: None,
                    context: json!({"before":before,"after":after}),
                });
            }
        }
        if effect == TickEffect::FrameRendered {
            self.frames += 1;
            self.trace.capture(TraceEvent {
                kind: EventKind::Frame,
                cycle: self.cycles,
                address: address("video-frame", self.frames),
                target: None,
                value: None,
                context: json!({}),
            });
        }
        Ok(())
    }
    pub fn input_port(&mut self, port: u8, buttons: &[String]) -> Result<()> {
        ensure!(matches!(port, 1 | 2), "controller port must be 1 or 2");
        let mut input = NesInputs::default();
        for button in buttons {
            match button.to_ascii_lowercase().as_str() {
                "a" => input.p1.a = true,
                "b" => input.p1.b = true,
                "start" => input.p1.start = true,
                "select" => input.p1.select = true,
                "up" => input.p1.up = true,
                "down" => input.p1.down = true,
                "left" => input.p1.left = true,
                "right" => input.p1.right = true,
                _ => anyhow::bail!("unknown NES button {button}"),
            }
        }
        if port == 1 {
            self.inputs.p1 = input.p1;
        } else {
            self.inputs.p2 = nes_core::input::NesInputDevice::Controller(input.p1);
        }
        Ok(())
    }
    pub fn set_registers(&mut self, _: Cpu, values: &Value) -> Result<()> {
        ensure!(
            !self.core.debug_cpu().is_mid_instruction(),
            "finish instruction before register edits"
        );
        let mut r = self.core.debug_cpu().registers().clone();
        for (key, value) in values
            .as_object()
            .ok_or_else(|| anyhow::anyhow!("registers must be an object"))?
        {
            let n = value
                .as_u64()
                .ok_or_else(|| anyhow::anyhow!("register must be unsigned"))?;
            match key.as_str() {
                "pc" => r.pc = u16::try_from(n)?,
                "a" => r.accumulator = u8::try_from(n)?,
                "x" => r.x = u8::try_from(n)?,
                "y" => r.y = u8::try_from(n)?,
                "stack" => r.sp = u8::try_from(n)?,
                "p" => r.status = mos6502_emu::StatusFlags::from_byte(u8::try_from(n)?),
                _ => anyhow::bail!("unknown CPU register {key}"),
            }
        }
        self.core.debug_cpu_mut().set_registers(r);
        self.artificial = true;
        self.previous = None;
        Ok(())
    }
    pub fn write_memory(&mut self, a: &Address, bytes: &[u8]) -> Result<()> {
        ensure!(bytes.len() <= 4096, "write exceeds 4096 bytes");
        let start = usize::try_from(a.offset)?;
        let end = start
            .checked_add(bytes.len())
            .ok_or_else(|| anyhow::anyhow!("write overflow"))?;
        ensure!(
            matches!(a.space.as_str(), "ram" | "cpu") && end <= 2048,
            "debug writes require internal RAM backing range 0..2048"
        );
        for (i, b) in bytes.iter().enumerate() {
            self.core.debug_write_ram(start + i, *b);
        }
        self.artificial = true;
        self.previous = None;
        Ok(())
    }
    pub fn export_snapshot(&self) -> Result<Value> {
        Ok(serde_json::to_value(
            self.snapshot().map_err(|e| anyhow::anyhow!(e.message))?,
        )?)
    }
    pub fn import_snapshot(&mut self, v: Value) -> Result<()> {
        let s = serde_json::from_value(v)?;
        self.restore(&s).map_err(|e| anyhow::anyhow!(e.message))
    }
    pub fn write_wav(&self, path: &Path) -> Result<()> {
        use std::io::Write;
        let len = u32::try_from(self.audio.0.len() * 2)?;
        let mut f = std::fs::File::create_new(path)?;
        f.write_all(b"RIFF")?;
        f.write_all(&(36 + len).to_le_bytes())?;
        f.write_all(b"WAVEfmt ")?;
        for v in [16_u32, 0x00020001, 48000, 192000, 0x00100004] {
            f.write_all(&v.to_le_bytes())?;
        }
        f.write_all(b"data")?;
        f.write_all(&len.to_le_bytes())?;
        for s in &self.audio.0 {
            f.write_all(&s.to_le_bytes())?;
        }
        Ok(())
    }
    pub fn write_frame(&self, path: &Path) -> Result<()> {
        use std::io::Write;
        ensure!(
            !self.output.pixels.is_empty(),
            "advance through a rendered frame first"
        );
        let mut f = std::fs::File::create_new(path)?;
        write!(f, "P6\n{} {}\n255\n", self.output.width, self.output.height)?;
        f.write_all(&self.output.pixels)?;
        Ok(())
    }
    pub fn clear_trace(&mut self) {
        self.trace.clear();
        self.previous = None;
    }
    pub fn clear_audio(&mut self) {
        self.audio.0.clear();
        self.audio.1 = 0;
    }
}
impl ExecutionAdapter for Emulator {
    type LoadOptions = ();
    type State = State;
    type Snapshot = Snapshot;
    type Input = NesInputs;
    type Instrumentation = TraceConfig;
    fn load(path: &Path, _: ()) -> Result<Self, ApiError> {
        Self::open(path).map_err(invalid)
    }
    fn capabilities(&self) -> ExecutionCapabilities {
        ExecutionCapabilities {
            platform: "nes".into(),
            clock: "cpu_cycles".into(),
            units: vec![StepUnit::Operation, StepUnit::Cycle, StepUnit::Frame],
            address_spaces: [
                ("rom", self.rom.bytes.len() as u64),
                ("cpu", 65536),
                ("ppu", 16384),
                ("ram", 2048),
                ("vram", 2048),
                (
                    "exram",
                    self.core.debug_storage("exram").map_or(0, |s| s.len()) as u64,
                ),
                ("oam", 256),
                ("palette", 32),
                (
                    "prg_ram",
                    self.core.debug_storage("prg_ram").map_or(0, |s| s.len()) as u64,
                ),
                (
                    "chr_ram",
                    self.core.debug_storage("chr_ram").map_or(0, |s| s.len()) as u64,
                ),
            ]
            .into_iter()
            .map(|(name, size)| AddressSpace {
                name: name.into(),
                size: Some(size),
                context: json!({}),
            })
            .collect(),
            snapshots: true,
            instrumentation: true,
            inputs: true,
        }
    }
    fn state(&self) -> State {
        let cpu = self.core.debug_cpu();
        let r = cpu.registers();
        State {
            artificial: self.artificial,
            cpu_cycles: self.cycles,
            frames: self.frames,
            main: CpuState {
                pc: r.pc,
                a: r.accumulator,
                x: r.x,
                y: r.y,
                p: r.status
                    .to_byte(mos6502_emu::StatusReadContext::HardwareInterruptHandler),
                stack: r.sp,
                mid_instruction: cpu.is_mid_instruction(),
                frozen: cpu.frozen(),
            },
            context: self.bank_context(),
        }
    }
    fn execute(&mut self, r: StepRequest) -> Result<State, ApiError> {
        if r.max_operations > MAX_TICKS || !(1..=300000).contains(&r.timeout_ms) {
            return Err(invalid("execution budget exceeds limits"));
        }
        let initial = self.state();
        let fetches = probe::fetches()[0];
        let start = Instant::now();
        for tick in 0..=r.max_operations {
            let progress = match r.unit {
                StepUnit::Cycle => self.cycles - initial.cpu_cycles,
                StepUnit::Frame => self.frames - initial.frames,
                StepUnit::Operation => {
                    if self.core.debug_cpu().is_mid_instruction() {
                        0
                    } else {
                        probe::fetches()[0] - fetches
                    }
                }
            };
            if r.count == 0 || progress >= r.count {
                return Ok(self.state());
            }
            if tick == r.max_operations {
                return Err(invalid("operation budget exhausted"));
            }
            if start.elapsed().as_millis() >= u128::from(r.timeout_ms) {
                return Err(invalid("execution timeout"));
            }
            if r.unit == StepUnit::Operation && self.core.debug_cpu().frozen() {
                return Err(invalid("CPU halted by KIL"));
            }
            self.tick().map_err(invalid)?;
        }
        unreachable!()
    }
    fn reset(&mut self) -> Result<(), ApiError> {
        if self.rom.info.battery
            && let Some(ram) = self.core.debug_storage(if self.rom.info.mapper == 5 {
                "battery_ram"
            } else {
                "prg_ram"
            })
        {
            self.saves.0.insert("sav".into(), ram.to_vec());
        }
        self.core = NesEmulator::create(self.rom.bytes.clone(), config(), &mut self.saves)
            .map_err(invalid)?;
        self.cycles = 0;
        self.frames = 0;
        self.inputs = Default::default();
        self.previous = None;
        self.output = Default::default();
        self.audio = Default::default();
        Ok(())
    }
    fn input(&mut self, input: NesInputs) -> Result<(), ApiError> {
        self.inputs = input;
        Ok(())
    }
    fn snapshot(&self) -> Result<Snapshot, ApiError> {
        let core =
            bincode::encode_to_vec(&self.core, bincode::config::standard()).map_err(invalid)?;
        Ok(Snapshot {
            format: "romatlas-nes-state".into(),
            version: 1,
            rom_sha256: self.rom.info.sha256.clone(),
            core_sha256: format!("{:x}", Sha256::digest(&core)),
            core,
            input: bincode::encode_to_vec(self.inputs, bincode::config::standard())
                .map_err(invalid)?,
            cycles: self.cycles,
            frames: self.frames,
            artificial: self.artificial,
        })
    }
    fn restore(&mut self, s: &Snapshot) -> Result<(), ApiError> {
        if s.format != "romatlas-nes-state"
            || s.version != 1
            || s.rom_sha256 != self.rom.info.sha256
            || s.core_sha256 != format!("{:x}", Sha256::digest(&s.core))
        {
            return Err(invalid("snapshot format/identity/checksum mismatch"));
        }
        let (mut core, n): (NesEmulator, usize) = bincode::decode_from_slice(
            &s.core,
            bincode::config::standard().with_limit::<16777216>(),
        )
        .map_err(invalid)?;
        let (inputs, m): (NesInputs, usize) =
            bincode::decode_from_slice(&s.input, bincode::config::standard().with_limit::<1024>())
                .map_err(invalid)?;
        if n != s.core.len() || m != s.input.len() {
            return Err(invalid("trailing snapshot data"));
        }
        if core.debug_mapper_name() != self.core.debug_mapper_name() {
            return Err(invalid("snapshot mapper configuration mismatch"));
        }
        // Check structural storage sizes before moving immutable ROM into candidate.
        for space in ["prg_ram", "chr_ram"] {
            if core.debug_storage(space).map(|s| s.len())
                != self.core.debug_storage(space).map(|s| s.len())
            {
                return Err(invalid("snapshot storage configuration mismatch"));
            }
        }
        core.take_rom_from(&mut self.core);
        self.core = core;
        self.inputs = inputs;
        self.cycles = s.cycles;
        self.frames = s.frames;
        self.artificial = s.artificial;
        self.previous = None;
        self.output = Default::default();
        self.audio = Default::default();
        Ok(())
    }
    fn translate(&self, a: &Address) -> Result<Option<Address>, ApiError> {
        if a.space != "cpu" || a.offset >= 65536 {
            return Err(invalid("expected CPU address 0..65535"));
        }
        Ok(self
            .core
            .debug_peek(a.offset as u16)
            .and_then(|(_, b)| b)
            .map(|b| self.rom.binding(b)))
    }
    fn inspect(&mut self, a: &Address, n: usize) -> Result<Vec<u8>, ApiError> {
        if n > 65536 || a.offset.checked_add(n as u64).is_none() {
            return Err(invalid("peek range exceeds limits"));
        }
        if a.space == "cpu" {
            if a.offset + n as u64 > 65536 {
                return Err(invalid("CPU range"));
            }
            return (0..n)
                .map(|i| {
                    self.core
                        .debug_peek((a.offset + i as u64) as u16)
                        .map(|v| v.0)
                        .ok_or_else(|| invalid("side-effect-free I/O peek unsupported"))
                })
                .collect();
        }
        if a.space == "ppu" {
            if a.offset + n as u64 > 16384 {
                return Err(invalid("PPU range"));
            }
            return Ok((0..n)
                .map(|i| self.core.debug_ppu_peek((a.offset + i as u64) as u16))
                .collect());
        }
        let bytes = if a.space == "rom" {
            Some(self.rom.bytes.as_slice())
        } else {
            self.core.debug_storage(&a.space)
        }
        .ok_or_else(|| invalid("unsupported backing storage"))?;
        bytes
            .get(a.offset as usize..a.offset as usize + n)
            .map(Vec::from)
            .ok_or_else(|| invalid("backing range outside storage"))
    }
    fn configure_instrumentation(&mut self, c: TraceConfig) -> Result<(), ApiError> {
        self.previous = None;
        self.trace.configure(c).map_err(invalid)
    }
    fn events(&self, offset: usize, limit: usize) -> Result<Vec<TraceEvent>, ApiError> {
        if limit > 1000 {
            return Err(invalid("trace limit exceeds 1000"));
        }
        Ok(self.trace.query(offset, limit))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn event_irq_and_acknowledgement_replay_at_cpu_cycle_boundaries() {
        // Unoptimized bincode decoding of the boxed PPU frame buffer during
        // restore needs more than the default 2 MiB test thread stack.
        std::thread::Builder::new()
            .stack_size(8 * 1024 * 1024)
            .spawn(check_event_irq_replay)
            .unwrap()
            .join()
            .unwrap_or_else(|panic| std::panic::resume_unwind(panic));
    }

    fn check_event_irq_replay() {
        fn serial(value: u8) -> Vec<u8> {
            (0..5)
                .flat_map(|bit| [0xa9, (value >> bit) & 1, 0x8d, 0, 0xa0])
                .collect()
        }
        let mut bytes = vec![0xea; 16 + 256 * 1024];
        bytes[..16].copy_from_slice(b"NES\x1a\x10\x00\x90\x68\0\0\x07\x07\0\0\0\0");
        let setup = [serial(0), serial(0x14), serial(4), vec![0x58]].concat();
        let handler = [serial(0x14), serial(4)].concat();
        for page in bytes[16..].chunks_exact_mut(32768) {
            page[..setup.len()].copy_from_slice(&setup);
            page[256..256 + handler.len()].copy_from_slice(&handler);
            page[32764..].copy_from_slice(&[0, 0x80, 0, 0x81]);
        }
        let mut emu = Emulator::from_rom(Rom::from_bytes(bytes).unwrap()).unwrap();
        emu.run(31, 1000).unwrap();
        let banks = emu.bank_context();
        assert_eq!(banks.prg_banks, [Some(8), Some(9), Some(10), Some(11)]);
        const LIMIT: u32 = 0x2800_0000;
        *emu.core.test_event_timer().unwrap().0 = LIMIT - 2;
        let saved = emu.snapshot().unwrap();
        emu.trace.config.enabled = true;
        let mut replay = Vec::new();
        for _ in 0..2 {
            emu.restore(&saved).unwrap();
            emu.clear_trace();
            for (cycles, asserted) in [(LIMIT - 1, false), (LIMIT, true), (LIMIT, true)] {
                emu.tick().unwrap();
                let (counter, irq) = emu.core.test_event_timer().unwrap();
                assert_eq!((*counter, irq), (cycles, asserted));
                assert_eq!(emu.bank_context(), banks);
            }
            for _ in 0..20 {
                if emu.state().main.pc == 0x8100 && !emu.state().main.mid_instruction {
                    break;
                }
                emu.tick().unwrap();
            }
            assert_eq!(emu.state().main.pc, 0x8100);
            let events = emu.trace.query(0, 100);
            let irq = events
                .iter()
                .find(|e| e.kind == EventKind::Interrupt)
                .unwrap();
            replay.push((
                irq.cycle,
                emu.state(),
                serde_json::to_value(events).unwrap(),
            ));
            emu.run(10, 1000).unwrap();
            let (cycles, irq) = emu.core.test_event_timer().unwrap();
            assert_eq!((*cycles, irq), (0, false));
            emu.run(10, 1000).unwrap();
            let (cycles, irq) = emu.core.test_event_timer().unwrap();
            assert_eq!((*cycles, irq), (1, false));
        }
        assert_eq!(replay[0], replay[1]);
        emu.reset().unwrap();
        assert_eq!(
            emu.bank_context().prg_banks,
            [Some(0), Some(1), Some(2), Some(3)]
        );
        assert_eq!(*emu.core.test_event_timer().unwrap().0, 0);
    }
}
