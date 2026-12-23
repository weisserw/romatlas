# Disassembly progress

## Round 1 disassembly pass
ROM classification: 100.00% (524292 / 524304 bytes classified; 12 bytes unknown).

The figure rounds to 100.00%, but 12 bytes remain unknown, so the ROM is not complete.
Classification is structural; execution coverage and commentary are separate.

- Totals: code 20091, data 237446, padding 4611, CHR image 262144; the 16-byte header is in data. 824 regions.
- Unknown: `$BFFC-$BFFF` bank 27 (`00 80 7C 3B`), `$BFFC-$BFFF` bank 29 (`00 C0 FC 37`), `$FFBC-$FFBF` bank 31 (`80 FF 40 00`). No consumer found; simple sums and CRC-16 did not match.
- Verified checkpoint: `maps/pass-002.json`, `generated/pass-002`, `analysis/pass-002-verification.json`, byte_identical true. pass-001 also verified, but is superseded: it labelled those 12 bytes and described the DPCM area wrongly.
- Execution coverage: 6020 of 9853 instructions observed in traced scenes; all 6020 opcode addresses are static instruction starts. 281 of 605 code regions are Observed, the rest Static. Observed by bank: 0: 1587/2535, 28: 28/614, 29: 22/310, 30: 2236/3494, 31: 2147/2900. The sound driver is almost entirely static.

| PRG bank | code | data | padding | unknown |
|---|---|---|---|---|
| 0 | 4889 | 3127 | 176 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8157 | 35 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8099 | 93 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 0 | 8030 | 162 | 0 |
| 14 | 0 | 8192 | 0 | 0 |
| 15 | 0 | 8192 | 0 | 0 |
| 16 | 0 | 8192 | 0 | 0 |
| 17 | 0 | 8192 | 0 | 0 |
| 18 | 0 | 8192 | 0 | 0 |
| 19 | 0 | 8192 | 0 | 0 |
| 20 | 0 | 8192 | 0 | 0 |
| 21 | 0 | 8192 | 0 | 0 |
| 22 | 0 | 7336 | 856 | 0 |
| 23 | 0 | 8192 | 0 | 0 |
| 24 | 0 | 8192 | 0 | 0 |
| 25 | 0 | 8192 | 0 | 0 |
| 26 | 0 | 8192 | 0 | 0 |
| 27 | 0 | 6212 | 1976 | 4 |
| 28 | 1357 | 6786 | 49 | 0 |
| 29 | 680 | 6356 | 1152 | 4 |
| 30 | 7128 | 1064 | 0 | 0 |
| 31 | 6037 | 2039 | 112 | 4 |

CHR ROM (262144 bytes, 32 banks of 8 KiB) is one Image region with 0 unknown.

### Broad data labels
Structural role known, internal records not decoded:
- VmBytecode 31179: the game's own bytecode, not 6502. Linear sweep: 10557 instructions, 12 desynchronisations not resolved.
- CompressedText 35934: read by the text unpackers; that the whole range is text is an inference.
- GfxPack_* 75495: starts from room-record pointers, except the first; each end is the next pointer.
- SpriteAnimationData 38980; MusicData 11338; Room_* 33551 (header known, end taken as next header); GameObjects 4516.
- Weakest: PackParameters 292 (address used by bytecode only) and DeltaWaveform_FD71 507 (form only, no descriptor).

### Tools
`analysis/tools/`: build_map.py (whole map), codewalk.py (static closure), covcheck.py (trace check), vmsweep.py, play.py, goto.sh, script_jump.py, script_play.py. Scratch snapshots are rebuilt with play.py and gate.py.

## Coordinator log
- Round 1, phase 1 (disassembly): started from empty state (no prior checkpoint, no leads). Mapper 4 (MMC3), 256 KiB PRG + 256 KiB CHR.
- Round 1, phase 1 done. Output checkpoint pass-002 (map 2a1a731b..., byte-identical, counts recomputed by coordinator). ROM classification: 100.00% (524292 / 524304 bytes classified; 12 bytes unknown). Handoff: analysis/handoffs/round-1-disassembly.md.
- Round 1, phase 2 (commentary): started from pass-002; commentary/ not yet prepared.
- Round 1, phase 2 done. Map unchanged from pass-002; commentary byte-identical (game.asm 8e08ad3c...), 827/827 regions and 938/938 units reviewed; coordinator re-verified and sampled. Handoff: analysis/handoffs/round-1-commentary.md.
- Round 1, phase 3 (redirect): started; attempt directory analysis/redirect/r1-a1/.

## Round 1 redirect pass
ROM classification is unchanged at 100.00% (524292 / 524304 bytes classified; 12 bytes unknown). Proposed: all 12 as Data, Static.

- Proposal: `analysis/redirect/r1-a1/proposed-regions.json`, 717 regions replacing 127 (201930 bytes). `propose.py` checks that they do not overlap, touch no code and cover the replaced regions exactly.
- 1666 bytes of game data stay as RoomTable: non-code between decoded parts, exact role not decoded.
- Residual ledger (complete unknown complement of pass-002):

| Physical | CPU | Bytes | Neighbours | Disposition |
|---|---|---|---|---|
| 0x3800C-0x3800F | bank 27 $BFFC | 00 80 7C 3B | fill / bank 28 | propose Data (L1) |
| 0x3C00C-0x3C00F | bank 29 $BFFC | 00 C0 FC 37 | fill / bank 30 | propose Data (L1) |
| 0x3FFCC-0x3FFCF | bank 31 $FFBC | 80 FF 40 00 | fill / $FFC0 | propose Data (L1) |

- Execution coverage now 6745 of 9853; sound banks 361/614 and 221/310.
- Ready leads: L1, L2, L7, L8, L9, L10, L11. Handoff: analysis/handoffs/round-1-redirect.md.
- Round 1, phase 3 done (redirect r1-a1): proposals for all 12 unknown bytes (origin/length segment headers; coordinator checked the lengths against ROM ends) plus 717 replacement data regions. Ready leads L1 L2 L7 L8 L9 L10 L11. Handoff: analysis/handoffs/round-1-redirect.md.
- Round 2, phase 1 (disassembly): started from pass-002 to review and apply the r1-a1 batch.

## Round 2 disassembly pass
ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Classification is structural. It does not mean every meaning or natural reachability is known.

- Totals: code 20091, data 237458, padding 4611, CHR image 262144. 1449 regions (was 824).
- Checkpoint pass-003: `maps/pass-003.json`, `generated/pass-003`, `analysis/pass-003-verification.json`; byte_identical true.
- Applied with `analysis/tools/apply_r2.py`, which asserts each claim: 568 proposed regions taken as they were, 183 regions added or refined, 126 old regions replaced. All code spans are unchanged.
- Execution coverage 6745 of 9853 instructions (round 1 traces, no new coverage). 322 code regions are Observed, up from 281; none lost that status.

| PRG bank | code | data | padding | unknown |
|---|---|---|---|---|
| 0 | 4889 | 3127 | 176 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8157 | 35 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8099 | 93 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 0 | 8030 | 162 | 0 |
| 14 | 0 | 8192 | 0 | 0 |
| 15 | 0 | 8192 | 0 | 0 |
| 16 | 0 | 8192 | 0 | 0 |
| 17 | 0 | 8192 | 0 | 0 |
| 18 | 0 | 8192 | 0 | 0 |
| 19 | 0 | 8192 | 0 | 0 |
| 20 | 0 | 8192 | 0 | 0 |
| 21 | 0 | 8192 | 0 | 0 |
| 22 | 0 | 7336 | 856 | 0 |
| 23 | 0 | 8192 | 0 | 0 |
| 24 | 0 | 8192 | 0 | 0 |
| 25 | 0 | 8192 | 0 | 0 |
| 26 | 0 | 8192 | 0 | 0 |
| 27 | 0 | 6216 | 1976 | 0 |
| 28 | 1357 | 6786 | 49 | 0 |
| 29 | 680 | 6360 | 1152 | 0 |
| 30 | 7128 | 1064 | 0 | 0 |
| 31 | 6037 | 2043 | 112 | 0 |

CHR ROM: 262144 bytes, one Image region, 0 unknown.

### Weak or broad labels
- Role unknown: UnresolvedBytes_3B098 (13), UnresolvedRecords_3CA1E (48), UnresolvedFF_3CA4E (16), UnresolvedBytes_1226C (2), UnusedMusicBytes_* (13 in four places).
- Form only: SegmentHeaderForm_3FFBC (4), ScriptForm_0F9ED (9), DeltaWaveform_FD71 (507), Actor_0E811 and Actor_0FAB4 (12 each, no reference).
- Broad: PasswordTables, WindowTiles_096DC, WindowTiles_09372, ActorDefinitions_098F3 and _09E5B, Messages (one region, 1105 records), GfxPack_*.
- Read but not understood: CellRecords_0EA55, RoomWords_102D0, IndexedBytes_*.

No ready lead remains. L5 (sound coverage) is partly resolved; L6 (19 routines without a caller) is deferred. Handoff: analysis/handoffs/round-2-disassembly.md. Toolkit issues: analysis/toolkit-issues.md.
- Round 2, phase 1 done. Output checkpoint pass-003, byte-identical. ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown); coordinator recomputed. No ready leads. Handoff: analysis/handoffs/round-2-disassembly.md.
- Round 2, phase 2 (commentary): started; must archive prior commentary to analysis/round-1/ and carry it onto pass-003.
- Round 2, phase 2 done. pass-003 map; commentary byte-identical (game.asm c71453f2...), audit passed, 1449/1449 regions and 2496/2496 units reviewed; coordinator re-verified and sampled. Handoff: analysis/handoffs/round-2-commentary.md.
- Round 2, phase 3 (redirect): started; attempt directory analysis/redirect/r2-a1/.

## Round 2 redirect pass
ROM classification is unchanged at 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). The unknown complement is empty.

- No change of kind, bound or byte is proposed. Two optional map text updates: L12 (evidence of the Messages region) and L13 (19 regions to Observed).
- Commentary needs corrections, mainly the messages at $665B-$6696. List: analysis/handoffs/round-2-redirect.md.
- Both suspected sprite bugs were run and confirmed in artificial states.
- Execution coverage: 7409 of 9853 instructions.
- Release year, genre and features were checked against sources in gameplay.md.
- Round 2, phase 3 done (redirect r2-a1): no kind/bound changes; L12 (Messages evidence text) and L13 (19 code regions Static->Observed) ready; commentary corrections listed. Handoff: analysis/handoffs/round-2-redirect.md.
- Round 3, phase 1 (disassembly): started from pass-003 to apply L12 and L13.

## Round 3 disassembly pass
ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Classification is structural. It does not mean every meaning or natural reachability is known.

- Input pass-003, output checkpoint pass-004: `maps/pass-004.json`, `generated/pass-004`, `analysis/pass-004-verification.json`; byte_identical true. Offsets, lengths, kinds, labels and views of all 1449 regions are identical to pass-003.
- L12 applied: evidence text of Messages. L13 applied: 19 regions, 464 bytes, Static to Observed. 8 more regions (222 bytes) also became Observed from this pass's replays. 12 other code regions have new fetch counts in their evidence.
- 349 code regions are Observed, up from 322. Execution coverage 7501 of 9853 instructions; by bank: 0: 2119/2535, 28: 361/614, 29: 221/310, 30: 2462/3494, 31: 2338/2900.
- Scripts: `analysis/tools/check_r3.py`, `ctx_r3.py`, `messages_r3.py`, `apply_r3.py`. Results: `analysis/disassembly/r3/`.

| PRG bank | code | data | padding | unknown |
|---|---|---|---|---|
| 0 | 4889 | 3127 | 176 | 0 |
| 1 | 0 | 8192 | 0 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8157 | 35 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8099 | 93 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 0 | 8030 | 162 | 0 |
| 14 | 0 | 8192 | 0 | 0 |
| 15 | 0 | 8192 | 0 | 0 |
| 16 | 0 | 8192 | 0 | 0 |
| 17 | 0 | 8192 | 0 | 0 |
| 18 | 0 | 8192 | 0 | 0 |
| 19 | 0 | 8192 | 0 | 0 |
| 20 | 0 | 8192 | 0 | 0 |
| 21 | 0 | 8192 | 0 | 0 |
| 22 | 0 | 7336 | 856 | 0 |
| 23 | 0 | 8192 | 0 | 0 |
| 24 | 0 | 8192 | 0 | 0 |
| 25 | 0 | 8192 | 0 | 0 |
| 26 | 0 | 8192 | 0 | 0 |
| 27 | 0 | 6216 | 1976 | 0 |
| 28 | 1357 | 6786 | 49 | 0 |
| 29 | 680 | 6360 | 1152 | 0 |
| 30 | 7128 | 1064 | 0 | 0 |
| 31 | 6037 | 2043 | 112 | 0 |

CHR ROM: 262144 bytes, one Image region, 0 unknown. The 16-byte header is Data.

No ready lead remains. L6 stays deferred. Toolkit issues: analysis/toolkit-issues.md (no new issue). Handoff: analysis/handoffs/round-3-disassembly.md.
- Round 3, phase 1 done. Output checkpoint pass-004, byte-identical; kinds/bounds equal pass-003 (coordinator compared). ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). No ready leads. Handoff: analysis/handoffs/round-3-disassembly.md.
- Round 3, phase 2 (commentary, final acceptance): started; prior commentary goes to analysis/round-2/.
- Round 3, phase 2 done. Commentary on pass-004 byte-identical (game.asm 036595f7...), final audit passed, 1449/1449 regions and 2607/2607 units reviewed; coordinator re-ran verify, audit, and map and state validation.
- TERMINAL: whole-ROM classification complete. ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown). Round 3 redirect not run, reason in analysis/handoffs/final.md. archive-options.json written and dry-checked; no archive was made.
