# Round 1 — redirect handoff (attempt r01-a)

Status: **ready leads for disassembly** — every one of the 4,414 unknown bytes now has
an evidence-linked disposition (`analysis/redirect/r01-a/proposals.tsv`). Redirect changed
only research and lead records. The map, state, source, ROM and binary are unchanged.

- Input checkpoint: commentary-002 (byte-identical; map sha256 0b578226..., same map as pass-001);
  96.63% classified (126,674 / 131,088), 4,414 unknown in 83 ranges
  (`analysis/redirect/r01-a/unknown-complement-start.txt`).
- Proposed: 4,414 bytes = 185 code + 7 weaker code + 4,222 data (of which ~200 bytes rest
  on neighbour/format evidence only; see "Weaker items"). Accepted: none yet (disassembly decides).
- Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).

## Scope and method
I started from leads L-008..L-017 and the commentary unknown notes. Instead of treating each
32-byte window separately, I modelled the data structures read by already-classified
consumers. Each model is a short read-only script in `analysis/redirect/r01-a/` (see its
README). Each walk gets an exact extent check that does not depend on the walk itself:
the structure ends exactly where an unrelated, already-known structure begins.

| Lead | Bytes | Structure (consumer) | Independent closure |
|---|---|---|---|
| L-019 | 928 | Bank 2 column hi/lo lists and 2*rows-byte strips. Bank 4 attribute data, 3 bytes per column (LoadLevel_Scrolling, DrawLevelColumns, StreamColumn). | List length (stopX+2)/16+16 matches the lo-hi gap for all 4 levels. Strips end at $B979, next to CHR block 1 at $B97A. Attributes chain L2->L3->L1->L5 and end at $B092, next to CHR block 5 at $B093. |
| L-020 | 768 | Bank 3 songs, patterns ($62 call / $63 return / $64 goto), instruments, envelopes and sfx streams (MusicChannelTick, SfxChannelTick). | No bad command. Data ends at $9D26, next to CHR block 7. Nothing enters code $95DC-$9753. |
| L-011 | 704 | Bank 5 BG-object frame/hitbox tables (4 x 163 entries; the gaps between table bases are equal), frame records, tiles and animation lists (StepBgObject). | The 163-entry adjacency holds 3 times. Animation frame ids max 162 < 163. |
| L-022 | 559 | Bank 5 sprite-piece bitmaps and tile lists, and sprite attribute tables ($2D)=$BA27+id*$100 (ComposeActorFrame, BuildSpriteListFromMap). | Frame tables are bounded by adjacency (145 / 248 entries). Id 5's last attribute read is $BFBC, before the stale copy at $BFC9. |
| L-021 | 557 | Bank 5 screen pieces (DrawScreenRect tables, 28 pieces). Bank 6 attribute/tile rows (CopyXToPpu callers). | Pieces tile $8000-$87AC end-to-start, up to code $87AD. Bank 6 spans $84A4-$8613 are contiguous. |
| L-023 | 320 | Bank 6 actor state graph (201 states, 148 animation lists from 47 roots). | Coverage ends at $BE92, next to LevelMusicTable $BE93. |
| L-012 | 224 | CHR streams of all 16 VramBlockTable descriptors (UploadVramBlock RLE/raw). | Streams tile end-to-start. Block 0 ends at the bank end $BFFF. |
| L-016 | 85 | Stale copies of fixed $D101-$D137 at the bank 5/6 tails (byte-identical; bank 6 head already data). | — |
| L-014 | 43 | Bank 4 step lists bounded by their own 0,lo,hi loop-back. Two generic bytes. | Immediate loader pairs found for every list. |
| L-009 | 41 | NmiBank4Hook tile writer: code at the 6 split-table targets. | Table entries are all 7-byte group boundaries. The tail ends next to the table. |
| L-010 | 41 | DisableNmi $C156 and deactivate-all-actors $D0DA: code (static, unreferenced). | Complete routine contracts between known routines. |
| L-013 | 40 | ScriptStepD $815C: code (static, unreferenced). | Same pattern as A/B/C using the next counter ($06A9) and pointer ($50). |
| L-015 | 38 | Two unlisted level-2 handlers $86F8/$870B: code (static, unreferenced). | Handler shape plus StopBgObject / Lvl2_FinalPairUpdate calls. |
| L-018 | 32 | Bank 0 sprite tiles. LoadSpriteTiles maps bank = piece id >> 2. | Piece id 3 uses tiles $26/$27, which map exactly to $B260-$B27F. Id 5 tiles end at $995F, next to CHR block 8. |
| L-008 | 25+7 | Sound command $64 goto handler, plus a 7-byte fall-in prefix to AdvanceSeqPtr. | 5-entry table bounded by the dispatcher code. |
| L-024 | 2 | $FFF8-$FFF9 filler between PrgBankSelectTable and the vectors. | — |

Exact per-range rows (bank, CPU range, file offsets, length, kind, lead, note):
`analysis/redirect/r01-a/proposals.tsv`. Lead records with recipes: `analysis/leads.json`.

## Weaker items (disassembly may keep unknown)
- Bank 3 $848B-$8491 (7 B): a straight-line prefix whose fall-through reaches the observed
  AdvanceSeqPtr. Nothing references it, and its `ldx Tmp04` indexing is unusual.
- Bank 5 $B669-$B688 and $B6C9-$B6E8 (64 B): tile-list and bitmap bytes sitting between
  walked pieces. No walked frame references them.
- Bank 6 $B7C2-$B7E1 and $B962-$B981 (64 B): lists in the 3-byte [frame, dX, dY] format with
  $FF terminators ($B781-$B7F3, $B925-$B983). No walked state references them. Some state
  roots are probably missed: the root scan only covers bank-4 push+`jsr $D8CB` patterns and
  fixed-bank `lda #/sta $15/$16` pairs.
- $FFF8-$FFF9 (2 B), $83D7 (1 B), $8F87-$8F88 (2 B): pattern/position-only generic data.
- The unreferenced routines (L-010, L-013, L-015, the L-008 prefix) are Static by routine
  contract. Their reachability is unresolved; do not mark them Observed.

## Other findings
- **Level 4 (L-005 resolved, verified):** LevelDescPtr entry 4 = $0000. Level-event,
  map-record and item pointers for entry 4 are not valid bank addresses either. Level index
  4 has no level data, so the black screen is expected. Checklist updated: level 4 is
  unavailable (unused slot).
- **Sprite tile banks:** the OAM source byte is the sprite piece id. Piece ids 0-3 use
  bank 0 pages; ids 4-5 use bank 1 $8000-$9FFF. So bank 0 and bank 1 $8000-$995F are
  sprite tile graphics.
- **Item 2x2 tile records** are read after MapBank6, so they live in bank 6 ($825F-$8390),
  not bank 5.
- **Svc_SpawnActor** is at $D8CB. There are 48 bank-4 call sites, and 42 distinct state
  roots come from their pushed immediates.
- Animation-list roots for BG objects: LoadLevel descriptors plus 25 bank-4
  Svc_CreateBgObject immediates (bg_walk.py).

## Runtime (artificial, bounded)
Scenario R01A-S1 (`analysis/redirect/r01-a/scripts/boss_warps.py`, recorded in
analysis/scenarios.json). These are checkpoint warps through the ordinary level-start path:
options snapshot, then $0681=[L,sub,0], then pc=$D581.
- Level 3 started at restart X $0A00 and level 5 at $0200. Both rendered and Dirk could be
  controlled (frames/L3_s0A_b.png, L5_s02_b.png).
- New executed opcode addresses compared with round 1: 852 in L3 and 285 in L5
  (`new_coverage.json`). All of them are inside regions already classified Code/Static,
  so disassembly may upgrade their provenance to Observed (artificial scenario).
- No instruction was fetched from any unknown or data byte, which is consistent with the
  proposals.
- The level-5 boss and NmiBank4Hook were not reached, so L-009 stays static-only.
- The level 2, sublevel 3 run was stopped at the background time limit and has no result.
  Data-read evidence is still unavailable (TK-005); the walks above are static.

## Commentary follow-up for the next round
Label the new data structures: CHR stream blocks, column lists/strips/attributes, music
patterns, screen pieces, BgFrame/BgHitbox tables, SpriteAttrTables, actor states/animations.
Re-review the 83 unknown notes after disassembly reclassifies them.

## Deferred / rejected avenues
- L-006 two-player mode: deferred, low prospect. No unknown bytes depend on it, and its
  code is already classified.
- Exact semantics of the music commands and of the actor state masks are outside the
  code-vs-data question. They are commentary items.
- Per-piece owner search for the 128 weaker bytes: diminishing prospect. It would need a
  complete root set for the actor state graph (bank-4 code that writes +$09 directly or
  uses table-driven state pointers). That is not needed for generic-data classification.

## Next step
Run one disassembly pass applying L-008..L-016 and L-018..L-024 (recipes in leads.json,
ranges in proposals.tsv), then a new checkpoint, then commentary and a redirect review.
No further redirect investigation is needed before that pass.
