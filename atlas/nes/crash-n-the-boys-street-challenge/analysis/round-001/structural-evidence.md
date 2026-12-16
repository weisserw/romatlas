# Round 001 structural evidence

Header was validated by configured toolkit inspect and byte-identical baseline.
Physical layout: header [0,16), PRG [16,131088), CHR [131088,262160).
MMC3 CPU mappings address PRG, while PPU pattern fetches address CHR. CHR is sixteen
8 KiB pattern banks of fixed 16-byte 2bpp tiles; game-specific tile ownership is unresolved.
Full CHR image classification makes no claim of every tile being displayed.

Hardware vectors at [131082,131088) contain NMI $FFF1, reset $FFF4, IRQ $FFF7.
The three fixed-bank JMP trampolines and their validated statically traversed paths
are in static-initial.json (107 candidates, no diagnostics, no budget exhaustion).
Discovery conservatively stops at calls/mapper writes. instruction-audit.json
holds exact local decoding and physical execution views; observed status requires
an accepted contextual instruction fetch in contexts-*.json. RAM fetches at
$07E1 and $07E4 retain RAM identity and are not attributed to ROM upload origins.

Uniform $FF runs of at least 64 bytes were inspected at exact change boundaries.
They occur near physical PRG bank tails; surrounding variation is excluded. These
are generic Data, not a claim of original padding organization. Repeated non-$FF
runs were retained unknown because repeated valid instructions can be ambiguous.
The supported $FF ranges are in current internal map and the classification script.
No observed or accepted static code overlaps these uniform candidates. Specific
consumer and fill purpose remain unresolved.

Startup instrumentation initially enabled all event kinds, and a 180-frame request
hit its bounded execution timeout. Subsequent calls filter to Instruction,
ControlFlow and BankSwitch with zero detail capacity. Progression skips use disabled
tracing, followed by short samples; coverage therefore excludes untraced intervals.
Timeouts leave partial progress and are not a proof that the requested frames ran.
No unsupported API or compatibility claim is made.

## Dialogue batch

PRG bank 10 begins with JMP $B1EB, followed by a 16-byte header/prefix area and a
360-byte array of 180 little-endian values. Their minimum $8178 matches the start
of visible text immediately after the array; maximum $B1B2 lies in the final text
paragraph in the following bank. All targets are in the adjacent dialogue span.
This supports a non-code directory structurally, while selector domain and per-item
string bounds remain unresolved. Text was inspected across every 256-byte block:
letters/words, zero spaces, encoded punctuation and repeated formatting/control
markers persist through physical bank 11 offset $11EA. At offset $11EB an LDX
instruction begins the following code routine, exactly matching the bank entry
JMP destination $B1EB. The text end and code start were inspected together.
Encoded text classification does not assert complete grammar or natural display
of every line. Text-evidence.json records exact intervals and block statistics.
