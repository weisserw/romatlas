# Disassembly progress

Workspace initialized; baseline created and verified (maps/baseline.json, raw export only).

## Round 1 - disassembly (phase finished; classification incomplete)

- Game: Jurassic Park (NES, Ocean, 1993). USA release inferred from on-screen "Ocean of America, Inc."; PRG revision not established.
- Input checkpoint: `baseline`. Output checkpoint: `round1-disassembly` (`pass-001` is an earlier checkpoint of the same pass).
- ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
- Verification: byte_identical=True, map sha256 21a2aef7b849e50996abd06d80e98d1ff00c846145359c2d861e4956416e7578 (analysis/round1-disassembly-verification.json). analysis/state.json and maps/current.json are the same map; map.validate ok.

"100.00%" is rounding: two bytes are unknown, so the ROM is not complete.
Exact unknown bytes: file 0x04711 (bank 2, $8701) and 0x09bb1 (bank 4, $9BA1). Each is a lone $60 after a routine's RTS.

| Bank | code | data | text | image | unknown |
|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 | 0 |
| PRG 2 | 2992 | 5199 | 0 | 0 | 1 |
| PRG 3 | 41 | 8151 | 0 | 0 | 0 |
| PRG 4 | 7183 | 1008 | 0 | 0 | 1 |
| PRG 5 | 694 | 7498 | 0 | 0 | 0 |
| PRG 6 | 1223 | 6969 | 0 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8 | 79 | 8113 | 0 | 0 | 0 |
| PRG 9 | 1558 | 6237 | 397 | 0 | 0 |
| PRG 10 | 4705 | 3487 | 0 | 0 | 0 |
| PRG 11 | 5004 | 3188 | 0 | 0 | 0 |
| PRG 12 | 5278 | 1147 | 1767 | 0 | 0 |
| PRG 13 | 341 | 7851 | 0 | 0 | 0 |
| PRG 14 | 7839 | 353 | 0 | 0 | 0 |
| PRG 15 | 1563 | 6629 | 0 | 0 | 0 |
| CHR 0-15 | 0 | 0 | 0 | 131072 | 0 |

Execution coverage (separate metric): 12972 of 17355 statically decoded opcodes (74.7%) were fetched in traced scenarios, some of them artificial.
Every observed opcode lies at a static instruction start. Regions are marked Observed only when all their opcodes were fetched.
Annotation coverage: every region has an evidence string; about 40 routines have names. See the commentary section below.

### How the map was built
- tools/trace_static.py: recursive descent from the vectors, interrupt-handler immediates, bounded jump tables (tools/tables.json) and tools/roots.json. No illegal opcode, overlap or bank conflict.
- tools/segments.py + tools/lz.py: extents of the LZ streams, palettes, attributes, PCM and DPCM.
- tools/build_map.py -> scratch/map_new.json -> tools/commit_map.py (load/validate/save/export).

### Lead outcomes
leads.json was empty at the start. D1-001..D1-004 verified; D1-005 and D1-006 are open.

### Handoff to commentary
1. Main names already in the map: Reset, SetPrgPair, DecompressLz, RunMission, InitMission, LoadAreaHeader, TakeAreaExit, TitleScreen, StampedeStage, TrexStage, TerminalScreen, MusicTick.
2. `Tbl_*` labels are mechanical (bank/address). Replace them when the role is described.
3. $AC26-$B0DF in bank 9 is mostly ASCII terminal text but is still kind Data (split by the read at $B0EE); consider Text.
4. 15 orphan entry points are static code with no known caller (see D1-003). Do not describe them as used.
5. Generic data with no proven consumer: bank tails, $B504-$BF90 (bank 0/1), $CFFC (25 bytes), $E4DE (32 bytes), $B101 (80 bytes, bank 13).
6. Metasprite frames and music patterns are single large regions, not split per frame or pattern.

## Round 1 - commentary (phase finished; final editorial audit not done)

- Input and map checkpoint: `round1-disassembly`, unchanged (map sha256 21a2aef7...). No reclassification.
- Verification: commentary/verification.json, byte_identical=True on the commented source. Reading copy: commentary/reading-after.asm.
- Source is generated from commentary/notes by tools/cmt.py; edit the notes. Procedure and coverage: commentary/progress.md.
- Gap check: all counters zero. Unresolved meanings: commentary/uncertainties.md.

### Handoff to redirect
New leads C1-001 to C1-007 in leads.json. They refine roles and boundaries; only C1-005 bears on the two unknown bytes.
If the map changes, commentary/baseline.json stays frozen: reconcile the notes by address, then rebuild and verify.

## Round 1 - redirect (attempt r1-a1, phase finished)

- Input: `round1-disassembly`. No change to maps, state.json, observed.json, input or commentary. Two bytes remain unknown.
- Result: 32 proposals in `analysis/redirect/r1-a1/proposals.json` (each has `replaces`, `regions`, evidence and confidence). make_proposals.py regenerates them.
- Check: on a private copy, map.load and map.validate succeed with no overlap and no unknown byte. The map was not rebuilt to a ROM.

### Handoff to disassembly
1. Apply P2-P15; each has direct evidence. P16-* are optional table/record splits.
2. Decide P1 (0x4711, 0x9bb1, 0x16ba3) as one question. It is an inference; keeping all three unknown is a valid answer. See the rejection review in investigation.md.
3. Then rebuild and verify byte identity.

### Handoff to commentary
R1-002 (terrain $50 is described the wrong way round) and the renamed or split regions of P2-P16.

### Milestones
Missions 0 and 2 and terminal gate control with health pokes (mission 2 also with area-entry writes); stampede 0 and T. rex 0 won without RAM edits. Details and kinds: scenarios.json.

### Running the bots again
`gcc -O2 -shared -fPIC analysis/redirect/r1-a1/nav.c -o scratch/nav.so`, the same for trexplan.c -> scratch/trexplan.so.
Create scratch/r1 and gunzip the snapshots in r1-a1/run there. `replay.py LOG.json SNAPSHOT` replays a log open loop.

## Round 2 - disassembly (phase finished; classification incomplete)

- Input checkpoint: `round1-disassembly`. Output checkpoint: `round2-disassembly`, byte_identical=True, map sha256 80c463eea8171ea3f7f851a8b136c16be9bf84622d04b7d726a3554e6a944366 (analysis/round2-disassembly-verification.json). analysis/state.json and maps/current.json are the same map.
- ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).
- "100.00%" is rounding. Unknown bytes: 0x04711 (pair 1 $8701), 0x09bb1 (pair 2 $9BA1), 0x16ba3 (pair 5 $AB93).
- No emulator run in this pass. Execution coverage and observed.json are unchanged.
- Rebuild the map with tools/apply_round2.py, then tools/commit_map.py.
- Toolkit: no new findings; TI-001 and TI-002 stand (toolkit-issues.md).

Per-bank counts changed only here; other banks are as in the round 1 table.

| Bank | code | data | text | unknown |
|---|---|---|---|---|
| PRG 2 | 2992 | 5148 | 51 | 1 |
| PRG 9 | 1558 | 5039 | 1595 | 0 |
| PRG 11 | 5004 | 3187 | 0 | 1 |

### Outcome
P2-P16 applied, several with corrected evidence text. P1 rejected (investigation.md, Round 2). Regions: 839 -> 1158.

### Handoff to commentary: changed regions
analysis/round2-region-changes.json lists every old and new region by file offset. Summary, with CPU addresses:

| Pair | Range | Change |
|---|---|---|
| 0 | $B504-$BFFF | merged 3 -> 1, generic; no palette at $BF91 |
| 1 | $80B3, $896A | labeled StopSfx, IsMusicPlaying |
| 1 | $8A91-$8B92 | 7 -> 4: PeriodTable, generic $8B55, MusicDriverSignature (Text) $8B5B, zeros $8B8E |
| 1 | $9173-$9401, $94EC-$A6F1, $A708-$AFB3, $AFC7-$B11B | 8 -> 294: SfxInstruments, tables and one region per music object |
| 2 | $853D, $92D8, $9711, $A0A7, $A417 | each split into pointer table and records: Spark, Rock, HopRoute, Path, Spawn |
| 3 | $82D1-$82D5 | merged 2 -> 1: BarTiles |
| 4 | $AA99-$B0DF | 2 -> 21: terminal pages (Text), TerminalNoBoxes, TerminalMenuBoxes, TerminalMenuActions (Data) |
| 4 | $B0E0-$B0EB | split: TerminalBoxes, TerminalBoxTiles |
| 5 | $801C-$802B | split: ShapeRendererHi, ShapeHeights |
| 5 | $929D-$9344 | 1 -> 5: TextCursorFrames, TextCursorFrame, TitleFrames2x2, TitleFrames2x4, TitleFrameData |
| 5 | $9515-$A6E0 | merged 2 -> 1: MetaspriteFrames |
| 5 | $AB8B | relabeled FireHandlers |
| 5 | $AB93 | Data -> unknown |
| 5 | $BCD6-$BE23 | split: AreaExitLists, AreaExits |
| 6 | $85ED-$85F4 | merged 2 -> 1: DripHandlers |
| 6 | $8B9B-$9281 | 1 -> 8 briefing texts |
| 6 | $B101-$B150 | 1 -> 6 option texts |
| 6 | $BF91 | relabeled TrexPalette |
| fixed | $C000 | relabeled WaveOffsets |
| fixed | $DF90-$E043 | merged 2 -> 1: RowModulo30 |
| fixed | $E4DE | labeled MainGatePaletteCopy |

Evidence text only: pair 2 $8AB0 and $8B26; pair 5 $AB94, $ABB3, $ABD2, $AC3E.

Notes to change:
1. Pair 5 $AB93: now unknown; describe it as pair 2 $9BA1 is described.
2. $E4DE: the notes say UnusedPalette, the map says MainGatePaletteCopy.
3. R1-002 (terrain $50) is still open for commentary.

## Round 2 - commentary (phase finished; final editorial audit not done)
- Input checkpoint: round2-disassembly. The map, state and ROM are unchanged. Round 1 commentary is preserved in analysis/round-1/commentary.
- All code was displayed with its notes and read back, except that unrolled renderer and upload bodies were skimmed. About 35 comments were corrected. R1-002 is verified and closed.
- Notes 1-3 of the disassembly handoff above are done. Both `verify` (byte identical) and `read` ran on the final source.
- tools/cmt.py now also labels the pair 2 and pair 5 record lists. tools/review_ledger.py states the basis of each credit.
- Details: commentary/progress.md, commentary/uncertainties.md.

### Handoff to redirect
- C2-001 is the only new lead. It is actionable as one short run, answers a question of meaning only, and gives no classification gain.

## Round 2 - redirect (attempt r2-a1, phase finished)
- Input: `round2-disassembly`. No change to maps, state.json, observed.json, input or commentary. Still 262157 / 262160 classified; unknown 0x04711, 0x09bb1, 0x16ba3.
- C2-001 confirmed. The other open questions are closed as dead branches or values, except the roles of $8B55 and $CFFC (R2-004). The split recheck found no wrong boundary.
- Every game step has now been ended at least once, several with held health, written flags or written area entries: scenarios.json. No coverage was traced.
- Toolkit: no new findings.

### Handoff
1. R2-001: evidence text of three regions, `analysis/redirect/r2-a1/proposals.json`. No byte changes kind.
2. R2-002: comment corrections, `analysis/redirect/r2-a1/comment_corrections.txt`.
3. No further investigation round is warranted: no lead can classify a residual byte, and the terminal rejection review is in investigation.md. Items 1 and 2 need one short editing pass before the final audit.

### Running again
Create scratch/r1 and gunzip the snapshots from r2-a1/run there (seq*.snap go to scratch/snaps). Build nav.so and trexplan.so as in round 1. Logs replay with r1-a1/replay.py.

## Round 3 - disassembly (short pass, finished; classification incomplete)

- Input checkpoint: `round2-disassembly`. Output checkpoint: `round3-disassembly`, byte_identical=True, map sha256 98d66a8f8facc6ad973feeadafbd80b81a389617fb8b151cf9bd817319d154e7 (analysis/round3-disassembly-verification.json). analysis/state.json and maps/current.json are the same map.
- ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).
- "100.00%" is rounding. Unknown bytes: 0x04711, 0x09bb1, 0x16ba3. The rejection review in investigation.md stands; no gameplay or new investigation in this pass. Per-bank counts are as in round 2.
- Only the evidence text of 12 regions changed; all other fields of all 1158 regions are equal. Old and new text: analysis/round3-evidence-changes.json.
- R2-001: R2-P1 and R2-P2 applied as written. R2-P3 applied with the vague "only a few steps" replaced by the bound read from $9F55 and $94F0.
- Found by scan (tools/check_evidence.py MAP) and by reading: 0x41f4 (text described only the first 45 of 436 bytes, and named voices 3-0 for 3-1), 0x87ac and 0x14304 (wrong end address), 0x14005 and 0x14010 (text described bytes of the neighbouring region), and the area lists of 0xa42, 0xd9a0, 0xd9c0, 0xdcd8 (cut off by the round 1 builder).
- The checker still prints 0x41f4: its opcode count is for $8211 onward only, on purpose. It also prints 0x3fa1, the $BF91 table entries of areas 4 and 11, which the text of 0x3514 explains.
- Rebuild the map with tools/apply_round3.py, then tools/commit_map.py. Toolkit: no new findings.

### Handoff to commentary
1. R2-002 (comment corrections) is still open.
2. The note at pair 5 $8000 (MetatileAttrTail) says the 20 bytes there are area 3's metatile attributes. The set has 384 entries and they end at pair 4 $BFF4; 11 zero bytes lie between. No reader of the 20 bytes was found.

## Round 3 - commentary (phase finished, final editorial audit recorded)
- Input checkpoint: round3-disassembly. The map, state and ROM are unchanged; 3 bytes stay unknown. Round 2 commentary is preserved in analysis/round-2/commentary.
- R2-002 is applied and closed. 43 misplaced inline comments were moved, about 25 rewritten in place and 8 added.
- The toolkit's `audit` passed on the final source with a byte-identical rebuild (commentary/audit.json). It has no objection to the three Unknown entries, whose ledger summaries say that the kind is not established.
- Read in this pass, carried and scripted credit: commentary/progress.md and the editorial notes in review.json.
- No open lead for another round. R2-004 and D1-005 stay blocked. Toolkit: no new findings.
- Archive fix: the 29 text objects are now hex bytes with a description each, because the archive recipe refuses string literals. The archive precheck restores the source exactly. tools/texts.py prints the texts locally.

## Terminal handoff (coordinator) - justified terminal incomplete
- ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown). Rounded; classification is NOT complete. Unknown: 0x04711, 0x09bb1, 0x16ba3.
- Rounds: 1 (disassembly, commentary, redirect r1-a1), 2 (disassembly, commentary, redirect r2-a1), 3 (evidence-text disassembly, final commentary and audit). Round 3 has no redirect: it answered no new question and left no ready lead.
- The coordinator read the terminal rejection review in investigation.md and accepted it: the evidence does not separate an unused return from a leftover byte.
- Final checkpoint: round3-disassembly. Final source: commentary/source, byte-identical; audit in commentary/audit.json; reading copy commentary/reading-after.asm.
- archive-options.json is written. Read-only precheck: tools/archive_precheck.py. Nothing was archived or published.
- To resume: only new reference evidence (another build, or a related Ocean game with the same driver) would reopen D1-005.

## Round 4 - disassembly (map-only pass, finished)

- Input checkpoint: `round3-disassembly`. Output checkpoint: `round4-disassembly`, byte_identical=True, map sha256 cf3b580191b6362d19866762f322a6479d187350fdd8b2af53475dfecd0d5b0e (analysis/round4-disassembly-verification.json). analysis/state.json and maps/current.json are the same map.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- What that count contains: 262157 bytes are evidence-backed. 3 bytes are generic Data by user-authorized fallback, not proven.
- User authorization: for these residual bytes only, the user allowed a batch exception to structural proof.
- Prior ambiguity, still unresolved: each byte is a lone $60 that could be an unused RTS or a leftover byte. The rejection review in investigation.md stands.
- Before the change, analysis.unknown and an independent complement of the map regions both gave exactly these three ranges. Afterwards both are empty.

| Physical offset, length | File offset | Address | New region |
|---|---|---|---|
| 18193, 1 | 0x04711 | pair 1 $8701 | id 1205 |
| 39857, 1 | 0x09bb1 | pair 2 $9BA1 | id 1206 |
| 93091, 1 | 0x16ba3 | pair 5 $AB93 | id 1207 |

- Each new region is Data, provenance Manual, confidence 0, no label. The evidence text names the fallback, the unknown meaning and the open ambiguity. Confidence 0 means that no evidence is claimed for the kind Data.
- All 1158 earlier regions are equal in every field. The only other change in the map is next_id, 1205 -> 1208.
- Map and store validate; the ROM sha256 is unchanged. tools/apply_round4.py made the change; it refuses to run on any other starting state.
- No gameplay and no further investigation of the bytes. Toolkit: no new findings.

Per-bank counts (all banks, from the round 4 map; only PRG 2, 4 and 11 changed, one byte each from unknown to data):

| Bank | code | data | text | image | unknown |
|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 | 0 |
| PRG 2 | 2992 | 5149 | 51 | 0 | 0 |
| PRG 3 | 41 | 8151 | 0 | 0 | 0 |
| PRG 4 | 7183 | 1009 | 0 | 0 | 0 |
| PRG 5 | 694 | 7498 | 0 | 0 | 0 |
| PRG 6 | 1223 | 6969 | 0 | 0 | 0 |
| PRG 7 | 0 | 8192 | 0 | 0 | 0 |
| PRG 8 | 79 | 8113 | 0 | 0 | 0 |
| PRG 9 | 1558 | 5039 | 1595 | 0 | 0 |
| PRG 10 | 4705 | 3487 | 0 | 0 | 0 |
| PRG 11 | 5004 | 3188 | 0 | 0 | 0 |
| PRG 12 | 5278 | 1147 | 1767 | 0 | 0 |
| PRG 13 | 341 | 7851 | 0 | 0 | 0 |
| PRG 14 | 7839 | 353 | 0 | 0 | 0 |
| PRG 15 | 1563 | 6629 | 0 | 0 | 0 |
| CHR 0-15 | 0 | 0 | 0 | 131072 | 0 |

### Handoff to commentary
1. commentary/ was not touched. Its manifest, source and audit belong to the round 3 map, so they must be moved to `round4-disassembly` and verified and audited again.
2. Affected entries: labels UnknownByteInDriver (pair 1 $8701), UnknownByteAmongEntities (pair 2 $9BA1) and UnknownByteAfterFireHandlers (pair 5 $AB93); ledger entries unknown-004711, unknown-009bb1 and unknown-016ba3; the item in uncertainties.md that says the map keeps them as unknown.
3. Say that the map covers them as generic Data by user-authorized fallback. Do not state a role, and keep the open question (unused RTS or leftover byte).
4. No other region changed, so no other comment needs review because of this pass.

## Round 4 - commentary (phase finished, final editorial audit recorded)
- Input checkpoint: `round4-disassembly`, map sha256 cf3b580191b6362d19866762f322a6479d187350fdd8b2af53475dfecd0d5b0e. The map, state and ROM are unchanged by this phase.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Of these, 262157 bytes are evidence-backed and 3 bytes are generic Data by user-authorized fallback, not proven.
- Fallback bytes: 0x04711, 0x09bb1, 0x16ba3. The user allowed this for these bytes only. Unused RTS or leftover byte is still open, and no role is established.
- The round 3 commentary is kept in analysis/round-3/commentary with checksums and tools-snapshot. The copy was compared with the original before the new baseline was prepared.
- Scope: notes, ledger entries and uncertainties for the three bytes. The final review also led to continuation notes at the start of banks 1, 7 and 9, two named exit constants in the main loop and a reworded heading in bank 13. No other source text changed.
- Ledger: 1161 entries and 857 units, all reviewed. Only the three fallback entries have new text; all other credit is carried from earlier rounds. What was read in this pass is listed in commentary/progress.md.
- Checks on the final source: build and local comparison identical; all six gap counters zero; toolkit `verify` byte-identical; strict `audit` passed (commentary/audit.json holds the source hashes). The reading copy was refreshed.
- archive-options.json: `game` and `documents` unchanged; the five round 3 copies are omitted, as for rounds 1 and 2. The key `fallback_classification` records the fallback. The archive script ignores that key, so the record reaches the archive through investigation.md, this file and commentary/uncertainties.md.
- tools/archive_precheck.py (read-only): editorial status complete, no unselected document, exact and byte-identical restore. Nothing was archived or published.
- Remaining uncertainties: commentary/uncertainties.md. Toolkit: no new findings.

### Handoff
1. No commentary work is left and no lead is ready. R2-004 and D1-005 stay blocked.
2. Only new evidence, such as another build or a related game with the same driver, should replace the fallback.
3. If source/ is edited again, rerun the chain in commentary/progress.md through the audit and the precheck.

## Terminal handoff (coordinator) - round 4, every byte classified, 3 bytes by fallback
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- 262157 bytes are evidence-backed. 3 bytes (0x04711, 0x09bb1, 0x16ba3; one byte each) are generic Data by user-authorized fallback. They are not proven, so this is not a fully evidence-backed classification of the ROM.
- Round 4 has no redirect phase: the user ruled out further open-ended research on these bytes, no lead is ready, and the accepted rejection review in investigation.md still stands as the evidence assessment.
- The coordinator checked the round 4 map against round 3 (only the three regions were added), the empty complement, the audit's source hashes, the rebuild and the archive precheck.
- Final checkpoint: round4-disassembly. Final source: commentary/source, byte-identical; audit in commentary/audit.json; reading copy commentary/reading-after.asm; fallback record in archive-options.json.
- Ready for archive. Nothing was archived, published or deleted, and the toolkit was not modified.
