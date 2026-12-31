# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Disassembly pass 001 — structural evidence

Input hash and exact map hash in [verification](pass-001-verification.json). [Baseline](baseline-verification.json) verified once. No incoming lead IDs or prior decisions to revisit. [Scenarios](scenarios.json) and [gameplay](gameplay.md) separate controller routes from edits. [Map](../maps/pass-001.json) records exact half-open file ranges via offset and length including the header. All regions have Static structural evidence. No claim that all entries occur in a natural season.

### Bank and control reconstruction

Use b as the physical **16 KiB** page in this section. Its physical start is 16 + b × 16384. For b=0..6, $8000..BFFF uses [2b,2b+1,14,15]. Page 7 is fixed at $C000..FFFF under control $1E. The lower slots are left unresolved in fixed code views. Reset context was [0,1,14,15]. The eight matching $BFE0 or $FFE0 stubs initialize the PPU and mapper and jump to $C000. Their ordinals and vector triples match all eight page endings. No execution claimed for these copies. $BFF8 identifies the active page for code at $C078 and $C5C4. $C87E, $C897, $C8B0 and $C8C9 shift five bits to control, CHR0, CHR1 and PRG respectively. $C8E2 temporarily maps Y for a copy. $C949 takes a stacked destination, selects page Y and plants $C979 so RTS restores the old bank at $C97A. The NMI call at $C0C4 follows a serial selection of page 4. These contracts resolve cross-bank entries without treating mapper register numbers as slot numbers.

[RPC helper](r1.py), [vector and pointer checks](audit1.py), [opcode lengths](scan1.py), [accepted graph](static1.py), [gap screen](filter1.py) and [map plan](map1.py) document the process. Static discovery from $C000, $C060, $C3A0 with reset context and budget 500 returned 192 candidates and no diagnostics. Reset waits for vblank, clears RAM and seeds task $80. $C060 saves registers, guards NMI and triggers DMA. $C3A0 displays the diagnostic. Further graph expansion uses official instruction widths, JSR and fallthrough, branch destinations, terminal barriers and explicit entry contracts. The graph reported zero overlapping or invalid decodes. Separate traversal with observed roots suppressed gives the same graph using the $C97A bank-return entry. All observed physical opcode starts match. No indirect transfer followed purely because its bytes resemble a pointer.

* $C5EE receives task slot X and page A. $C5B6 pushes high then low from X+3 and X+2, maps X+1, and uses RTS. This explains repeated immediate pairs before task launches, including $7FFF becoming $8000 and $CEFF becoming fixed $CF00. $C616 and $C64F save task stack pointers. $C630 performs the complementary wake protocol. Page 1 handles menus, season and screens. Page 2 supplies presentation and calculation routines. Page 3 launches field tasks. Page 4 provides display updates.
* Page 0 uses doubled channel offsets to JMP via $8195 and a masked 5-bit command via $833A. Page 1 indexes $99F2 by a doubled low nibble before pushing a return word. Page 5 selects $910E or $9160, tests against $29 then doubles the index to push a return word. Pointer RPC hypotheses were checked with these consumers and independent adjacent starts. The latter three RTS tables require +1. Handlers use matching stream or object cursors and return to the same dispatcher or its scheduler.
* Page 5 contains parallel handlers for two sides. The recorded additional entries in static1.py include paired $805C/$888B and $8423/$8C54 object-field operations, $9BA6/$9C0F parallel updates and $9C78/$9E14 task waits. $99FD pops an address into $0668..69, paired with stacked restoration at $9B63. $D190/$D19F/$D1AE pop return words to object slots at offsets 5, 8 or 11 before scheduler continuation. Direct saved-address writes and the shared $EC object pointer explain the apparent gaps around command resumes. Fixed $C7F9/$C815/$C833 implement pointer clearing, address conversion and shift/subtract arithmetic. Fixed $D35D/$D3AD obtain object addresses through the same stride table. $D5A1 shifts and adds for a product and $D5C6 tests relative positions and returns carry. Local contracts and neighboring routine boundaries support these roles independently of reachability.

### Data checks

Compared gaps with the observed instruction set, neighboring transfers and indexed references. Longer accidental instruction runs were examined for plausible competing control flow. Examples include page 0 $8574 alternating high bytes of pointers and $8822 triplets, page 1 $B7F8 repeated tiles, page 2 $A842 gradual word values, page 3 $AA24/$AD24 repeated fixed fields, page 4 $854C palette rows and $8D3F tile runs, page 5 $BDD0 signed small deltas, page 6 $A500 two-byte grids and fixed $E510/$E911 runs of alternating bits. None showed a coherent competing routine. Generic Data can group multiple records. Internal record layouts and individual DMC sample bounds remain open. Twelve 336-byte roster blocks follow twelve stride-matched pointers at page 0 $B000. CHR starts at physical $20010 with 32 MMC1 pattern pages. Repeated and blank 16-byte tiles are included. Header, vectors, zero runs and diagnostic text are accounted separately. No exported fallback used.

### Progression evidence

Page 1 $84C8 doubles $8F into the matchup table. $8139 compares against 10 before the end sequence. $8511 initializes $8A..8B to BCD 1:30 and $9E04 decrements it. After expiry, task $80 waited via $C616 with SP=$DC and stacked $8528 and $8132. Substituting the equivalent fourth-quarter return $859D, updating period $8D and score $42..43, preserved the caller and let the field task finish. $859E increments quarter, displays scores and compares $43 and $48. Championship and roster frames confirm the edited route. The final period was skipped, not played through. Shortening the wait counter $81 and saved X during $9DD2 changes only the artificial presentation timeline. Clean title restored for the separate Coach branch.

### Trace accounting

Each retained context file records physical offsets, opcode hits and actual slot tuples. Capacity 0 intentionally discards event detail, with aggregate_dropped zero on inspected summaries. Trace cleared before snapshot branches and at the boundaries in scenarios.json. Separate stepping windows with trace disabled are gaps. No successive edge through those gaps was used. The context files provide corroboration, with all structural map claims static. Report1 counts the union of unique starts and full instruction spans, independently of annotation provenance.


### Pass 001 totals

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Internal map covers 41,558 code bytes in 20,252 instructions and 220,602 non-code bytes including header and CHR. All 126 regions have evidence. Traced 3,876 physical opcode starts covering 7,569 instruction bytes across mixed, natural and artificial windows. These are sampled observations. No unknown complement. Structural classification complete for this pass. Full commentary and editorial review pending.

| Physical bank | Code | Non-code | Unknown | Traced instruction bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 1242 | 6950 | 0 | 1026 |
| PRG 01 | 24 | 8168 | 0 | 0 |
| PRG 02 | 7837 | 355 | 0 | 1271 |
| PRG 03 | 24 | 8168 | 0 | 0 |
| PRG 04 | 2122 | 6070 | 0 | 355 |
| PRG 05 | 24 | 8168 | 0 | 0 |
| PRG 06 | 8192 | 0 | 0 | 722 |
| PRG 07 | 2236 | 5956 | 0 | 326 |
| PRG 08 | 816 | 7376 | 0 | 327 |
| PRG 09 | 24 | 8168 | 0 | 0 |
| PRG 10 | 7998 | 194 | 0 | 1105 |
| PRG 11 | 6607 | 1585 | 0 | 267 |
| PRG 12 | 0 | 8192 | 0 | 0 |
| PRG 13 | 24 | 8168 | 0 | 0 |
| PRG 14 | 4364 | 3828 | 0 | 2170 |
| PRG 15 | 24 | 8168 | 0 | 0 |
| CHR 00–15 each | 0 | 8192 | 0 | 0 |

[Checkpoint](pass-001-verification.json) validated and rebuilt byte-identically. [Map](../maps/pass-001.json) and [assembly](../generated/pass-001/game.asm) are local. No incoming leads, no unresolved classification ranges. See [investigation](investigation.md) for bank, static graph and data checks and [scenarios](scenarios.json) for trace evidence. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Free disk 19 GiB, scratch 12 KiB.

Sampled gains in route order. Each line gives context file, distinct physical instructions in the file, additional starts, additional instruction bytes and the observed first PRG slot. Remaining slots are first+1, 14, 15.

```
analysis/r1mixed.json 1206 1206 2335 [0, 2, 4, 8]
analysis/r1routes1.json 1678 702 1375 [0, 2, 4, 6, 8, 10]
analysis/r1routes2.json 1457 338 654 [0, 2, 4, 6, 8, 10]
analysis/r1routes3.json 1633 426 851 [0, 2, 4, 6, 8, 10]
analysis/r1routes4.json 918 38 79 [0, 2, 4, 8]
analysis/r1routes5.json 1241 207 441 [0, 2, 4, 8]
analysis/r1routes6.json 1264 52 101 [0, 2, 4, 6, 8, 10]
analysis/r1routes7.json 1707 306 583 [0, 2, 4, 6, 8, 10]
analysis/r1routes8.json 1730 132 256 [0, 2, 4, 6, 8, 10]
analysis/r1routes9.json 1656 469 894 [0, 2, 4, 6, 8, 10, 12]
```

## Round 1 redirect

See [findings and limits](redirect/round1-banks/findings.md), [reproducible checks](redirect/round1-banks/check.py) and [results](redirect/round1-banks/results.txt). R1-FE00 isolates a self-referential transfer fragment inside the data window. Review its structure independently of use. All accepted counts remain unchanged.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

R1-FE00 verified as a static 17-byte embedded code fragment [$1FE10,$1FE21), CPU $FE00 through $FE10 in [*,*,14,15]. [Independent check and edits](pass2.py) used the pass-001 input and [redirect evidence](redirect/round1-banks/findings.md). The two absolute STX destinations minus operand offsets 3 and 6 give the same origin. INX sets Z across both stores and BNE targets the load. With writable backing the low operands advance together from 0 through 255 and wrap, copying $FF00–FFFF to zero page. On this cartridge writes go to MMC1. Relocating the bytes alone cannot fix those addresses. All eight CopyFromPage callers select display or play records with no supporting relocation. No NES execution, development origin or return path inferred. Page 0 $A9D4 programs a DMC interval ending at $FE00 inclusive, overlapping the first opcode. The two following $EA bytes at $FE11–12 may be padding before patterned data, with no independent continuation beyond the loop. Keep them in PatternTail. Revisit use only with new evidence of relocation or a supported entry.

Internal store has 128 evidence-bearing regions, 41,575 code bytes (20,259 instructions), 220,585 non-code. [Scenarios](scenarios.json) reused unchanged, including Coach and artificial championship and roster. Other modes do not resolve writable origin. No new fetches. Prior mixed natural and edited samples cover 3,876 starts and 7,569 instruction bytes. Prior graph checks apply to pass-001, excluding the fragment with no established continuation.

| Physical bank | Code | Non-code | Unknown | Traced instruction bytes |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 1242 | 6950 | 0 | 1026 |
| PRG 01 | 24 | 8168 | 0 | 0 |
| PRG 02 | 7837 | 355 | 0 | 1271 |
| PRG 03 | 24 | 8168 | 0 | 0 |
| PRG 04 | 2122 | 6070 | 0 | 355 |
| PRG 05 | 24 | 8168 | 0 | 0 |
| PRG 06 | 8192 | 0 | 0 | 722 |
| PRG 07 | 2236 | 5956 | 0 | 326 |
| PRG 08 | 816 | 7376 | 0 | 327 |
| PRG 09 | 24 | 8168 | 0 | 0 |
| PRG 10 | 7998 | 194 | 0 | 1105 |
| PRG 11 | 6607 | 1585 | 0 | 267 |
| PRG 12 | 0 | 8192 | 0 | 0 |
| PRG 13 | 24 | 8168 | 0 | 0 |
| PRG 14 | 4364 | 3828 | 0 | 2170 |
| PRG 15 | 41 | 8151 | 0 | 0 |
| CHR 00–15 each | 0 | 8192 | 0 | 0 |

map.validate, save, export and [checkpoint verification](pass-002-verification.json) passed byte-identically. [Map](../maps/pass-002.json) ea793e8f and [assembly](../generated/pass-002/game.asm) are the new base. No new leads. Structural classification complete. Commentary must cover the split of SampleData, update AdjustShortRange and uncertainty 2 with the nibble-dependent increment from redirect, and verify the full current source. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 19 GiB free, scratch 1.1 MiB.

## Round 2 redirect handoff

Pass-002 ea793e8f, source 5c07a195. [Delta review and directory evidence](redirect/round2-delta/findings.md) confirms exact empty complement and bounds the play and replacement rows within existing PlayData. R1-FE00 remains verified. Zero bytes proposed or accepted here. [Ledger](leads.json) has no ready leads. Final editorial audit and verification pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 19 GiB free, scratch 1.1 MiB.
