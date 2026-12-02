# Round 4 — redirect handoff (attempt r4-a1)

- Input checkpoint: **pass-004** (verified). Map, source, state and the binary were not changed.
- ROM classification: 100.00% (393232 / 393232; 0 unknown). Proposed classification changes: 0. Proposed text
  corrections: L-012.
- Research dir: [analysis/redirect/r4-a1/](../redirect/r4-a1/). It holds labelcmp.py, labelcmp_out.txt and
  spot_regions.txt. Scratch is empty.
- Unknown complement ledger: empty (analysis.unknown is empty at pass-004).

## 1. PCM format in banks 0/1: 4-bit confirmed
The consumer code shows the samples are packed 4-bit, not raw 8-bit. Evidence from bank 13, prg_banks
[14,13,0|1,15]:
- `PlayScenePcm @sample_loop` ($B090) reads `(Ptr14),y`. It shifts the byte right 4 times and masks with
  `and #$0f` to get the high nibble. It then reloads the byte and masks again to get the low nibble.
- Each nibble indexes `PcmLevels` ($B192, phys 111010), a 16-entry level table:
  01 10 20 30 38 3c 3e 3f 41 42 44 48 50 60 70 7f.
- For each nibble, `PcmOutputLevel` writes four levels to DMC_RAW. With P as the previous level and L as the
  new one, it writes (M+P)/2, then M=(L+P)/2, then (L+M)/2, then L. This is 4x linear interpolation, with a
  `PcmWaitLoop` delay of PcmRate iterations after each write.
- The scene tables (re-read) are unchanged from round 3:
  - pages 32/16/16;
  - starts $00/$00/$10;
  - banks 0/1/1;
  - rates 7/10/6.

The map wording for regions 826-828 ("raw 8-bit DMC direct-load PCM samples") is therefore wrong. The byte
classification (Data), the bounds and the labels are all correct.

## 2. Bounded spot check: map notes vs commentary (banks 0, 1, 6, 7, 10, 12)
- labelcmp.py compares each map region with the commentary source headers. It checked 257 regions.
- Kind, extent and label: 0 mismatches. Every map label is present in the commentary.
- Concrete inconsistencies found:
  - (a) Regions 826/827/828 say 8-bit PCM (see section 1).
  - (b) Regions 809-815 have the comment "map/track-select screen". The only consumer path is the bank-12
    pre-race intro: InitIntroScreen, then DrawTrackMapScreen, using MapScreenLo/Hi/Bank. The commentary calls
    these the track intro map for TrackId 0-6.
  - (c) The evidence for regions 809-825 cites the old symbols SceneParamA/B/C. The commentary now names them
    SceneScreenBank/Hi/Lo.
  - (d) The evidence for region 808 (7:$B912) still says "statically unreachable ... never fetched as an
    opcode". L-011 neutralised only the comment.
  - (e) Commentary only: the PcmWaitLoop note (notes.txt:957) says "GaugeShapePtr iterations". The code reads
    `PcmRate`, which is the same $0019 alias.
- Wording that is acceptable as is:
  - Regions 143/195/208 contain the tool text "unreached gap". They also say "Reachability unresolved", so
    this is not a non-use claim.

## Lead
**L-012** (ready, low, 0 B). This is a text-only map.annotate change: offset, length, kind, provenance,
confidence and label stay the same. The exact wording is in leads.json.
- (a) PCM evidence and comments, regions 826-828:
  - Evidence: "packed 4-bit PCM, two samples per byte, high nibble first". Each nibble indexes PcmLevels
    (bank 13 $B192, 16 DMC levels $01-$7F). PcmOutputLevel writes four linearly interpolated DMC_RAW levels
    per nibble, each followed by a PcmRate delay.
  - Comment: "packed 4-bit PCM speech sample, post-race scene N".
- (b) Regions 809-815: change "(map/track-select screen)" to "(track intro map screen, TrackId N; drawn by
  DrawTrackMapScreen from InitIntroScreen, bank 12)".
- (c) Regions 809-825: change SceneParamA/B/C to SceneScreenBank/Hi/Lo.
- (d) Region 808 evidence: change it to "not a target of decoded control flow; not observed fetched as an opcode
  in the r2-a1 watch".
- (e) Commentary:
  - Change GaugeShapePtr to PcmRate in the PcmWaitLoop note.
  - Remove the bank-0 header sentence about the map's "8-bit" wording, and close the uncertainties.md item.
  - Rebuild, then verify byte_identical.

## Rejection review (terminal-classification assessment)
The round-3 review ([round-3-redirect.md](round-3-redirect.md)) is reused because its premises are unchanged.
- Round 4 changed only region subdivision and text (L-010/L-011). The pass-004 verification shows 100%,
  0 unknown, byte-identical.
- The decisive artifacts still hold: r3-a1 coverage.json and the rlechain extent proof (re-checked in the
  round-4 disassembly), flowcheck.py (0 flow conflicts) and r2-a1 watch_b912.json.
- New this round: the 4-bit finding changes only the format description, not the data role. The consumer
  still reads every byte of banks 0/1 as sample data through `lda (Ptr14),y`. The tiling is still exact.
  Nothing makes code possible in banks 0/1.
- Strongest competing interpretation: the lone RTS bytes $B912/$A253 are pad rather than code. This is
  unchanged, cannot be discriminated, and is already at confidence 0.5 with the residual recorded.
- Outcome: no classification correction is supported. No further redirect avenue remains.
  - Gameplay: S-012 is still deferred (round 3 gives the reason).
  - Unresolved semantic meanings (crew roles, scene identities) are commentary uncertainty. They do not
    affect classification.

## Recommendation
Run one minimal **new cycle for L-012 only**:
1. Disassembly: the text-only map.annotate change, then validate and export byte-identical.
2. Commentary: rebuild and verify.
3. Final acceptance with the editorial audit. No new redirect is needed.

If the coordinator prefers, it may instead fold L-012 into the final editorial audit and accept directly. L-012
changes no bytes, no classification and no bounds.
