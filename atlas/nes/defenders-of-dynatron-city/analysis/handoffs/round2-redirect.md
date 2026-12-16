# Round 2 redirect handoff (attempt analysis/redirect/r2-redirect-a)

## Scope and checkpoint
Input checkpoint pass-002 (99.37%, 1652 unknown in 126 runs; map/source/ROM/toolkit unchanged by this phase).
Started from analysis/handoffs/round2-commentary.md (5 questions), leads L-017/L-018 and the coordinator's
request to audit round-2 generic-data calls. Round-1 redirect frontier (blimp fight, type-12 object, SplitMode
non-$A0) resumed, not replayed. All research files: analysis/redirect/r2-redirect-a/.

## 1. Audit of round-2 generic-data calls (coordinator concern)
Method (audit.py -> evidence/audit-generic.json): each of the 324 round-2 generic blocks (5279 B) was retested with
tests that do NOT use execution/reference absence and exclude the audited blocks from every reference set:
4-gram continuity with pass-001 Data of the same bank; byte log-likelihood ratio (same-bank pass-001 Data vs
Observed code); repetition/alphabet/monotonic pattern; constant-difference runs; printable text; and two decode
tests - `nc` (no plausible official-opcode chain with plausible operands ends inside the block or reaches code)
and `cs` (best chain's operands are not RAM/IO variables used by classified code or known entries).
Calibration on Observed code windows (same lengths): pattern tests flag 0-1% of code windows; `cs` flags 1.1% at
L=12, 0.7% at L=16, 0.4% at L=24.

| group (round 2 call) | bytes | positive pattern | decode-negative only | other |
|---|---|---|---|---|
| island2 (pattern test) | 2703 | 2622 | 81 | - |
| pure-data-bank / data-zone island review ("leftover", conf 0.7) | 2065 | 282 | 1477 | 306 manual: record/terminator continuity, cross-island repeats (e.g. `aa a9 03 6c a9 aa` x4 in bank 6, `.. 84 f2` record stream bank 2, `$40`-terminated records banks 0/2/3/5/6) |
| dref2 (consumer reads) | 511 | 100 | 140 | 271 positive consumer read only |

Result: island2 and the zone/leftover calls are confirmed non-code by positive evidence (no code counterexample;
all highest code-likeness blocks inspected, e.g. b2 `b5 .. ea 4c 84 f2` = record stream). dref2 has ONE
counterexample: Data block 72788..72834 (bank 8 $9C44-$9C71) - the consumer index domain covers only $9C4C-$9C53
(Mode1ColorCycle, X = (FrameCounter&$38)>>3) and $9C54-$9C71 is a clean RTS-terminated routine (L-019). Other
dref2 blocks with code-like scores (74466, 77179, 79863, 113050, 120329) decode as data. dref2 table extents beyond
the read base are generally not established; non-code is supported by the tests above, not by extent.
Suggested (optional) for disassembly: cite the audit tier in those regions' evidence strings.

## 2. Ready leads (analysis/leads.json; pass round2-redirect)
- L-019 (high, 30 B): reclassify 72804..72834 Code Static ($9C54, banks 8/9 pair); split 72788..72834 data
  (Mode1ColorCycle exactly 8 B at 72796). Correction of a misclassification.
- L-020 (high, 12 B): MapLevelList entries 16-19 bank 9 $A09B-$A09E (FindMapLocation Y=$13..0; commentary Q1
  confirmed); bank 12 $8D2B-$8D32 two 4-entry tables (Y=(FrameCounter&$C0)>>6).
- L-022 (high, 23 B, Observed in artificial scenarios): JSR return continuations bank 14 $C26F-$C273 (after
  BuildSplitSceneRow, ctx [10,11,14,15]), $C926-$C928 and $C93D-$C94B (after bank-1 ThinkType12 /
  MoveType12AndClamp, ctx [0,1,14,15] and [12,13,14,15]). Evidence evidence/cov-T3-level12-script.json,
  cov-T4-blimp-split.json. These files also give Observed provenance to Static code (BuildSplitSceneRow,
  Level12Script, ThinkType12, SpawnInteriorGuard in cov-T5-int15-boss.json).
- L-021 (medium, 24 B): sound JMP table entry 4 $8009 (JMP $8026; table $8000-$800E stride 3, others Observed),
  target $8026-$802F (falls into SoundPlay), only caller bank 14 $CE77-$CE81 (no known caller).
- L-017 (updated, ready, up to 435 B): 25 orphan code-like ranges, each passing a strict contract check
  (evidence/strict-candidates.json: official opcodes, JSR/JMP to known entries, branches to instruction starts,
  RAM operands used by classified code, terminator or fall into code, previous code ends in an unconditional
  transfer or an always-taken branch). Static structural proposal; reachability unknown (no word/split-table/
  RTS-trick reference; not executed in S25-S27). Weakest: 1-3 B tails $98FC/$CA64/$D042/$B81E/$E7F9.
- L-023 (medium, up to 1158 B): remaining unknown gaps that are non-code by calibrated pattern tests (528 B),
  decode-negative plus visible record continuity (525 B), or manual record continuation (91 B); per-range rationale
  in unknown-dispositions.json, hex/decodes/neighbours in evidence/triage-gaps.json.
- L-018 superseded by the split above.

## 3. Exact unknown complement (pass-002)
analysis/redirect/r2-redirect-a/unknown-dispositions.json: 1652 B / 126 runs, every range assigned:
L-017 435, L-019 0 (inside Data), L-020 12, L-021 24, L-022 23, L-023 1158. If all leads are accepted the ROM
would have 0 unknown bytes; reviewers may keep ambiguous ranges unknown (expected weakest: L-023 manual-only
91 B and the 1-3 byte L-017 tails).

## 4. Gameplay (analysis/scenarios.json S25-S27; script batch4.py)
- New supported shortcut: write CurrentLevel $80 while a mode loop runs (LevelAtStart $73 differs) -> normal
  fade-out/reload. Works mode 1 ($10->$12) and mode 0 ($21->$15). Direct street patch to $12 gave black screen.
- S25 visited: level $12 factory scripted sequence (Var70B:=$C0, objects cleared) -> type-12 character scene ->
  "LEVEL CLEAR". S26 visited: blimp split scene rebuilt (hold [left] in steps until CameraX==0, 360 frames).
  S27 visited: interior $15 last-guard boss spawn path (music $88) executed.
- Obstacles: blimp destruction - UpdateSplitScroll only scrolls the blimp 12 passes; ScriptSpecialObject_Other
  (touch -> ProgressFlags bits 1/7, page $87) looks like the reward path, but what spawns that object from the
  blimp fight was not identified. Boss defeat not achieved in budget. Ending already reached artificially (S15).

## 5. Commentary questions
Q1 answered (L-020). Q2 (Type12ScriptDir anomaly): S25 ran the full $D0-$E2 sequence; no branch into the table was
executed (no instruction start in Data in cov-T3) - consistent with the latent-bug reading, not a proof.
Q3 (Var700), Q5 (bank 12/13 speed-table extents): not pursued - no unknown bytes depend on them.
Q4 answered by L-022 (return sites) and L-017 (fragments).

## 6. Deferred avenues
- Natural callers for L-017 orphans: entry search (absolute, split lo/hi, RTS-trick, all known dispatchers) is
  negative; further runtime search has diminished prospects (4 new scenarios hit only L-022 bytes).
- Blimp destruction / boss defeat: missing fact = spawn condition of the blimp reward object; would add
  coverage, not classification (all related code is classified).

## Status
Ready leads L-019..L-022, L-017, L-023 justify another disassembly/commentary cycle. Redirect has no unfinished
productive work at this checkpoint (non-terminal handoff; no rejection review needed). Toolkit: no new issues.
Daemon stopped; disk ~1.3 GB free; scratch 352 KB.
