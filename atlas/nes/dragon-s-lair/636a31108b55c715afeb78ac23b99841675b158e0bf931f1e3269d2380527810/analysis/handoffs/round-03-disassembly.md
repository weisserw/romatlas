# Round 3 — disassembly handoff

Status: **done (provenance-only pass).** Every byte is still classified (0 unknown). The ROM is not
declared complete: the commentary refresh and the final editorial audit are still pending.

## Scope
- Input: pass-002 map / commentary-003, 100.00% classified, 0 unknown. Handoffs: round-02-redirect.md and
  analysis/redirect/r02-a/README.md.
- I applied the ready leads L-025 and L-026, which change provenance only. There was no startup
  re-exploration and no classification change. L-027 is commentary-only and was left for the commentary phase.
- Scripts and records are in traces/round-03/:
  - Apply script: scripts/apply_pass003.py
  - Replay copies: scripts/*_replay.py
  - Comparisons: replay_compare.out
  - Exact list of new and split regions: changed_regions.tsv
  - Counts: counts.out

## Checkpoint and verification
- Checkpoint pass-003: maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json.
  Result: ok=true, byte_identical=true, map sha256 e8a953dc36f9625b79418c3a2d2690a5de83a04a4b76cc4c551d9dde016b6ee8.
- map.validate returned ok. analysis/state.json is saved and maps/current.json is exported (identical to pass-003).
- input/game.nes is unchanged (sha256 636a3110...).
- Lead verification:
  - **L-025.** I re-derived the 448 offsets from the recorded coverage against pass-002:
    - l5_all_cov.json: 353 Static opcode offsets.
    - l2_complete_cov.json: 106 Static opcode offsets.
    - Non-code fetches: 0.

    I then replayed all four routes. Each one reproduced its r02-a coverage exactly, and the exported boss-room
    snapshot was byte-identical. The union of the replays equals the lead's set.

    | Route | Static offsets |
    |---|---|
    | l5_boss_noclip 0 600 | 237 |
    | l5_boss_fight 1200 | 299 |
    | l5_boss_deact | 218 |
    | l2_complete 712 | 106 |
  - **L-026.** The replay of cmd64_natural (600 samples) matched cmd64_natural.json exactly. The loop window is
    at frame 1810, and all 11 instruction starts at file offsets 0x0C482-0x0C498 were fetched.
  - The apply script checked that every offset is an instruction start of its Static region, decoding with the
    region's own bank context.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Area | Code | Data | Unknown |
|---|---|---|---|
| header | 0 | 16 | 0 |
| bank 0 | 0 | 16384 | 0 |
| bank 1 | 0 | 16384 | 0 |
| bank 2 | 0 | 16384 | 0 |
| bank 3 | 1583 | 14801 | 0 |
| bank 4 | 9438 | 6946 | 0 |
| bank 5 | 188 | 16196 | 0 |
| bank 6 | 482 | 15902 | 0 |
| bank 7 | 15004 | 1380 | 0 |
| Total | 26695 | 104393 | 0 |

- Regions: 967 in total.
  - Code: 778 regions (544 Observed, 234 Static).
  - Data: 189 regions.
- Observed code bytes went from 17663 to 18650.
- Execution provenance is a separate metric from classification. Most of the new Observed bytes come from
  artificial scenarios.

## Leads
- **Consumed: L-025, verified and applied.** 987 bytes in 36 Static code regions are now Observed:
  - 962 bytes come from artificial scenarios.
  - 25 bytes come from the natural scenario (L-026).
  - The regions were split at instruction boundaries, so 36 regions became 53.
  - Each new evidence string starts with `[L-025] ... ARTIFICIAL scenarios R02A-S3/R02A-S4` and names the patches:
    - warp $0681 with pc=$D581;
    - DirkDying $070C=1 written every block;
    - boss active flag +$0D cleared;
    - Type1KillCount $0712=2.

    It states that natural reachability is **not** claimed. The previous evidence is kept after "Previously:".
- **Consumed: L-026, verified and applied (map part).** Bank 3 $8472-$848A (SndCmd64_GotoPattern) is now Observed
  from the natural scenario R02A-S2. $848B-$8491 stays Static at 0.6.
- **Produced:** none.
- **Left ready:** L-027 (commentary corrections).

## Changed regions for commentary
Labels are unchanged, and the first piece of each split keeps the original label. Only provenance and evidence
changed. Re-split pieces:
- Bank 4:
  - $8408 → $8408 S, $86AE O, $86B4 S, $86F5 O
  - $87C8 → $87C8 S, $8894 O
  - $A038 → $A038 S, $A174 O, $A17A S, $A180 O, $A192 S, $A195 O
- Fixed bank:
  - $CFF1 → $CFF1 O, $CFFF S
  - $D3A2 → $D3A2 O, $D3B4 S
  - $F0F7 → $F0F7 O, $F10C S, $F10E O
  - $F5EE → $F5EE O, $F5FA S
  - $FA15 → $FA15 S, $FA47 O, $FA4C S
  - $EAD6 PpuCopyUnrolledHead → $EAD6 S, $EAE2 O

Whole-region upgrades:
- Bank 3: SndCmd64_GotoPattern (natural).
- Bank 4: $80FF, $8225, $A332, $A551 (NmiBank4Hook body), $A577 NmiHookTileWriter.
- Bank 6: $8095.
- Fixed bank: $C0E8, $C17E, $C49E, $CE8F, $CED7, $CF03, $D2CD, $D2E5, $D369, $D392, $D49F, $D774, $E5D0, $E747,
  $E77D, $EA7A, $F15A, $F1E2, $F5D8, LevelComplete $F600.

Commentary to-do:
- Regenerate from pass-003.
- Where the notes say "not observed" for these routines (for example NmiHookTileWriter, LevelComplete and the
  level-5 handlers), say "observed in an artificial god-mode scenario".
- Apply the L-026 wording.
- Apply L-027.

## Deferred
- Natural entry of the unreferenced Static routines: SndSetTimerAdvance, ScriptStepD, Lvl2Event_Unlisted86F8/870B,
  DisableNmi and DeactivateAllActors.
- A natural level-5 boss defeat.
- The level-3 boss (provenance-only, low value).
- The reader of $0547.
- Owners of the reduced-confidence data windows.

None of these affects classification. Final editorial audit items are listed in round-02-redirect.md.

Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).
