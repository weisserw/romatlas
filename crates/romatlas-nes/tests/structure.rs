use romatlas_core::{Provenance, RegionKind};
use romatlas_nes::{
    Rom,
    decode::{self, Context, Cpu},
    mapping::{Entry, Mapping, View},
};
fn rom(mapper: u8) -> Rom {
    let mut data = vec![0; 16 + 32768];
    data[..4].copy_from_slice(b"NES\x1a");
    data[4] = 2;
    data[6] = mapper << 4;
    Rom::from_bytes(data).unwrap()
}
#[test]
fn decoding_keeps_operand_width_and_indirect_uncertainty() {
    let ctx = Context::default();
    let abs = decode::decode(Cpu::Main, &[0xad, 0x01, 0], 0x8000, ctx).unwrap();
    assert_eq!(abs.assembly.as_deref(), Some("lda a:$0001"));
    assert_eq!(abs.length, 3);
    let branch = decode::decode(Cpu::Main, &[0xd0, 0xfc], 0x8000, ctx).unwrap();
    assert_eq!(branch.successors, vec![0x8002, 0x7ffe]);
    let jmp = decode::decode(Cpu::Main, &[0x6c, 0xff, 0x80], 0x8000, ctx).unwrap();
    assert!(jmp.successors.is_empty());
    assert_eq!(jmp.references[0]["indirect"], true);
    assert!(decode::decode(Cpu::Main, &[0x20, 0], 0x8000, ctx).is_err());
}
#[test]
fn code_mapping_checks_operand_bank_boundaries_and_rejected_edit_is_transactional() {
    let r = rom(2);
    let mut m = Mapping::new(&r);
    let entry = Entry {
        id: 0,
        offset: 16 + 8191,
        length: 3,
        kind: RegionKind::Code,
        provenance: Provenance::Static,
        confidence: 1.0,
        label: Some("Boundary".into()),
        comment: String::new(),
        evidence: String::new(),
        views: vec![View {
            cpu: Cpu::Main,
            cpu_address: 0x9fff,
            context: Context {
                prg_banks: [Some(0), Some(2), Some(2), Some(3)],
                ..Context::default()
            },
            uploaded: false,
        }],
    };
    // A three-byte JSR would cross the CPU slot into a nonadjacent physical bank.
    let mut r = r;
    r.bytes[16 + 8191] = 0x20;
    let before = serde_json::to_value(&m).unwrap();
    assert!(m.annotate(&r, entry.clone()).is_err());
    assert_eq!(serde_json::to_value(&m).unwrap(), before);
    let mut valid = entry;
    valid.views[0].context.prg_banks[1] = Some(1);
    assert!(m.annotate(&r, valid).is_ok());
}
#[test]
fn static_aliases_and_banked_identity_are_distinct() {
    let mut r = rom(0);
    r.bytes.truncate(16 + 16384);
    r.bytes[4] = 1;
    r = Rom::from_bytes(r.bytes).unwrap();
    assert_eq!(r.translate(0x8000), r.translate(0xc000));
    let banked = rom(2);
    assert!(banked.translate(0x8000).is_none());
    assert!(banked.translate(0x4000).is_none());
    assert_eq!(banked.translate(0x1800).unwrap().offset, 0);
}

#[test]
fn only_fixed_mmc1_resolves_prg_without_bank_evidence() {
    let mut bytes = rom(1).bytes;
    bytes[7] = 8;
    bytes[11] = 7;
    let banked = Rom::from_bytes(bytes.clone()).unwrap();
    assert!(banked.canonical_cpu(16).is_err());
    bytes[8] = 5 << 4;
    let fixed = Rom::from_bytes(bytes).unwrap();
    assert_ne!(banked.info.sha256, fixed.info.sha256);
    for pc in [0x8000, 0xa000, 0xc000, 0xffff] {
        let offset = fixed.translate(pc).unwrap().offset as usize;
        assert_eq!(offset, 16 + pc as usize - 0x8000);
        assert_eq!(fixed.canonical_cpu(offset).unwrap(), pc);
        assert!(banked.translate(pc).is_none());
    }
}

#[test]
fn nina_prg_latch_stops_static_discovery_before_the_next_fetch() {
    let mut bytes = rom(0).bytes;
    bytes[6..9].copy_from_slice(&[0x20, 0x28, 0x10]);
    bytes[10] = 7;
    bytes[4] = 4;
    bytes[5] = 2;
    bytes.resize(16 + 65536 + 16384, 0);
    // STA $7FFD / NOP / RTS. Only STA has a known PRG bank.
    bytes[16..21].copy_from_slice(&[0x8d, 0xfd, 0x7f, 0xea, 0x60]);
    let image = Rom::from_bytes(bytes).unwrap();
    let result = romatlas_nes::analysis::discover(
        &image,
        &Mapping::new(&image),
        &serde_json::json!({"entrypoints": [{
            "offset": 16, "cpu_address": 0x8000, "context": {"prg_banks": [0,1,2,3]}
        }]}),
        &Default::default(),
        &Default::default(),
    )
    .unwrap();
    assert_eq!(result["total"], 1);
    assert_eq!(result["visited"], 1);
}

#[test]
fn sunsoft_low_window_requires_explicit_storage() {
    use romatlas_nes::{decode::Backing, mapping::resolve};
    let mut bytes = rom(5).bytes;
    bytes[7] = 0x40;
    let r = Rom::from_bytes(bytes).unwrap();
    let mut ctx: Context = serde_json::from_str(r#"{"prg_banks":[0,1,2,3]}"#).unwrap();
    assert_eq!(resolve(&r, 0x6001, ctx), None);
    ctx.prg_6000 = Some(Backing::Rom(2));
    assert_eq!(
        resolve(&r, 0x6001, ctx),
        Some(romatlas_nes::image::address("rom", 16 + 16385))
    );
    ctx.prg_6000 = Some(Backing::Ram(0));
    assert_eq!(
        resolve(&r, 0x6001, ctx),
        Some(romatlas_nes::image::address("prg_ram", 1))
    );
    ctx.prg_6000 = Some(Backing::Disabled);
    assert_eq!(resolve(&r, 0x6001, ctx), None);
}

#[test]
fn cprom_ines_has_fixed_prg_but_nes2_requires_four_chr_pages() {
    use romatlas_nes::emulator::Emulator;
    let r = rom(13);
    assert_eq!(r.translate(0xffff).unwrap().offset, 16 + 32767);
    let mut bytes = r.bytes;
    bytes[7] = 8;
    bytes[11] = 7;
    assert!(Emulator::from_rom(Rom::from_bytes(bytes).unwrap()).is_err());
}

#[test]
fn multicart_outer_writes_end_static_bank_propagation() {
    for address in [0x6000_u16, 0x7fff, 0x5fff] {
        let mut bytes = rom(15).bytes;
        bytes[7] = 0x20;
        bytes[4] = 16;
        bytes[5] = 32;
        bytes.resize(16 + 512 * 1024, 0);
        bytes[16..20].copy_from_slice(&[0x8d, address as u8, (address >> 8) as u8, 0x60]);
        let image = Rom::from_bytes(bytes).unwrap();
        let result=romatlas_nes::analysis::discover(&image,&Mapping::new(&image),
            &serde_json::json!({"entrypoints":[{"offset":16,"cpu_address":0x8000,"context":{"prg_banks":[0,1,14,15]}}]}),
            &Default::default(),&Default::default()).unwrap();
        assert_eq!(result["total"], if address < 0x6000 { 2 } else { 1 });
    }
}

#[test]
fn mmc5_stops_at_prg_registers_and_keeps_ram_out_of_rom_views() {
    use romatlas_nes::mapping::resolve;
    for address in [0x5100_u16, 0x5113, 0x5114, 0x5115, 0x5116, 0x5117, 0x5205] {
        let mut bytes = rom(5).bytes;
        bytes[5] = 1;
        bytes[7] = 8;
        bytes[10] = 7;
        bytes.resize(16 + 40960, 0);
        bytes[16..20].copy_from_slice(&[0x8d, address as u8, (address >> 8) as u8, 0x60]);
        let image = Rom::from_bytes(bytes).unwrap();
        let ctx: Context = serde_json::from_value(serde_json::json!({
            "prg_banks":[null,null,null,0],"prg_ram_banks":[0,null,null,null],
            "prg_6000":{"ram":0}
        }))
        .unwrap();
        assert_eq!(resolve(&image, 0x8001, ctx), resolve(&image, 0x6001, ctx));
        assert_eq!(resolve(&image, 0x8001, ctx).unwrap().space, "prg_ram");
        assert_eq!(resolve(&image, 0xa000, ctx), None);
        let mut conflict = ctx;
        conflict.prg_banks[0] = Some(0);
        assert_eq!(resolve(&image, 0x8001, conflict), None);
        let result = romatlas_nes::analysis::discover(
            &image,
            &Mapping::new(&image),
            &serde_json::json!({"entrypoints":[{"offset":16,"cpu_address":0xe000,"context":ctx}]}),
            &Default::default(),
            &Default::default(),
        )
        .unwrap();
        assert_eq!(result["total"], if address == 0x5205 { 2 } else { 1 });
    }
}

#[test]
fn competition_board_needs_bank_evidence_and_exact_memory_sizes() {
    use romatlas_nes::{emulator::Emulator, mapping::resolve};
    let mut bytes = vec![0; 16 + 256 * 1024];
    bytes[..16].copy_from_slice(b"NES\x1a\x10\x00\x90\x68\0\0\x07\x07\0\0\0\0");
    let r = Rom::from_bytes(bytes.clone()).unwrap();
    assert!(resolve(&r, 0x8000, Context::default()).is_none());
    let mut ctx = Context::default();
    ctx.prg_banks[0] = Some(24);
    assert_eq!(resolve(&r, 0x8000, ctx).unwrap().offset, 16 + 24 * 8192);
    for (field, value) in [(4, 8), (10, 0), (11, 8), (6, 0x92)] {
        let mut invalid = bytes.clone();
        invalid[field] = value;
        assert!(Emulator::from_rom(Rom::from_bytes(invalid).unwrap()).is_err());
    }
}
