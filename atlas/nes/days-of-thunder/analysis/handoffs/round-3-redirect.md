# Round 3 — redirect handoff (attempt r3-a1)

- Input checkpoint: **pass-003** (verified). This phase did not change the map, source or state.
- ROM classification: 100.00% (393232 / 393232; 0 unknown). Proposed: 0 classification changes. Accepted: n/a.
- Scope: the final-acceptance weak-point review requested by the coordinator. (a) Data claims for banks 0/1/6;
  (b) 7:$B912; (c) static-only caller-less code; (d) unvisited milestones. No exploration re-run.
- Research dir: [analysis/redirect/r3-a1/](../redirect/r3-a1/). It holds tools/ (coverage.py, rlechain.py,
  flowcheck.py, tt_fail*.py, bank6_watch.py, pcm_sample.py), coverage.json, proposal_L010.json,
  bank6_watch.json, pcm_sample.json, tt_fail.json and tt_fail_montage.png. Scratch was cleaned.

## Unknown complement ledger
Empty: analysis.unknown is empty at pass-003. No ranges remain to be dispositioned.

## Findings
### (a) Banks 0/1/6: data claim confirmed and strengthened (no code/data ambiguity)
- **Banks 0/1** (regions 2/3): PlayScenePcm's tables (bank 13 $B1A2-$B1B9) describe 3 samples that tile
  both banks exactly:
  - scene 1 = bank 0 $0000-$1FFF;
  - scene 2 = bank 1 $0000-$0FFF;
  - scene 3 = bank 1 $1000-$1FFF.
  
  Coverage is 100% with no slack ([coverage.json](../redirect/r3-a1/coverage.json)). Runtime check
  (artificial race end): bank 1 mapped at $C000 in 63 samples, with PC in PlayScenePcm/PcmOutputLevel
  $B0B9-$B0E4 ([pcm_sample.json](../redirect/r3-a1/pcm_sample.json)). Bank 0 (scene 1) was not sampled.
  It has the same consumer contract.
- **Bank 6** (region 87): a whole-bank extent proof.
  - Bank 6 $0000-$1F9C is exactly tiled by 17 RLE nametable streams in DecodeRleToPpu format. Each stream
    ends at a 0 terminator and decodes to exactly 1024 bytes. The $FF pad (region 88) follows.
  - Every stream has a consumer pointer:
    - MapScreenLo/Hi/Bank[0-6]: $0000-$112C;
    - SceneParamA/B/C[1-5], used by the cutscene DrawRleScreenPair: $112C-$1AE0. These 5 streams were
      the gap left by the earlier consumers;
    - DrawCockpitScreens immediates `lda #$06` / $BAE0, $BC19, $BD21: $1AE0-$1E67;
    - TrackMapPtr/Bank[0-2]: $1E67-$1F9C.
  - Bounds are in [proposal_L010.json](../redirect/r3-a1/proposal_L010.json).
  - Runtime (artificial race end): 2,897 CPU Reads of bank 6 in the $C000 window with prg_banks
    [14,13,6,15]/[14,12,6,15], covering $0E76-$1332 and $1AE0-$1E67
    ([bank6_watch.json](../redirect/r3-a1/bank6_watch.json)). The stream is partial: the client hit the
    590 s bound (TI-003 range-filter slowness).
  - **Correction of record:** "bank 6 never observed mapped" (round-1/2 handoffs) was a sampling artefact.
    The consumers map it only briefly and then restore the $C000 shadow.
- Result: no byte in banks 0/1/6 can be code. The only change is optional enrichment: exact sub-regions,
  labels and better evidence text (**L-010**, ready, low).

### (b) 7:$B912: no new evidence
The round-2 review still holds: Code, Static 0.5, with the residual noted. Its premises are unchanged, so
the review is not repeated.

### (c) Static-only code: structural evidence is sound
- [tools/flowcheck.py](../redirect/r3-a1/tools/flowcheck.py) decodes every Code region in its view
  context.
- Counts: 491 regions, 13,925 instructions (= round-2 idxscan 13,924 + $B912). Tiling overruns: 0.
  Absolute JSR/JMP and branch targets checked: 2,223. Targets that land off an instruction start or
  outside Code: 0.
- The small static regions all have sound contracts:
  - 7:$BFB8 / 10:$B81E: an MMC3 prolog that falls into the Observed write_mmc3 tail. Its sibling
    entries JMP to the same tail.
  - 14:$8016 / $8056: far-call tails.
- One consistency defect: 12:$A253 `IntroNmiUnused` (1-byte lone RTS after an RTI).
  - It has no word reference, no immediate-pair reference and no branch or jump target.
  - It is the same evidence class as $B912, but it is recorded at confidence 0.8 instead of 0.5.
  - Its name claims non-use, which policy does not allow from a missing caller alone.
  - Same issue with the "never runs" wording at `@unreachable_rts`.
  - Tracked as **L-011** (ready, low; editorial/confidence only).

### (d) Gameplay breadth
- **S-013 time-trial failure: visited (artificial).**
  - Route: from r2-a1 timetrial_start.json, use the lap patch, then hold TotalTime $047B=$7F00.
  - Result: failure telegram ("...YOU ARE FIRED"), then GAME OVER, then title.
  - Evidence: [tt_fail_montage.png](../redirect/r3-a1/tt_fail_montage.png).
- **S-014 (new): bank 6/bank 1 runtime sighting: visited.**
- Visited now: boot, title, all race and qualifying views, pit, race end and results, later tracks, the
  time trial pass and fail branches, and the ending "The End".
- Remaining: S-012 (natural unpatched 12-lap finish). It is still deferred because it needs a long manual
  drive and uses the same race-over path already covered. It is not a practical shortcut target.

## Leads
- **L-010** (ready, low, 0 B gain): split Bank06_Data into 17 labelled RLE-screen Data regions, and banks
  0/1 into 3 PCM samples. Update the evidence and the commentary headers. Recipe is in leads.json.
- **L-011** (ready, low, 0 B gain): $A253 confidence 0.8→0.5, a neutral name, and a reachability-neutral
  wording for both lone RTS bytes. This can be folded into the final editorial audit.

## Rejection review (terminal-classification assessment)
- **Claim examined:** some byte in the 100%-classified map needs a code/data correction. The candidates
  were banks 0/1/6, $B912, $A253 and the caller-less static code.
- **Decisive evidence:**
  - coverage.json plus the rlechain output: banks 0/1/6 are exactly tiled by consumer-referenced formats,
    which rules out code anywhere in them;
  - flowcheck.py: zero flow conflicts across all Code;
  - r2-a1 watch_b912.json and idxscan: no reader of $B912.
- **What this rules out:**
  - any data region being a jump target from code;
  - any code region overrunning its bounds;
  - unexplained slack in the three large data banks.
- **Independent constraints considered together:** consumer pointer tables, RLE terminators with a
  1024-byte decode size, contiguity with the pad, PCM page counts, observed consumer reads, and
  bank-aware flow targets.
- **Strongest competing interpretation:** the lone RTS bytes ($B912, $A253) are unread pad or data rather
  than dead code. No runtime test can discriminate the two. Both are already classified at low confidence
  with the residual recorded (once L-011 aligns $A253).
- **Outcome:** no classification correction is supported. The two remaining leads are refinements only.

## Recommendation
- **Final acceptance**, with L-010 and L-011 as optional low-priority refinements.
- If the coordinator prefers to apply them first, one small disassembly+commentary cycle is enough (no
  further redirect work is needed). Neither changes byte counts. L-011's naming and wording parts can be
  done inside the final editorial audit.
- Toolkit: no new issues (TI-003 range-filter slowness seen again).
