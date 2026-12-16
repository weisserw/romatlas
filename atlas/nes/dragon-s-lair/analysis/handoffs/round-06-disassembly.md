# Round 6 — disassembly handoff (pass-006)

Status: **done (narrow text/provenance pass).** ROM not declared complete: commentary for the MapRecordsL5 doc and the
final editorial audit remain.

## Scope
- Input: pass-005 map (= commentary-006 map), 100.00% classified, 0 unknown; handoff round-05-redirect.md, r05-a README.
- Leads: L-035 (map evidence text), L-036 (natural two-player provenance). No boundary or kind change; no toolkit,
  ROM, commentary/ or archive change.
- Records: traces/round-06/ (scripts/apply_pass006.py + apply_pass006.out, changed_regions.tsv, counts.out,
  dump_l035.out, label_bytes.out, music_check.out, two_player_{main,music}.json/.out, replay_compare.out,
  leads.before.json, scenarios.before.json).

## Checkpoint and verification
- Checkpoint **pass-006**: map.validate ok, generate + verify ok=true, byte_identical=true
  (analysis/pass-006-verification.json; map sha256 cc21b1249dc835b5a45ec3bb7f5828420e875b84727b45d35185f4e29f569194).
- maps/current.json = maps/pass-006.json = analysis/state.json save. input/game.nes sha256 636a3110... unchanged.

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Per bank (code/data/unknown): header 0/16/0; banks 0-2 0/16384/0 each; bank 3 1583/14801/0; bank 4 9438/6946/0;
bank 5 188/16196/0; bank 6 482/15902/0; bank 7 15004/1380/0. Code provenance: Observed 22126, Static 4569 bytes.
Regions 1059 -> 1062.

## Leads
- **L-035 verified/applied (map part).** For each of the 25 regions, the source labels and documentation were checked
  against immutable ROM reads:
  - Music and SFX label addresses equal their SongPtr, PatternPtr and SfxPtrTable entries, with 0 mismatches.
  - Every BgAnim label has a pointer-immediate reference.
  - Loop bounds fix the credit, ending, demo and animation-frame extents.
  - The TextEntryTable minimum string pointer is $E2DE, which gives 19 entries.

  Each region's evidence now starts with an "[L-035] ..." sentence; the old text is kept as "Previously:". Region 2521
  (the bank-5 container that includes MapRecordsL5) cites the $A245 finding: the scan reads $A245 as a record that can
  never match, with X = $81FF, whose high byte is borrowed from the level-6 list. That read was seen in an artificial
  boss-room watch and is stated as artificial. Correction: $A245 is at physical offset 90709 (the lead said 90711).

  `consistency_sample3.py` still flags two regions:
  - 2982, by design: HubExitLo/Hi entries 4-7 point at $F5B3, outside the table, so that list content is "not
    established by this table".
  - 3451, a known false positive.
- **L-036 verified/applied.** The natural main and music routes were replayed. Their coverage matches r05-a exactly. The
  regions are split at instruction boundaries, and 68 bytes moved from Static to Observed (natural). The artificial hub
  hits in 2564/2873/2880 were not applied; they are optional and artificial-only.
- Leads updated in analysis/leads.json; scenario R05A-S2 notes the replay. No new leads.

## Changed regions for commentary
- Evidence text only (bounds and kind unchanged): 2308, 2315, 2316, 2317, 2319, 2320, 2321, 2333, 2427, 2451,
  2516, 2517, 2518, 2521, 2642, 2824, 2830, 2839, 2857, 2860, 2864, 2893, 2933, 2976, 2982, 3038.
- Split, with new region IDs:

  | Old region | Bytes | New region | Provenance |
  |---|---|---|---|
  | 2786 | $D631-$D641 | 3456 | Observed |
  | 2786 | $D642-$D649 | 3457 | Static |
  | 2842 | $DC8E-$DC97 | 3458 | Observed |
  | 2842 | $DC98-$DCA4 | 3459 | Static |
  | 2842 | $DCA5-$DCC2 | 3460 | Observed |
  | 2844 ($DCFF-$DD02) | whole region | 3461 | Observed |
  | 2846 ($DD15-$DD1B) | whole region | 3462 | Observed |

  The new region headers need regenerated source. The commentary labels at $D631 and $DC8E keep their positions,
  because the regions were unlabeled in the map.
- Commentary still has to change the MapRecordsL5 doc sentence "whether the scan ever reaches it is not
  established". Replace it with the $A245 finding (cite rw_l5boss.json as artificial). Optionally add the new precise
  notes:
  - The LiftSounds entries share bytes with the lift step list at $F51E.
  - HubExitLo/Hi entries 4-7 point at $F5B3.
  - Region 3038's tail ($FEC9-$FF3C) is the start of the checkpoint/CHR-block lists.

## Toolkit
No toolkit issues found (analysis/toolkit-issues.md unchanged).
