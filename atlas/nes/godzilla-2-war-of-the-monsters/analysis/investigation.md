# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly | pass-001 | incomplete

ROM classification: 99.99% (262139 / 262160 bytes classified; 21 bytes unknown).

Godzilla 2 — War of the Monsters, English NES, mapper 1. Internal map has 755 evidence-bearing regions, 111 labeled, 29848 code bytes and 232291 non-code bytes. Editorial review pending. Execution sampling separately covered 3,166 unique physical opcode starts (2,577 ordinary, 589 additional artificial only), 7,001 bytes including operands. Zero aggregate drops, detail deliberately discarded. No step timeout. The lead queue was empty, so no supplied lead outcomes.

[Structural ledger](pass-001-notes.md) · [scenarios](scenarios.json) · [gameplay](gameplay.md) · [raw baseline](baseline-verification.json) · [verified checkpoint](pass-001-verification.json) · [map](../maps/pass-001.json) · [source](../generated/pass-001/game.asm). map.validate, save, export, checkpoint validation and byte-identical verification succeeded. SHA-256 of the checkpoint map is 97adfc892ccf846e7879e0b479aa9b5839694e3e474f00156f2b900247f58d3f. Input unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Natural mission 1, unit list and End Turn demonstrated ordinary progression. Page and row edits loaded mission 12. A separate slot-18 position patch led to a destruction panel. Both forced result branches showed terminal screens and returned to selection. No claim of completing a mission normally. Additional scenario permutations do not target the remaining structural uncertainty.

**Redirect questions, physical offsets inclusive.** $0C004-$0C006, $10004-$10006, $14004-$14006 and $18004-$18006 contain AE × 3 at upper alias $FFF4. Differentiate replacement padding from intentional LDX $AEAE using replicated reset templates and when MMC1 exposes the final page. Equivalent EA triples in the other copies match the observed NOP bridge. The differing triples are not demonstrated by that match. $1D05D, $1D144, $1D19B, $1D1F2 and $1D24C each hold $60. Compare the four parallel directional handlers with their unconditional tail transfers and neighboring dispatch targets, and assess the first double return independently. $1EE15-$1EE18 is a separate four-byte $60 run after the last mode-7 dispatch target. Examine whether repeated empty state stubs or a data boundary can be independently supported. No direct incoming edge was established for these bytes. Further work needs template and table-bound inference, not a longer replay. No terminal exhaustion claim.

Physical 8 KiB counts follow. CHR banks 00 through 15 each have the same separately checked totals.

| Bank | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 |
| PRG 01 | 2084 | 6108 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 2911 | 5281 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 7 | 8182 | 8189 | 3 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 7 | 8182 | 8189 | 3 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 7 | 8182 | 8189 | 3 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 7 | 8182 | 8189 | 3 |
| PRG 12 | 3030 | 5162 | 8192 | 0 |
| PRG 13 | 7597 | 595 | 8192 | 0 |
| PRG 14 | 7686 | 501 | 8187 | 5 |
| PRG 15 | 6512 | 1676 | 8188 | 4 |
| CHR 00–15 each | 0 | 8192 | 8192 | 0 |

## Round 2 disassembly | pass-002 | incomplete

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

763 evidence-bearing regions, 111 labeled. 29864 code and 232291 noncode bytes. Preserved all prior regions. R1-reset-slot and R1-motion-exit verified as 12 and 4 Static code bytes. R1-input-spare ($1D05D) and R1-list-spares ($1EE15–18) remain blocked because return stubs and data spacing are both plausible. No new observed classification. Reused [scenarios](scenarios.json), including the artificial encounter. Combined sampled coverage is 3,715 physical starts and 8,190 instruction bytes. No new replay.

[Review and commentary handoff](pass-002-notes.md) · [lead history](leads.json) · [validation](pass-002-annotations.txt) · [map](../maps/pass-002.json) · [generated source](../generated/pass-002/game.asm) · [byte-identical verification](pass-002-verification.json). Internal state, current export and checkpoint map match SHA-256 581c167b47ce082d22ab2e2ae1d885ad01c43d57d030699b70e0a8baa499d5ed. Validation and rebuild passed. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Editorial migration pending.

| Physical bank | Code | Noncode | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 8192 | 8192 | 0 |
| PRG 01 | 2084 | 6108 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 8192 | 0 |
| PRG 03 | 2911 | 5281 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 8192 | 0 |
| PRG 05 | 10 | 8182 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 8192 | 0 |
| PRG 07 | 10 | 8182 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 8192 | 0 |
| PRG 09 | 10 | 8182 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 8192 | 0 |
| PRG 11 | 10 | 8182 | 8192 | 0 |
| PRG 12 | 3030 | 5162 | 8192 | 0 |
| PRG 13 | 7597 | 595 | 8192 | 0 |
| PRG 14 | 7690 | 501 | 8191 | 1 |
| PRG 15 | 6512 | 1676 | 8188 | 4 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

## Round 3 disassembly | pass-003 | complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The evidence-backed subtotal remains 262,155 bytes (29,864 code and 232,291 noncode). Five additional bytes count as generic Data of unknown meaning solely by explicit user batch exception. Mapped noncode totals 232,296 bytes. The ordinary structural test remains unresolved for those five. The pass-002 store, current export and checkpoint independently gave exactly the same physical complement, within the ten-byte limit. Only two unlabeled Manual regions were added through map.annotate, with zero confidence in a structural inference and no execution views.

| Historical lead | Physical offset, length | Physical bank and upper CPU alias | Region |
|---|---|---|---|
| R1-input-spare | 118877, 1 ($1D05D) | PRG 14, $D04D | 764 |
| R1-list-spares | 126485, 4 ($1EE15–$1EE18) | PRG 15, $EE05–$EE08 | 765 |

The [round-two review](redirect/r2-stack/review.md) left both return stubs and spacing plausible. Neither lead gained structural or execution evidence. [Lead history](leads.json) remains unchanged. No new research or replay. [Scenarios](scenarios.json) still cover 3,715 physical instruction starts and 8,190 instruction bytes across ordinary and artificial runs. All 763 earlier regions match pass-002 exactly. All 765 regions have evidence notes and 111 have labels.

The saved store and [current export](../maps/current.json) validated against the unchanged ROM and match the [pass-003 map](../maps/pass-003.json) at SHA-256 `109af925cb50e3d50786b2f895b82600322ba880c1b91197aa0b5615f12515b6`. [Checkpoint verification](pass-003-verification.json) confirmed a byte-identical rebuild of the [source](../generated/pass-003/game.asm). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary handoff covers the two new Manual regions and their neighboring source boundaries. Retain the ambiguity and separate fallback count.

| Bank | Code | Evidence-backed noncode | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 01 | 2084 | 6108 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 03 | 2911 | 5281 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 05 | 10 | 8182 | 0 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 07 | 10 | 8182 | 0 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 09 | 10 | 8182 | 0 | 8192 | 0 |
| PRG 10 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 11 | 10 | 8182 | 0 | 8192 | 0 |
| PRG 12 | 3030 | 5162 | 0 | 8192 | 0 |
| PRG 13 | 7597 | 595 | 0 | 8192 | 0 |
| PRG 14 | 7690 | 501 | 1 | 8192 | 0 |
| PRG 15 | 6512 | 1676 | 4 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 | 8192 | 0 |
