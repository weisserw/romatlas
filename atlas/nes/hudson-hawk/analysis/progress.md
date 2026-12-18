# Disassembly progress

## Current state (round 4)
Game: Hudson Hawk (NES, USA; ROM copyright 1991, US release February 1992).

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Map: [pass-003](../maps/pass-003.json), SHA-256 13499eda..., 1,612 regions, 1,236 labelled. Rebuild byte-identical.
- Commentary: finished on pass-003, final audit passed. See [commentary/progress.md](../commentary/progress.md).
- Leads: LEAD-001 to LEAD-010 are all closed. No structural question is open.
- Not done: a natural walkthrough (SCN-13). It would add route order only.
- Toolkit issues: TI-001 to TI-003, none blocking. See [toolkit-issues.md](toolkit-issues.md).

The sections after the coordinator log are history, oldest first. Their counts and statuses are those of their own round.

## Coordinator log
- Round 1 / phase disassembly: started 2026-12-17T11:00:04Z; input checkpoint: none (fresh workspace). Output: maps/pass-001.json (map sha 4529a2f2…), byte-identical; 100.00% (262160/262160, 0 unknown), coverage independently recomputed by coordinator.
- Round 1 / phase commentary: started; input checkpoint pass-001. Resumed once by coordinator (operand bases, branch names, 8 unread regions). Output: commentary/source byte-identical (commentary/verification.json), 1585/1585 regions reviewed; gate accepted.
- Round 1 / phase redirect: started; input maps/pass-001.json + commentary/source. Output: analysis/redirect/r1-a1/; no map change; LEAD-004, LEAD-007 ready; rejection review in investigation.md inspected by coordinator, premises sound (claims of unreachability are to be worded as 'no path in decoded code').
- Round 2 / phase disassembly: started; input maps/pass-001.json + PROP-R1-01 (LEAD-004). Output: maps/pass-002.json (afad1671…), 1612 regions, byte-identical, 100.00% (262160/262160, 0 unknown), coverage recomputed by coordinator.
- Round 2 / phase commentary: started; input maps/pass-002.json, LEAD-007, LEAD-008, analysis/disassembly/r2/changed-ranges.json. Output: commentary audit passed (commentary/audit.json; 1612 regions, 1375 units), byte-identical; round 1 commentary preserved in analysis/round-1/. Gate accepted.
- Round 2 / phase redirect: started; terminal check. Output: analysis/redirect/r2-a1/; LEAD-009 ready (3 wrong, 6 imprecise comments); MoveWithGravity bug confirmed; no structural question left.
- Round 3 / phase disassembly: carried forward, no pass needed (no structural lead; pass-002 unchanged, 100.00%, 0 unknown).
- Round 3 / phase commentary: started; input pass-002, LEAD-009. LEAD-009 applied and audit passed, but neighborhood checks found 7+ further comment errors, so coordinator continued the phase with a full second reading of banks 4-7 code. Output: 23 wrong + 16 imprecise comments fixed, audit passed, byte-identical; no range left. LEAD-010 ready.
- Round 4 / phase disassembly: started; labels-only map sync from reviewed source (LEAD-010 widened by coordinator: 96 of 564 map labels absent from source, 1048 regions unlabeled). Output: maps/pass-003.json (13499eda…), 1612 regions, byte-identical, 100.00% (262160/262160, 0 unknown); coordinator confirmed only label/evidence fields differ from pass-002.
- Round 4 / phase commentary: started; rebase baseline onto pass-003, final audit. Output: commentary.py audit passed (1612 regions, 1375 units), byte-identical; rounds 2-3 commentary preserved in analysis/round-2/. Gate accepted.
- Round 4 / phase redirect: no new pass. No ready or open lead, no unknown byte; only labels, evidence text and comments changed since the round 1 rejection review and round 2 redirect, so their premises stand and are reused.
- TERMINAL HANDOFF: whole-ROM classification complete. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). Checkpoint pass-003, map sha 13499eda...; audit and store validation rerun by coordinator. archive-options.json written and checked against the archive.py selection rules; archive itself not executed.
- Known limits at handoff: no natural playthrough (SCN-13 deferred; later states used RAM edits); bank-tail fill role and uncalled code are static inferences (INV-01 to INV-08); reads of banks 0-3 data were single-reader.

## Round 1 disassembly
Status: pass finished; every byte has a structural classification. Commentary followed and is finished.
Game: Hudson Hawk (NES, USA; copyright 1991, US release February 1992), MMC1, 128 KiB PRG + 128 KiB CHR.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

| Physical 8 KiB bank (16 KiB bank) | Code | Data | Text | Padding | Unknown |
|---|---|---|---|---|---|
| header | 0 | 16 | 0 | 0 | 0 |
| 0, 2, 4, 6 (low halves of level banks 0-3), each | 0 | 8162 | 16 | 14 | 0 |
| 1, 3, 5, 7 (high halves of 0-3), each | 181 | 7687 | 48 | 276 | 0 |
| 8 (4 low) | 988 | 5564 | 1626 | 14 | 0 |
| 9 (4 high) | 181 | 7687 | 48 | 276 | 0 |
| 10 (5 low) | 1542 | 6578 | 67 | 5 | 0 |
| 11 (5 high) | 185 | 7683 | 48 | 276 | 0 |
| 12 (6 low) | 7184 | 976 | 16 | 16 | 0 |
| 13 (6 high) | 4416 | 3278 | 222 | 276 | 0 |
| 14 (7 low) | 6549 | 1627 | 16 | 0 | 0 |
| 15 (7 high) | 7522 | 346 | 48 | 276 | 0 |
| CHR (32 x 4 KiB, kind Image) | 0 | 131072 image bytes | 0 | 0 | 0 |

- Map: 1585 regions, 521 labelled; every region has an evidence note.
- Execution coverage (separate metric): 8,025 of 13,391 statically traced instructions were fetched in
  scenarios. Every observed instruction start matches a static one. Most scenarios use RAM edits, so
  Observed does not imply natural reachability.
- 16,484 of the data bytes are unused bank-tail fill (INV-01). That is an inference from residue patterns
  and missing references, not from a reader. See investigation.md INV-01 to INV-08 for all such decisions.
- Baseline: maps/baseline.json, byte-identical. Intermediate checkpoint: pass-001-provisional, byte-identical.

### Milestones
All 33 gameplay rooms, three level ends, ending text, pause, game over, continue, name entry, title cheat.
Recipes: analysis/scenarios.json. Level ends used RAM edits; no level was completed by ordinary play.

### Handoff
- Leads consumed: none existed. Produced: LEAD-001 to LEAD-003 (all low priority, 0 bytes expected). All since closed.
- Commentary: start with the bank 7 engine, then bank 6 object routines. 1,064 regions still lack labels (376 since round 4),
  mostly subroutines and small tables. Existing labels are working names; TileActions* and PlayerMove*
  names come from their dispatch conditions and deserve a check.
- Deferred: natural walkthrough, individual enemy behavior.
- Toolkit issues: TI-001 confirmed bug, TI-002 suspected bug, TI-003 missing feature; none blocking.
  See [toolkit-issues.md](toolkit-issues.md).

## Round 1 commentary
Status: pass finished. All classified source has names and comments; details and exact limits in
[commentary/progress.md](../commentary/progress.md).
- Input: pass-001 (map unchanged by this phase). Rebuilt source: byte-identical.
- Review credit: 1,585 of 1,585 regions after the resumed pass, which also corrected 42 operand bases, 16 table
  words and 55 label names. The final editorial audit passed in round 2.
- Leads consumed: LEAD-003. Produced: LEAD-004 to LEAD-006, all low priority with no classification gain.
  All since closed.
- Toolkit issues: none new.

## Round 1 redirect
Status: pass finished; its findings were applied in round 2. Details: [investigation.md](investigation.md),
section "Round 1 - redirect".
- Input: pass-001. Map, source and state unchanged. Classification stays 262,160 / 262,160 bytes, 0 unknown.
- Every INV decision holds. Bank 3's tail now has direct shared evidence with banks 1, 2, 5 and 6.
- Leads handed over, both since applied: LEAD-004 (PROP-R1-01, 23 region splits, 0 bytes change kind) and LEAD-007 (nine comment corrections, two of them
  for comments that are wrong). Both are in analysis/redirect/r1-a1/proposal.json.
- Resolved: LEAD-001, LEAD-002, LEAD-005, LEAD-006.
- New scenarios: SCN-15 (all 103 live exits), SCN-16 (contact bugs). SCN-14 is now unavailable: the route does not exist.
- After those two leads, no actionable question is left; the rejection review is in investigation.md.
- Toolkit issues: none new.

## Round 2 disassembly
Status: pass finished; LEAD-004 applied. Commentary followed and is finished.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint pass-002: [map](../maps/pass-002.json), [verification](pass-002-verification.json). Byte-identical rebuild, map SHA-256 afad1671...
  state.json, current.json and pass-002.json are equal.
- Coverage recomputed from the map: 1,612 regions cover 0 to 262,160 with no gap or overlap. No byte changed kind, so the per-bank table of
  round 1 still applies: 29,291 code, 97,151 data, 2,347 text, 2,299 padding, 131,072 image, 0 unknown.
- 23 regions split into 50 parts (27 new regions, 1,040 bytes). 564 regions are labelled; all have evidence.
- 53 other regions changed in evidence text only. 35 of those texts were wrong about callers or reachability.
- For the commentary rebase: [changed-ranges.json](disassembly/r2/changed-ranges.json) lists both groups. Then apply LEAD-007 and LEAD-008.
- Gameplay: not replayed, and execution coverage is unchanged. SCN-13 (natural walkthrough) stays deferred: it would add route order only, and no
  cheap new shortcut exists. SCN-14 stays unavailable.
- Toolkit issues: none new. The report still has TI-001 (confirmed bug), TI-002 (suspected bug) and TI-003 (missing feature); none blocking.
  See [toolkit-issues.md](toolkit-issues.md).

## Round 2 commentary
Status: pass finished; final editorial audit passed. Details: [commentary/progress.md](../commentary/progress.md) and
[editorial-audit.md](../commentary/editorial-audit.md).
- Input: pass-002. Map and state unchanged. Classification stays 262,160 / 262,160 bytes, 0 unknown.
- Rebuilt source: byte-identical. All 1,612 regions and 1,375 units are reviewed.
- Leads consumed: LEAD-007 and LEAD-008, both resolved. Produced: none.
- Reading the comments against the code also found errors outside those leads; they are corrected.
- One more probable mistake in the original was found, read from the code only: the falling-speed limit in
  MoveWithGravity has no effect. See [uncertainties.md](../commentary/uncertainties.md).
- The round 1 commentary is kept in analysis/round-1/commentary/.
- Toolkit issues: none new.

## Round 2 redirect
Status: pass finished; its one lead was resolved in round 3 commentary. Details: [investigation.md](investigation.md), section "Round 2 - redirect".
- Input: pass-002. Map, source and state unchanged. Classification stays 262,160 / 262,160 bytes, 0 unknown.
- A second reader compared 140 sampled routines with their comments: none wrong, six imprecise. Three wrong comments were found next to them.
- Both suspected bugs were confirmed in the emulator (falling-speed limit, hover soldier frames).
- Produced: LEAD-009 (comment corrections only, no map change), since resolved. All earlier leads stay resolved.
- New scenario: SCN-17. Toolkit issues: none new.

## Round 3 commentary
Status: correction pass finished; audit passed. Details: [commentary/progress.md](../commentary/progress.md) and
[editorial-audit.md](../commentary/editorial-audit.md).
- Input: pass-002 and LEAD-009. Map and state unchanged. Classification stays 262,160 / 262,160 bytes, 0 unknown.
- Rebuilt source: byte-identical. All 1,612 regions and 1,375 units keep their review.
- Leads consumed: LEAD-009, resolved. Produced: none. No lead is open.
- Six further comment errors near the corrected routines were fixed. Comments outside the second reader's sample and this
  neighborhood had one reading only. The full second reading below has since covered banks 4 to 7.
- Toolkit issues: none new.

## Round 3 commentary, full second reading
Status: pass finished; audit passed. Details: [commentary/progress.md](../commentary/progress.md) and
[editorial-audit.md](../commentary/editorial-audit.md).
- Input: pass-002. Map and state unchanged. Classification stays 262,160 / 262,160 bytes, 0 unknown.
- All code in banks 4 to 7 was compared with its comments: 13,643 instructions, no range left.
- Corrected: 23 wrong and 16 imprecise comments or names. Most were in bank 7.
- Rebuilt source: byte-identical. All 1,612 regions and 1,375 units keep their review.
- Leads consumed: none. Produced: LEAD-010 (low priority), two map labels that name the wrong palettes. Resolved in round 4.
- Toolkit issues: none new.

## Round 4 disassembly
Status: pass finished; labels and evidence text only. LEAD-010 applied.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Checkpoint pass-003: [map](../maps/pass-003.json), [verification](pass-003-verification.json). Byte-identical rebuild, map SHA-256 13499eda...
  state.json, current.json and pass-003.json are equal.
- Map labels now equal the global label that commentary/source defines at the region's start: 467 were already right, 97 renamed,
  672 added, none removed. 1,236 of 1,612 regions are labelled.
- 376 regions stay unlabelled because the source has no global label at their start: 331 continue a routine, 31 are padding,
  14 are unnamed data (unused header slots, lone end-of-file bytes).
- 72 evidence texts corrected; see [investigation.md](investigation.md), section "Round 4 - disassembly".
- [comparison.json](disassembly/r4/comparison.json): against pass-002 only label (769 regions) and evidence (72) differ. Offsets, lengths, kinds,
  provenance, confidence, views, comments and ids are equal, so the per-bank table of round 1 still applies. All changes:
  [changes.json](disassembly/r4/changes.json).
- Gameplay: not replayed, no open question needs it. Execution coverage unchanged. commentary/ was not edited.
- Toolkit issues: none new. The report still has TI-001 to TI-003; none blocking. See [toolkit-issues.md](toolkit-issues.md).

## Round 4 commentary
Status: pass finished; final audit passed on pass-003. Details: [commentary/progress.md](../commentary/progress.md) and
[editorial-audit.md](../commentary/editorial-audit.md).
- Input: pass-003. Map and state unchanged. Classification stays 262,160 / 262,160 bytes, 0 unknown.
- The previous commentary is kept in analysis/round-2/commentary/ (the state after round 3, on pass-002).
- New baseline from pass-003; source and all review records carried over by physical range.
- One source comment corrected after comparing the 72 changed evidence texts. 16 review units had the wrong name; corrected.
- Rebuilt source: byte-identical. All 1,612 regions and 1,375 units are reviewed.
- Leads consumed: none. Produced: none. Toolkit issues: none new.
