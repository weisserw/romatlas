# Round 5 — redirect handoff (attempt r05-a)

Status: **done.** Two low-priority ready leads (L-035 editorial, L-036 provenance). No classification change. The ROM
is not declared complete; final editorial audit and verification are still required.

## Input and identity
- Input: commentary-006. Its map is pass-005 (sha256 efe730a6...), 100.00% classified (131088/131088), 0 unknown.
  The unknown complement is empty.
- Changed only research/lead records: analysis/redirect/r05-a/ (README.md), leads.json, scenarios.json,
  investigation.md, progress.md. ROM, map, state.json, source, commentary and toolkit are untouched (hashes re-checked:
  state.json = current.json = commentary-006 = efe730a6..., game.nes 636a3110...). No new toolkit issue.

## Findings
1. **Level-5 map list end, bank 5 $A245-$A246 ($FF $FF). Question answered: yes, the scan reads it.**
   - Static (l5_scan_model.out):
     - FindHitRecord tests up to 32 records from MapRecordPtr.
     - SeekMapRecords and FindHitFromMapPtr advance MapRecordPtr while a record's X+width is less than DirkX or
       CameraX. They do not check the type byte.
     - Records 0-17 all end by X 624. Once CameraX is above 624, the pointer index is 25 or more, so a scan with no
       earlier match reaches index 49 = $A245.
   - What the scan does with those bytes:
     - Type $FF is always tested (bits 7-6 set). It reads $A245-$A24B as X = $81FF, with the high byte borrowed from
       the level-6 list's first type byte at $A247. Width is $F0 and height 0.
     - That X is far outside level 5, so the record can never match. The misaligned records that follow
       ($A24C-$A276) have X of at least $6010 or are skipped.
     - The scan ends at the misaligned zero byte at $A27D (when the start index is 26 or more) or at the 32-record
       count.
     - The same record also stops the pointer-advance walk, because its right edge is $82EF.
     - Net effect: the bytes behave as an effective end marker, even though they are not the type-0 terminator that
       the other lists use. No false hit is possible.
   - Runtime (artificial):
     - The god-mode route records no reads (rw_l5s2.json), because DirkDying skips DirkCollide.
     - The r02-a boss-room snapshot with collision re-enabled (rw_l5boss.json) recorded 1271 reads:
       - $A245-$A24B read 97 times each
       - $A24C read 96 times
       - $A24D read 56 times (only when Tmp0C=0)
     - Bank context was [10,11,14,15]. The reading PCs are in FindHitRecord, 7:$C06C and $C081-$C09A
       (attr_l5boss.json).
   - These bytes are already classified inside generic region 2521, with a MapRecordsL5 doc. Only the doc sentence
     "whether the scan ever reaches it is not established" is stale → **L-035**.
2. **Map evidence vs source sample** (consistency_sample*.out):
   - All 1059 region headers agree with the map on kind, provenance and bounds, and every map label exists in the
     source.
   - Remaining stale text, all outside the "Previously:" history:
     - 10 labeled generic regions still say "Meaning/consumer not established": music patterns/songs 2315-2321,
       SFX 2333, and BgAnim lists 2516-2518.
     - 15 consumer-cited tables still say "Specific record layout not established" although the source documents
       their layout (e.g. HubExitLo/Hi, ThiefZoneLo/Hi, TextEntryTable, Lvl5BossHookSteps).
   - Both are editorial → **L-035**.
   - Unlabeled generic regions with the generic phrase are consistent (no source structure is claimed for them).
3. **2-player alternation: visited naturally** (R05A-S2, two_player.json).
   - The options cursor starts on PLAYERS, so SELECT toggles TwoPlayerGame. Round 1 pressed Up/Down, which moved the
     cursor to MUSIC.
   - After the player 1 death, ActivePlayer becomes 1 and the lives copies are swapped. The HUD shows P1/P2.
   - Natural instruction fetches occurred in Static code regions 2786 ($D631 swap path), 2842 ($DC8E select handler),
     2844 ($DCFF) and 2846 ($DD15) → **L-036**.
4. **Hub exit (artificial level-6 warp, R05A-S3): attempted, not reached.**
   - Dirk is confined to X 50..169 on the hub floor. HubExit needs the lift/platform contract.
   - Artificial-only fetches occurred in Static code regions 2564 ($C05C), 2873 ($E5E3) and 2880 ($E64E), recorded in
     L-036 as artificial.

## Ready leads (analysis/leads.json)
- **L-035 (low, editorial):**
  - Replace the MapRecordsL5 open-question sentence with finding 1.
  - Prepend "[L-035]" consumer/layout sentences to the 25 listed regions, keeping the old text as "Previously:".
  - Check with consistency_sample2.py.
- **L-036 (low, provenance):**
  - Re-run scripts/two_player.py (about 1 min, natural) plus the try2 music variant.
  - Upgrade or split regions 2786/2842/2844/2846 per the L-031 convention.
  - Optionally record the artificial hits 2564/2873/2880.
- L-034 is now marked verified, because its commentary part was applied in commentary-006.

## Decision
**One narrow text/provenance-only disassembly → commentary cycle, then the final editorial audit and acceptance.**
- L-035 and L-036 change map evidence and provenance. Only disassembly edits the map.
- No boundary, kind or classification change is expected.
- If the coordinator lets the final audit apply annotation-only map edits, it can absorb both leads and skip the
  separate cycle.
- No further redirect research is planned. The next redirect should reuse the review below unless that cycle raises
  a new question.

## Rejection review (compact, terminal; evidence-policy.md)
| Candidate claim / avenue | Decisive evidence | What it rules out (scope) | Strongest competing reading | Outcome / why no further test |
|---|---|---|---|---|
| $A245-$A246 is a level-5 list terminator, or is unread | l5_scan_model.out; rw_l5boss.json; attr_l5boss.json | "unread" (falsified in an artificial scenario with ordinary collision code). Type-0 terminator role: not used. | Truncated or extra record whose X high byte spills into the level-6 list | Resolved: it is read and acts as a never-matching record and walk stop. Bytes are already classified; doc fix only (L-035). Intent cannot be determined from the ROM, and no test would decide it. |
| Labeled generic regions have no consumer, or layout not established (map text) | consistency_sample2/3.out vs commentary-006 docs | Only the text claims. Bounds and kinds are unaffected. | none | L-035 (editorial) |
| Unreferenced Static routines (SndSetTimerAdvance, ScriptStepD, Lvl2Event_Unlisted86F8/870B, DisableNmi, DeactivateAllActors) lack a natural entry | r02-a weak_refs.py/.out (word, lo/hi-pair and push-return scans: only coincidental matches); none fetched in any r02-a..r05-a run | Static references by known forms. It does not prove the code is unused. | Dead or debug code vs an unknown indirect path | Classification does not depend on reachability (policy). There are no unexamined dispatch tables, so no corrected inference remains. Keep "natural entry unknown". |
| StepList_8742 loader | r03-a enumeration of all ScriptPtr/EventActorPtrs writers (investigation.md, round 3) | Loads by the known writers | Leftover list | Generic/format note stands. All writer forms are enumerated, so there is no new test. |
| Reduced-confidence windows (bank 3 $848B; bank 4 $83D7/$8F87; bank 5 $B669/$B6C9/$BFC9; bank 6 $B7C2/$B962/$BFE2; $FFF8) | r03-a review (unchanged premises) | as recorded in r03-a | as recorded in r03-a | Reused. No new evidence bears on them. |
| No-known-reader data (bank 6 quad slots, strip prefixes, $8401-$8403; bank 5 $8878/$8886) | r04-a item_walk/strip_walk/b6_static_scan; hit28_rewalk | Reads by the complete known pointer sets | Slots for removed items or entries | Reused r04-a review. Already generic with format notes. Only a full-game read watch is left, and it has little prospect. |
| Hub exits, level-3 exit after forced boss defeat | R05A-S3 (Dirk confined to X 50..169); S03/R02A-S4 completion→hub flows observed | Only that this simple route fails | Reachable with lift riding | Gameplay-only, with no structural question. HubExit (31 B) is statically clear. Deferred: needs the lift contract, and the prospect is a small provenance gain. |
| $0547 reader (RAM; commentary wording) | r02-a natural level-0 window + static scan: write-only | reads in the observed window and by static operand forms | indexed/indirect reader elsewhere | No ROM structure depends on it; wording only. |
| Level 4 | L-005 (null descriptor, event and map pointers) | Level data for index 4 | none | Unavailable (verified) |

## Items for the final audit
- From commentary round 5: about 210 exact-mechanics local labels, range-only docs inside large structures, two
  commented raw RAM operands.
- L-035 text, if it is not applied by the narrow cycle.
