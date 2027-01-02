# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly, pass-001

No analysis/leads.json items. Baseline and new pass verified. All page numbers in this section denote 16 KiB MMC1 pages. File offset = 16 + page × 16384 + low 14 bits. See the per-bank accounting below for physical 8 KiB banks.

- r1/vectors.json contains bounded static-only discovery from reset/NMI/IRQ ($C000/$C003/$C006), 1000 instruction budget, 24 candidates. The initial slot context was [0,1,30,31]. The reset prologue establishes a stack, waits for vblank and sets up the mapper. r1/scan.py uses the configured decoder's instruction lengths and official encoding filter, follows branches and calls, and records conflicts. r1/graphs.py and r1/extra.py extend that graph. r1/build.py contains final exclusions and annotation criteria. Intermediate scans include hypotheses superseded by review. r1/review.json is the final candidate batch submitted with map.annotate. All entries use Static provenance, even where sampled execution independently corroborates them.
- $C9A8 saves $8000 and pushes $C9D0 as an RTS continuation. $C9DA/$C7F9/$FF00 write the low nibble as the MMC1 page. $C9CE enters $8000 + 3 × upper nibble. $C9D1 restores the caller page. This and the NMI's explicit page 5 call to $800C justify local contexts [2p,2p+1,30,31] for code slots. Fixed code only assumes high slots [30,31]. Mapper code checks $8000 against the page and $C000 for JMP. Alternate high-window stubs use only their own high pair as entry views, without asserting the mapping survives MMC1 writes or these aliases were observed. Page 7 contains the exact same 92-byte retry routine as page 15. The final CLC/BCC has no fallthrough at $FF5C.
- Three-byte slots containing addresses into text or packed streams use a different contract. $D128/$D146 read address words in the directory. $D7F8 resolves selector pairs through the same scheme. Null slots are reserved records. $C410 uses zero-terminated run/literal packets. $D171 distinguishes flagged raw tiles from packed tiles. Packet parsing matches adjacent boundaries for the image pages, including flag-prefixed blocks in pages 6 and 9. Page 8 has separate 16-byte-stride pattern arrays, not inferred from a failed packet parse. Dialogue controls and repeated English strings terminate before FF runs. Generic data for map and mixed script payloads follows direct and indirect consumer checks, record comparisons and a scan for competing control flow. Long paths with a valid return inside image and sound data were inspected, including the real page 7 writer. Incidental decodes in periodic rows lack control or stack contracts.
- $CC38, $D8BA and page E $AACA each hold descending thresholds and handler words through threshold zero. Corresponding indirect jumps at $CC35/$D8B7 and $AABE, plus stack restoration through $AAC1, support their code paths. Page 3 $9AD8/$9ADD select low/high action bytes with nonzero type, then push continuation and jump via $CC. Page 4 $990B and page 5 $8279 push adjusted handler words for RTS dispatch. The page 5 directory ends at $82D2 where the first handler starts. This supports 33 entries, without treating the entire numerical comparison range as addresses. Page 5 $89CB branches after LDA #1, so $89CD begins duration data. Additional static slices include page 4 $801E/$8037 handling $0608/9 and $0700 transfers, page 3 $ADD5 setting fields consumed at $ADDF, and fixed $C967 servicing $2007 reads. Natural selection of these routines is unresolved.
- Residual $0AAD4 (page 2 $AAC4) is a lone RTS after a tail JMP $ABAA and before independent $AAC5. Residual $1335B–$1335D (page 4 $B34B) decodes as LDA #$20 / RTS immediately after a terminal JMP and before the keyboard. No direct inbound path or local address or address-minus-one word was found. A fallback space helper could fit, but an adjacent data prefix is competitive. Inspect alternate split references, calling conventions and related keyboard/scene handlers in redirect. Do not extrapolate the absence of linear fallthrough to proof of data. No gameplay sample contradicted the accepted graph or resolved those bytes. Additional repetitive input is unlikely to decide these two boundaries.

## Round 1 verification and physical counts

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

Incomplete. 691 Static regions with evidence. 24177 code bytes and 237979 non-code bytes including the iNES header. 1181 natural and 3328 artificial sampled physical instruction starts, 3344 unique across both. Context and physical alias checks passed.

Physical bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
0 | 6 | 8186 | 8192 | 0
1 | 1045 | 7147 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 27 | 8165 | 8192 | 0
4 | 258 | 7934 | 8192 | 0
5 | 847 | 7344 | 8191 | 1
6 | 1724 | 6468 | 8192 | 0
7 | 1765 | 6427 | 8192 | 0
8 | 2031 | 6161 | 8192 | 0
9 | 3722 | 4467 | 8189 | 3
10 | 2256 | 5936 | 8192 | 0
11 | 27 | 8165 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 27 | 8165 | 8192 | 0
14 | 0 | 8192 | 8192 | 0
15 | 119 | 8073 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 27 | 8165 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 27 | 8165 | 8192 | 0
20 | 0 | 8192 | 8192 | 0
21 | 27 | 8165 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 27 | 8165 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 27 | 8165 | 8192 | 0
26 | 0 | 8192 | 8192 | 0
27 | 27 | 8165 | 8192 | 0
28 | 6 | 8186 | 8192 | 0
29 | 2090 | 6102 | 8192 | 0
30 | 7410 | 782 | 8192 | 0
31 | 655 | 7537 | 8192 | 0

Unclassified file offsets are $0AAD4 and $1335B–$1335D inclusive. No redirect leads supplied. See [investigation](investigation.md) for the directory, handlers, data checks and unresolved entry contracts. [Scenarios](scenarios.json) includes routes, patch values, state, new sampled starts and evidence. Frame budgets completed in saved routes. Trace capacity zero intentionally discarded detail, aggregate drops zero. An early startup probe hit the default timeout and a pagination test was stopped. Saved experiments used the higher bounded timeout and stop paging at total. All sampled instructions agree with static classification. Natural Laboratory and Sound Test, artificial Well, field, Ball Court, Tentacula and ending visits added no conflicting code. No natural completion claim.

map.validate, map.save and map.export succeeded. [pass-001](pass-001-verification.json) validates maps/pass-001.json and confirms generated/pass-001 rebuilt byte-identically, SHA-256 ca5e923560757524879f28a3ed8ec3ecfeeebab3c981deb487fc3ec2ff59cbaa. No editorial review in this phase. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly handoff — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the explicit user exception only. The [pass-001 internal backup](state-pass-001.json) matched the frozen map. Before writing, the unique physical complement including the header was exactly [[43732,1],[78683,3]] in decimal offset and length pairs, four bytes within the ten-byte limit. All 691 Static regions remain unchanged. Via map.annotate the user-authorized structural proof exception added two unlabeled Manual Data regions of unknown meaning. Confidence 0.5 records the unresolved code/data ambiguity. No structural proof or reachability is inferred from the choice.

- ID 692, file $0AAD4, bank 5, CPU $AAC4 in [4,5,30,31]. The preceding balanced tail jump and separate following entry leave an isolated RTS and a single datum plausible.
- ID 693, file $1335B–$1335D, bank 9, CPU $B34B–$B34D in [8,9,30,31]. Indexed glyph reads start at $B34E. An independent LDA #$20 / RTS helper and detached data remain plausible.

Reused the [rejection review](redirect/r01-tail/review.md) and [scenario history](scenarios.json). No [lead IDs](leads.json) consumed or produced, no new gameplay or research, no change to execution evidence. The 693 regions cover 24,177 code and 237,983 non-code bytes including the header.

Physical 8 KiB bank | Code | Non-code | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
0 | 6 | 8186 | 8192 | 0
1 | 1045 | 7147 | 8192 | 0
2 | 0 | 8192 | 8192 | 0
3 | 27 | 8165 | 8192 | 0
4 | 258 | 7934 | 8192 | 0
5 | 847 | 7345 | 8192 | 0
6 | 1724 | 6468 | 8192 | 0
7 | 1765 | 6427 | 8192 | 0
8 | 2031 | 6161 | 8192 | 0
9 | 3722 | 4470 | 8192 | 0
10 | 2256 | 5936 | 8192 | 0
11 | 27 | 8165 | 8192 | 0
12 | 0 | 8192 | 8192 | 0
13 | 27 | 8165 | 8192 | 0
14 | 0 | 8192 | 8192 | 0
15 | 119 | 8073 | 8192 | 0
16 | 0 | 8192 | 8192 | 0
17 | 27 | 8165 | 8192 | 0
18 | 0 | 8192 | 8192 | 0
19 | 27 | 8165 | 8192 | 0
20 | 0 | 8192 | 8192 | 0
21 | 27 | 8165 | 8192 | 0
22 | 0 | 8192 | 8192 | 0
23 | 27 | 8165 | 8192 | 0
24 | 0 | 8192 | 8192 | 0
25 | 27 | 8165 | 8192 | 0
26 | 0 | 8192 | 8192 | 0
27 | 27 | 8165 | 8192 | 0
28 | 6 | 8186 | 8192 | 0
29 | 2090 | 6102 | 8192 | 0
30 | 7410 | 782 | 8192 | 0
31 | 655 | 7537 | 8192 | 0

Internal map.validate passed before and after annotation and on reload. map.save and map.export succeeded. Internal state, current export and [pass-002](../maps/pass-002.json) match. Portable validation and [generated/pass-002 verification](pass-002-verification.json) passed byte-identical against unchanged input SHA-256 ca5e923560757524879f28a3ed8ec3ecfeeebab3c981deb487fc3ec2ff59cbaa. Fresh source awaits commentary and editorial review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
