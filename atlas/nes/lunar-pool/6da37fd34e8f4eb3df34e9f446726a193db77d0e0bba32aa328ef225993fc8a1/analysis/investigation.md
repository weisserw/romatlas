# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly | Lunar Pool

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

| Physical range, inclusive | Classified | Unknown | Composition |
|---|---:|---:|---|
| 0000–000F header | 16 | 0 | 16 data |
| 0010–200F PRG 0 | 8192 | 0 | 3897 code, 4295 data |
| 2010–400F PRG 1 | 8192 | 0 | 7568 code, 423 data, 95 text, 106 padding |
| 4010–600F CHR 0 | 8192 | 0 | 4992 image, 2272 data, 928 text |

Internal state has 157 Static regions, 5478 instructions (11465 bytes), 13127 non-code bytes. NROM CPU C000–FFFF uses file offset PC minus BFF0, mirrored at 8000–BFFF, effective banks [0,1,0,1]. No prior leads. No unknown gaps. Readability and editorial work pending.

Validated reset E80C, NMI FF65 and IRQ FF64. Initial discover_context (10000 instructions, 950 per page, static) encountered false paths through C3B4 and post-CF9B records. Rewalked decoded successors with complementary branches C3B0/B2 and D053/55, CF9B five-byte records through FF and CBC9/CBDC zero-terminated strings adjusting stacked returns. C0C0 and F098 address-minus-one tables connect handlers that preserve the sound cursor or return transformed velocities. Reviewed helper contracts individually in [state](state.json). F2D8 is a lower-confidence isolated duplicate of F2C8 inside the same collision loop between a JMP and loop continuation. No claim of a live caller. C000 jumps directly to reset. No unofficial path required.

Thirty D4FA board pointers parse independently to adjacent boundaries through E01E. For each, iterate records until first byte bit 7 set in each of three groups. Widths 3 (2 when low five nonzero and bits 5/6 set, D05B decrements FE/FF), 4 and 2. CHR 0CF6 permutation of 1–60 drives this directory and the D536 rack lookup. Neighboring 10F2 onward includes coordinate-like extras and zeroes, no selected rack claim. C47A–CA20 contains falling timer periods, dispatch, modulation and counted sound definitions with sequence streams. Exact organization of every sound unresolved.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) distinguish natural options, round 1 shots and round 60 selection from artificial stage 31, final-round shot, loss and credits. Accepted coverage lists in traces/*.json are physical instruction starts. 1855 unique starts (3919 instruction bytes) across natural and artificial windows, all match static boundaries. Zero detail capacity deliberately discarded details, no aggregate drops. An initial 15-second traced 120-frame probe timed out and was discarded, replaced with shorter windows, no budget stops in retained routes.

Baseline byte identical. map.validate, map.save and map.export succeeded. pass-001 and duplicate pass-001b verified before minor label corrections. Latest [pass-001c verification](pass-001c-verification.json) validates [current map](../maps/current.json) and byte-identical [local source](../generated/pass-001c/game.asm), ROM SHA-256 6da37fd34e8f4eb3df34e9f446726a193db77d0e0bba32aa328ef225993fc8a1. Next phase should review all generated source, especially sound dispatch, board interpreter and collision loop. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 25 GiB free, scratch below 1 MiB.

### Round 1 redirect complete | pass-001c

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

[Handoff and ledger](redirect/r1-contracts/handoff.md) confirm unchanged 11465 code and 13127 non-code bytes. [Lead R1-PPUCTRL](leads.json) ready for evidence and name correction on 8 existing code bytes, 0 new proposed. CA74 clears bit 0. [Controller tests](scenarios.json) add 88 artificial accepted starts, combined 1943 starts covering 4124 bytes. Preserve [commentary verification](../commentary/verification.json) and [checkpoint](pass-001c-verification.json). No toolkit issues found, see [report](toolkit-issues.md).

### Round 2 disassembly complete | pass-002

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

[Verified R1-PPUCTRL](disassembly/pass-002/handoff.md) from pass-001c. ASL at CA74 clears the shadow bit independently of carry. Corrected two labels and three evidence fields. [Alias decodes and counts](disassembly/pass-002/results) confirm 157 Static regions with evidence, 11465 code and 13127 non-code bytes. No unknown ranges or pending leads.

| Bank | Code | Non-code | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3897 | 4295 | 0 |
| PRG 1 | 7568 | 624 | 0 |
| CHR 0 | 0 | 8192 | 0 |

Reused [scenarios](scenarios.json) through middle and last rounds, loss and credits including debugger routes. Retained 1943 accepted instruction starts covering 4124 bytes. No replay or natural entry claim for the wrapper. Validated, saved and exported [map](../maps/pass-002.json), [byte-identical verification](pass-002-verification.json). Commentary refresh and editorial review pending. Disk 25 GiB free, scratch 456 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.


### Round 2 redirect complete | pass-002

[Source and edge checks](redirect/r2-edges/handoff.md) confirmed R1-PPUCTRL and all 1,291 checked control-flow destinations, including adjusted inline returns. [Lead pass](leads.json) r2-edges has no additions or updates. No further proposals. 24,592 classified bytes, 0 unknown. Prior gameplay and debugger evidence retained, 1,943 starts covering 4,124 bytes. Proceed to final editorial and fidelity audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
