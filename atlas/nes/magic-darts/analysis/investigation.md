# Investigation ledger

Entries follow checkpoint order. Pass-002 supersedes the initial assessment of the two mask tests.

## Round 1 · disassembly evidence · pass-001

No incoming leads, no IDs consumed or produced. File offsets are hexadecimal and half-open. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) rebuilt the unchanged 262160-byte image exactly. [Map](../maps/pass-001.json) and internal state validated. 1020 regions carry structural evidence, 144 have labels, editorial work pending. [Scenario routes](scenarios.json), [gameplay](gameplay.md) and [toolkit report](toolkit-issues.md) retained. No toolkit issues found.

### Code and context

- [RPC samples](r1/discovery.json) cover the three little-endian vectors at 2000A, main loop, score service, sound and fixed jump entries. Static traversal stopped early at calls and mapper writes. [CFG](r1/find.py) supplements this via explicit call contracts and [entry list](r1/roots.py) using [decoder helper](r1/cfg.py). Direct branches, fallthrough, calls, jumps, RTS, RTI and indirect boundaries were checked for conflicts and unsupported opcodes. No overlaps or unexpected opcodes in accepted paths. [Pointer cross-check](r1/pointers.txt) uses analysis.pointers, listing physical table, slots and targets. A word alone never establishes code. Paired indexed loads into $0416/$0417, a jump through the pair and handler exits to matching local continuations establish the menu, match, animation, scoring and display queue cases. Table ends abut first handler code. One-based modes include a null slot. The sound interpreter dispatch masks the low nibble and indexes 16 words at $DD4D. Its second computed jump subtracts three times the shift count from $C6BE into consecutive LSR/ROR pairs. No assumption that every entry executes.
- $FF8A resets MMC1, serial helper $FFE0 writes five bits, control $1C and PRG 0 restore [0,1,14,15]. $F003 goes to $F851 then $8000, $FFCB through $F000 to $F776, $FFCE is RTI. $F042..$F12F wrappers select pair 2/3 by passing 1 to $F130, call a page-aligned JMP over a 13-byte identifying caption, then restore pair 0/1. Pair 4/5 is selected for drawing. Static upper-slot-only regions leave lower slots unspecified. The 16 KiB span C010..10010 is identical to 1C010..20010. Every 16 KiB bank ends with the same 128-byte signature, MMC1 setup, vectors and gaps. The encoded absolute calls and vector placement establish upper-pair views for copies. These are structural CPU placement contracts only. Sampled execution uses upper pair 14/15 exclusively. Duplicate code and data retain separate physical identities.
- Extra static entries include matching cleanup jumps at 005AA, 005ED and 1C169 to shared exits, the alternate BUST string setup at 02A41, the per-player score routine at 03420, timer loops at 01885, the last-opponent comparison and paired flags at 050DE, event selector update at 054F0 and round copy at 06538. They have bounded operands and join the existing code with consistent registers, state fields and return conventions. Sound initialization at 1C86A waits twice on vblank then joins APU setup. Sound debug routines from 1CAFE print five channel values, skip inline captions by absolute jump and edit $E3/$E4 with controller masks. These structural contracts do not establish debug access.
- [Trace aggregates](scenarios.json) union 3900 unique physical starts covering 8803 instruction bytes, including 3382 starts and 7634 bytes from natural routes. Remaining 518 starts and 1169 bytes sampled only after edits. No coverage extrapolation to duplicated banks. See [classification script](r1/classify.py) for exact regions and [counts](r1/counts.py) for an independent physical bitmap. Creation scripts are historical, do not run --write over resumed state.

### Noncode boundaries

[Reference samples](r1/references-ledger.txt) give direct operand candidates by physical interval, up to 16 each. Indexed bases are not final targets. Inline text crossed by jumps, blank runs, menu pointer and PPU command streams, preset strides and numeric ramps are distinct from executable paths. Checked adjacent code, referenced bases, patterns and skipped fragments before fallback. Service data at 06967 is fenced by MD SUB DATA AREA and the coherent PRNG body at 07DC4, with alphabet, animation and grid records. Adjacent MD SUB END marks the tail. Graphics pair 4/5 holds little-endian directories at CPU $8000, $9000, $A000, $B000 and $BC00. Address pairs, height/width bytes, rectangular payloads and optional attributes agree with $F13B, $F22D, $F330 and $F513 and indirect PPU/OAM loops. Zero-edged alignment is kept apart from record payload where supported. $CDCC is read as DMC pairs by $C2C4 with writes to $4012/$4013. The two start indices put sample-pattern runs at $E900 and $ED00. Data classification stops at clear code $F000 regardless of playback length. Audio command streams, envelope records and palette sets use visible repeated formats and engine references. No claim about every subordinate record or sample playback boundary. Entire CHR follows the iNES region contract for planar pattern storage. Empty bank bodies between repeated boot blocks are entirely zero.

### Open work

- 03E20..03E22 and 03E48..03E4A in pair 0/1, plus 0CAFD..0CAFE and 1CAFD..1CAFE in upper pairs 6/7 and 14/15. These extra $60 bytes immediately follow RTS. Both no-op entries and separators remain possible. No direct edge identified. Compare repeated routine termination conventions, address-taking and plausible alternate service layouts in redirect.
- 0CDD3..0CDDC and 1CDD3..1CDDC. LDA $E3, CMP #$FF agrees with adjoining debug state. BNE and JMP both land at $CDCC, independently established DMC parameters. Examine a possible truncated or conditionally assembled debug fragment. The contradictory continuation prevents straightforward CFG promotion. No need to force execution into sound data.
- Broad ordinary experiments reached one-player and Watch play, alternate rules via RAM, match end and high score return. Extra permutations are unlikely to distinguish these six short gaps. No leads were assigned. Classification incomplete, full current-source commentary next, redirect to evaluate the unresolved intervals. No terminal exhaustion claim.

ROM classification: 99.99% (262136 / 262160 bytes classified; 24 bytes unknown).
Code 32026 noncode 230110 {'Data': 35647, 'Code': 32026, 'Text': 946, 'Padding': 62445, 'Image': 131072} labels 144

| Physical 8 KiB bank | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5755 | 2437 | 8192 | 0 |
| PRG 1 | 7209 | 979 | 8188 | 4 |
| PRG 2 | 4321 | 3871 | 8192 | 0 |
| PRG 3 | 1509 | 6683 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 86 | 8106 | 8192 | 0 |
| PRG 6 | 3434 | 4748 | 8182 | 10 |
| PRG 7 | 3010 | 5182 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 86 | 8106 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 86 | 8106 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 86 | 8106 | 8192 | 0 |
| PRG 14 | 3434 | 4748 | 8182 | 10 |
| PRG 15 | 3010 | 5182 | 8192 | 0 |
| CHR 0 through 15, each | 0 | 8192 | 8192 | 0 |

## Round 2 · disassembly handoff · pass-002

Input pass-001 → [pass-002](../maps/pass-002.json). [R1-01](leads.json) verified, +18 Static code bytes, no new leads. [Independent checks](r2/verify.py) confirm the preset RTS, $E3 sentinel test and matching relative and absolute destinations at the $CDCC DMC boundary in both upper views. New IDs 1021 and 1022. All 1020 prior regions compare equal by ID. Internal validation, save, export, stock validation, generation and [byte-identical verification](pass-002-verification.json) succeeded. State, current and checkpoint SHA256 d9fa958a17bc523b97923a12ac4e552932ee5afca8bf3139ae1cdfa43a824b0f. Disk 24 GiB free and 188 KiB scratch before and after. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Incomplete despite rounding. Physical gaps [03E20,03E22), [03E48,03E4A), [0CAFD,0CAFE), [1CAFD,1CAFE) remain ambiguous between empty returns and separators. Reused [gameplay](gameplay.md) and [scenarios](scenarios.json), including natural 301 and Watch, edited Winner, Clock, Half It and Count Up to High Score and title. No further campaign or terminal milestone identified. Alternate countdown lengths and double rules share the match flow and offer no evident route to those bytes. No new execution. Sampled coverage unchanged at 3900 starts and 8803 bytes, 7634 bytes natural. Commentary next, update both former raw mask gaps and nearby stale references. Prior commentary untouched.


### Why the fragment stands independently

[Redirect review](redirect/r1-structure/review.md) narrowed the earlier objection to execution beyond the barrier. Physical [0CDD3,0CDDC) and [1CDD3,1CDDC), CPU [$CDC3,$CDCC), slots [?,?,6,7] and [?,?,14,15], each have four complete instructions. $CD00 resets the same mask to $FF that $CD18 reads and tests. $CDBE stores a preset with short addressing and returns. The next load uses this exact byte and comparison. BNE at $CDC7 consumes the comparison flags and adds three to $CDC9, skipping a JMP whose two operands also encode $CDCC. The otherwise odd JMP to the next instruction has a precedent at $C334, where the branch destination differs. The $C2C4 reader independently constructs $CDCC + twice the selector modulo the initial byte shift, then reads successive bytes for $4012 and $4013. A pre-table literal would explain neither the specific sentinel flow nor the skipped instruction addressing that very boundary. Both transfers reach data. No functional continuation, caller or historical cause inferred. Reopen only on conflicting structural evidence.

The [prior scan](redirect/r1-structure/check.txt) and [indirect controls](redirect/r1-structure/context.txt) still apply to the extra returns. The new transfers add no edges there. At CPU $BE10 and $BE38 in [0,1,14,15] and $CAED in both upper views, prior RTS ends fallthrough. The two-byte repeats and duplicated singleton lack an independent slot layout or entry constructor. Manual RTS execution cannot separate the alternatives. No supported adjacent continuations remain for this lead.

ROM classification: 100.00% (262154 / 262160 bytes classified; 6 bytes unknown).
Code 32044 noncode 230110 {'Data': 35647, 'Code': 32044, 'Text': 946, 'Padding': 62445, 'Image': 131072} labels 146

| Physical 8 KiB bank | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5755 | 2437 | 8192 | 0 |
| PRG 1 | 7209 | 979 | 8188 | 4 |
| PRG 2 | 4321 | 3871 | 8192 | 0 |
| PRG 3 | 1509 | 6683 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 86 | 8106 | 8192 | 0 |
| PRG 6 | 3443 | 4748 | 8191 | 1 |
| PRG 7 | 3010 | 5182 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 86 | 8106 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 86 | 8106 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 86 | 8106 | 8192 | 0 |
| PRG 14 | 3443 | 4748 | 8191 | 1 |
| PRG 15 | 3010 | 5182 | 8192 | 0 |
| CHR 0 through 15, each | 0 | 8192 | 8192 | 0 |

## Round 3 · disassembly handoff · pass-003

The user explicitly authorized a single batch of generic Manual Data for the exact pass-002 complement if at most ten bytes remained. Before annotation, the disjoint physical coverage check found exactly six bytes across four half-open ranges.

| ID | File range | Offset | Length | PRG bank |
|---|---|---:|---:|---:|
| 1023 | [$03E20,$03E22) | 15904 | 2 | 1 |
| 1024 | [$03E48,$03E4A) | 15944 | 2 | 1 |
| 1025 | [$0CAFD,$0CAFE) | 51965 | 1 | 6 |
| 1026 | [$1CAFD,$1CAFE) | 117501 | 1 | 14 |

The [prior review](redirect/r2-delta/review.md) could not distinguish independent empty returns from separators after existing returns. Their meaning remains unknown. The four unlabeled map.annotate entries have confidence 0 and no execution views. The map now covers all bytes by user convention. Structural evidence still covers 262,154 bytes, with six manual exceptions. No further research or execution. Sampled execution remains 8,803 bytes, including 7,634 natural. [R1-01](leads.json) remains verified with no new leads.

All 1,022 prior records match [pass-002](../maps/pass-002.json) by ID. Internal and exported validation passed. Saved state, current export and [pass-003](../maps/pass-003.json) share SHA256 `c94f6f328120c0d859f66dcf0e2da94b096af3399ece4a931d518dac9b1e16a5`. The [checkpoint rebuild](pass-003-verification.json) matched all 262,160 original bytes. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Code 32044 noncode 230116 {'Data': 35653, 'Code': 32044, 'Text': 946, 'Padding': 62445, 'Image': 131072} labels 146

| Physical 8 KiB bank | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 5755 | 2437 | 8192 | 0 |
| PRG 1 | 7209 | 983 | 8192 | 0 |
| PRG 2 | 4321 | 3871 | 8192 | 0 |
| PRG 3 | 1509 | 6683 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 |
| PRG 5 | 86 | 8106 | 8192 | 0 |
| PRG 6 | 3443 | 4749 | 8192 | 0 |
| PRG 7 | 3010 | 5182 | 8192 | 0 |
| PRG 8 | 0 | 8192 | 8192 | 0 |
| PRG 9 | 86 | 8106 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 86 | 8106 | 8192 | 0 |
| PRG 12 | 0 | 8192 | 8192 | 0 |
| PRG 13 | 86 | 8106 | 8192 | 0 |
| PRG 14 | 3443 | 4749 | 8192 | 0 |
| PRG 15 | 3010 | 5182 | 8192 | 0 |
| CHR 0 through 15, each | 0 | 8192 | 8192 | 0 |

[Manual decision record](manual-fallback.md). Commentary handoff covers the four replacement entries and references to the former gaps.
