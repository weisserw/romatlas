#!/usr/bin/env python3
"""Prove archival fidelity, exclusions and failure preservation with a synthetic ROM."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

import archive

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "target/release/romatlas"
SCRIPT = ROOT / "scripts/archive.py"


def call(*args, ok=True):
    result = subprocess.run(list(map(str, args)), capture_output=True, text=True)
    assert (result.returncode == 0) == ok, (args, result.stdout, result.stderr)
    return json.loads(result.stdout if ok else result.stderr)


def retained(root):
    return {str(p.relative_to(root)): p.read_bytes() for p in root.rglob("*")
            if p.is_file() and p.name not in {"game.o", "romatlas-rebuilt.gb"}}


with tempfile.TemporaryDirectory(prefix="romatlas-archive-") as temporary:
    base = Path(temporary)
    # Editorial hex-case changes need no new literals, even when the baseline
    # contains no uppercase hexadecimal letters (the real queue failure).
    original = {"game.asm": b"lda $abef\n"}
    edited = {"game.asm": b"lda $ABEF\n"}
    case_plan = archive.recipe(original, edited, "nes")
    assert case_plan["version"] == 3
    archive.render(case_plan, original, base / "hex-case")
    assert archive.files(base / "hex-case") == edited
    assert any("hex_case_copy" in op for op in case_plan["files"]["game.asm"]["operations"])
    for reference in [["game.asm", -1, 1, "upper"], ["game.asm", 0, 1, "upper"],
                      ["game.asm", 5, 2, "upper"], ["game.asm", True, 1, "upper"],
                      ["game.asm", 5, 1, "invalid"]]:
        invalid = {"version": 3, "baseline_sha256": case_plan["baseline_sha256"], "files": {
            "bad.asm": {"sha256": archive.sha(b"A"), "operations": [{"hex_case_copy": reference}]}}}
        try:
            archive.render(invalid, original, base / "bad-case")
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid case reference: {reference}")
        assert not (base / "bad-case/bad.asm").exists()
    data = bytearray(0x8000)
    data[0x100:0x103] = bytes([0xc3, 0x50, 1])
    data[0x150:0x153] = bytes([0x00, 0x18, 0xfd])
    data[0x14d] = (-sum(data[0x134:0x14d]) - 25) & 255
    rom = base / "Owned synthetic.gb"
    rom.write_bytes(data)
    work = base / "workspace with spaces"
    call("python3", ROOT / "scripts/disassemble.py", rom, "--workspace", work, "--json")
    owned = work / "input/game.rom"
    state = work / "analysis/state.json"
    call(BIN, "store", "init", owned, "--output", state)
    call(BIN, "store", "annotate", owned, "--store", state, "--offset", "256",
         "--length", "3", "--kind", "code", "--provenance", "static", "--confidence", "0.8")
    call(BIN, "store", "export", owned, "--store", state, "--output", work / "maps/current.sym")
    call("python3", ROOT / "scripts/commentary.py", "prepare", work, "--json")
    destination = base / "atlas with spaces" / "gb" / "synthetic" / hashlib.sha256(data).hexdigest()
    save = ["python3", SCRIPT, "archive", work, "--name", "synthetic", "--output", destination]
    incomplete = base / "incomplete archive"
    partial = call("python3", SCRIPT, "archive", work, "--name", "synthetic",
                   "--output", incomplete)
    assert not partial["editorial_complete"]
    assert json.loads((incomplete / "archive.json").read_text())["editorial_complete"] is False
    partial_restore = base / "partial restored"
    assert call("python3", SCRIPT, "restore", incomplete, "--rom", rom,
                "--out", partial_restore)["byte_identical"]
    assert retained(partial_restore / "source") == retained(work / "commentary/source")
    source = work / "commentary/source"
    bank = source / "bank_000.asm"
    program = bank.read_text().replace("code_00_0100", "StartGame").replace("jp $0150", "jp SyntheticEntry")
    bank.write_text("; A synthetic entry with an intentional uncertainty (?).\n" + program)
    (source / "synthetic_constants.inc").write_text("; Author-defined constant.\nDEF SyntheticEntry EQU $0150\n")
    game = source / "game.asm"
    game.write_text('INCLUDE "synthetic_constants.inc"\n' + game.read_text())
    review_path = work / "commentary/review.json"
    review = json.loads(review_path.read_text())
    for row in review["regions"]:
        row.update(status="reviewed", summary="Synthetic reviewed uncertainty", source=["bank_000.asm:1"])
        if row["kind"] == "Code":
            row["units"] = [{"name": "SyntheticEntry", "offset": row["offset"], "length": row["length"],
                             "status": "reviewed", "summary": "Synthetic entry", "source": ["bank_000.asm:1"]}]
    review["editorial_audit"] = {"status": "reviewed", "notes": "Synthetic complete editorial pass"}
    review_path.write_text(json.dumps(review))
    # A hand-edited review cannot bypass the final naming check.
    constants = source / "synthetic_constants.inc"
    original_constants = constants.read_text()
    constants.write_text(original_constants + "DEF Retry_0150 EQU $0150\n")
    status = archive.editorial_status(work, json.loads((work / "workspace.json").read_text()), owned)
    assert not status["complete"] and "Retry_0150" in status["reasons"][0]
    constants.write_text(original_constants)
    scratch = work / "analysis/raw-results.json"
    scratch.write_text(json.dumps({"bytes": list(data)}))
    (work / "analysis/toolkit-issues.md").write_text("EXCLUDED TOOLKIT ISSUE\n")
    extra = work / "commentary/conclusions.md"
    extra.write_text("Final conclusions reference analysis/raw-results.json, intentionally omitted.\n")
    scratch_doc = work / "analysis/scratch.md"
    scratch_doc.write_text("Temporary scratch document\n")
    call(*save, ok=False)  # Unknown final documents require explicit inclusion.
    save += ["--document", "commentary/conclusions.md", "--omit-document", "analysis/scratch.md"]
    # Commentary assets are reconstructed from metadata-only ROM slices.
    extracted = source / "extracted.bin"
    extracted.write_bytes(data[0x100:0x103])
    complete_result = call(*save)
    assert complete_result["exact_source"] and complete_result["editorial_complete"]
    assert json.loads((destination / "archive.json").read_text())["editorial_complete"] is True
    plan = json.loads((destination / "editorial.json").read_text())
    assert plan["version"] == 2
    assert plan["files"]["extracted.bin"]["rom_slice"] == [0x100, 3]
    assert not (destination / "extracted.bin").exists()
    # Bounds and type errors fail before creating the asset.
    for bounds in [[-1, 3], [0, 0], [len(data), 1], [True, 3], [0], "bad"]:
        invalid = {"version": 2, "baseline_sha256": {}, "files": {
            "asset.bin": {"sha256": archive.sha(bytes(data[:3])), "rom_slice": bounds}}}
        try:
            archive.render(invalid, {}, base / "bad-slice", bytes(data))
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid ROM slice: {bounds}")
        assert not (base / "bad-slice/asset.bin").exists()
    archived = retained(destination)
    assert "commentary/conclusions.md" in archived
    assert "analysis/raw-results.json" not in archived
    assert "analysis/scratch.md" not in archived
    assert "analysis/toolkit-issues.md" not in archived
    assert not any(Path(name).suffix in {".asm", ".gb", ".rom", ".png", ".2bpp", ".o"} for name in archived)
    restore = ["python3", SCRIPT, "restore", destination, "--rom", rom]
    restored = base / "restored source"
    result = call(*restore, "--out", restored)
    assert result["exact_source"] and result["byte_identical"]
    assert retained(restored / "source") == retained(source)
    assert (restored / "reading-after.asm").read_bytes() == (work / "commentary/reading-after.asm").read_bytes()
    call(*restore, "--out", restored, ok=False)
    # Whole-directory replacement removes stale artifacts.
    (destination / "stale.txt").write_text("old")
    call(*save)
    assert not (destination / "stale.txt").exists()
    intact = retained(destination)
    # Binary assets may only be recovered from the original ROM/baseline.
    asset = source / "new.png"
    asset.write_bytes(b"unarchivable binary edit")
    call(*save, ok=False)
    assert retained(destination) == intact
    asset.unlink()
    # Failed replacements preserve the existing archive exactly.
    bank.write_text(bank.read_text().replace("jp ", "call ", 1))
    call(*save, ok=False)
    assert retained(destination) == intact
    wrong = base / "wrong.gb"
    wrong.write_bytes(bytes([1]) + bytes(data[1:]))
    rejected = base / "rejected"
    call("python3", SCRIPT, "restore", destination, "--rom", wrong, "--out", rejected, ok=False)
    assert not rejected.exists()
    # Integrity rejects edited metadata before generating any final output.
    editorial = destination / "editorial.json"
    editorial.write_text(editorial.read_text() + " ")
    call(*restore, "--out", rejected, ok=False)
    assert not rejected.exists()

    # NES restore accepts the same revision under either container format.
    nes = base / "fixture.nes"
    image = b"NES\x1a" + bytes([1, 1]) + bytes(10 + 16384 + 8192)
    nes.write_bytes(image)
    workspace = base / "nes-work"
    call("python3", ROOT / "scripts/disassemble.py", nes, "--workspace", workspace, "--json")
    call("python3", ROOT / "scripts/commentary.py", "prepare", workspace, "--json")
    archive.ROOT = base
    game = base / "atlas/nes/fixture"
    result = archive.archive(workspace, None, "fixture", BIN)
    assert Path(result["archive"]) == game
    metadata = json.loads((game / "archive.json").read_text())
    index = (game.parent / "README.md").read_text()
    guide = (game / "README.md").read_text()
    assert "[Fixture](fixture/README.md)" in index and "atlas/nes/fixture " in guide
    assert "fingerprint" not in (index + guide).lower() and archive.sha(image)[:12] not in index + guide
    assert metadata["artifacts"]["README.md"] == archive.sha(guide.encode())
    assert metadata["nes_payload_sha256"] == archive.sha(image[16:])
    assert metadata["nes_header"] == image[:16].hex()
    command = ["python3", SCRIPT, "restore", game, "--rom", nes]
    assert call(*command, "--out", base / "exact")["exact_source"]
    alternate = image[:7] + b"\x08" + image[8:]
    nes.write_bytes(alternate)
    adapted = base / "adapted"
    result = call(*command, "--out", adapted)
    assert result["header_adapted"] and result["byte_identical"] and not result["exact_source"]
    assert nes.read_bytes() == (adapted / "source/image.nes").read_bytes() == alternate
    assert call(BIN, "verify", nes, "--generated", adapted / "source")["byte_identical"]
    # A hand-edited header can span several literal rows in an include.
    literal = base / "literal"
    literal.mkdir()
    (literal / "image.nes").write_bytes(alternate)
    (literal / "layout.cfg").write_bytes((adapted / "source/layout.cfg").read_bytes())
    (literal / "game.asm").write_text('.segment "IMAGE"\n.include "header.asm"\n'
                                      '.incbin "image.nes", 16, 24576\n')
    include = literal / "header.asm"
    include.write_text("Container:\n.byte $4e, $45, $53, $1A ; magic\n"
                       ".byte $01, $01" + ", $00" * 10 + "\n")
    before = include.read_bytes()
    archive.adapt_literal_header(literal, alternate[:16])
    assert include.read_bytes() == before
    archive.adapt_literal_header(literal, image[:16])
    assert 'Container:' in include.read_text() and '; magic' in include.read_text()
    assert call(BIN, "verify", nes, "--generated", literal)["byte_identical"]
    for bad in (alternate[:-1] + b"X", alternate + b"X", b"BAD!" + alternate[4:],
                alternate[:5] + b"\x00" + alternate[6:], alternate[:6] + b"\x04" + alternate[7:]):
        nes.write_bytes(bad)
        call(*command, "--out", rejected, ok=False)
        assert not rejected.exists()
    nes.write_bytes(alternate)
    (game / "archive.json").write_text(json.dumps(dict(metadata, nes_payload_sha256="a" * 64)))
    nes.write_bytes(image)
    try:
        archive.archive(workspace, None, "fixture", BIN)
    except ValueError as error:
        assert "distinct name" in str(error)
    else:
        raise AssertionError("replaced a different NES variant")
    nes.write_bytes(alternate)
    metadata["nes_header"] = alternate[:16].hex()
    (game / "archive.json").write_text(json.dumps(metadata))
    call("python3", SCRIPT, "restore", game, "--rom", nes, "--out", rejected, ok=False)
    assert not rejected.exists()

print("archive exact-source/ROM fidelity, evidence exclusions, replacement and failure-preservation regressions passed")
