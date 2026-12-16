# Final acceptance — commentary refresh (pass-007) and final editorial audit

Status: **done. Final commentary audit passed; checkpoint final-001 is byte-identical.**
No archive, cleanup or publication was performed (not requested).

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

## Input and identity
- Input: checkpoint pass-007 (map sha256 cdcfc3c9...; equal to maps/current.json and analysis/state.json).
  The only difference from commentary-007's map (pass-006) is the L-037 evidence/confidence text of regions 3123-3129.
- input/game.nes unchanged (sha256 636a3110...b158e0bf931f1e3269d2380527810). The toolkit was not modified.

## Step 1 — commentary refresh for pass-007
- The previous commentary tree was preserved at analysis/round-6/commentary/ (`diff -r` identical) before
  `commentary.py prepare` created a fresh baseline (1062 scaffold entries). tools/, progress.md and uncertainties.md
  were restored from the preserved copy.
- The regenerated before/game.asm matches round 6. Only before/mapping.json evidence text differs. The first
  regeneration (`commentary/tools/regen.sh`) reproduced the round-6 game.asm exactly, so names, comments and review
  credit carried over by physical range.
- L-037 commentary part:
  - The region notes at phys 112594 ($B7C2-$B7E1) and 113010 ($B962-$B981) are rewritten:
    - $B962-$B981: owned by ActorAnim_B95E/B971, the lists of the level-2 SpawnRandomEnemy_10_13 states (map confidence 0.9).
    - $B7C2-$B7E1: inside ActorAnim_B781, the list of the unrooted states $B07B/$B081 (map confidence 0.8, natural use unknown).
  - The lists are described as ending with a single $FF.
  - gen_state_graph.py now walks the unrooted states $B07B, $B081 and $B35D->$B36B->$B379 separately. These states
    and ActorAnim_B781/B7BA are labelled and marked "Unrooted".
  - AnimTail_B625 is labelled as an unreferenced list tail. Only those 4 graph bytes stay uncovered (previously 173).
  - The ActorStateGraph doc no longer cites the stale 47-root / 173-byte figures.
  - uncertainties.md has a round-7 section.

## Step 2 — final editorial acceptance (review.json editorial_audit = reviewed, findings recorded there)
Valid round-6 reviews were reused. There was no whole-source reread. Material was revisited only where a concrete
issue was found.
1. **Missing structure.**
   - The 11-byte `LiftState` block is split into named fields: LiftState, LiftSpeed, Class10YRate, LiftBaseY,
     LiftOffsetLimit, Class10YAccum, LiftOffset and LiftSoundIndex.
   - `BButtonState` is split into BButtonHeld, BButtonGapCount and BButtonLevel.
   - Hit_Class10_AdjustY gained a doc.
   - The StepLiftMechanism doc is corrected: the speeds are 0/-1..-4, so the platform rises. The stale aliases
     $0577/$057B/($70) are removed.
2. **Stale numeric aliases.**
   - About 45 prose references to RAM by raw address are replaced by symbols, for example $06A6, ($4A), $038A,
     $0711, ($37) and $0544.
   - The last two raw RAM operands are now symbolic:
     - ClearRam uses RamPage3-7.
     - `Var0547` is named by address, because its role is unknown (write-only).
3. **Wrong statement.** Hit_Class30 said it "writes $0425/$041B (fields of actor slots)". Those are the mode bytes of
   background objects 2 and 1 (BgObjects+23 and +13), set to 2 (static). The doc is corrected.
4. **Range-only docs.**
   - BgAnimData now documents its formats:
     - Frame records are 4 bytes: [width, height, tile pointer].
     - Tile blocks are width x height nametable tiles, row-major.
   - UploadVramBlock now states the decoded 2bpp tile format, which is shared with the SpriteTilesIdN pages.
   - SpritePieceGfx and the actor frame records already had format docs.
5. **Local-label convention.**
   - About 270 exact-mechanics suffix labels are kept: _HiByteDone, _Return, _Loop, _WaitNmi, _Next, _Done and
     numbered _2/_3.
   - The file-header convention now lists all of these suffixes.
   - Checks: a scan found no duplicate or overlapping RAM symbols, and no address-only L_/Sub_/Tbl_ labels remain.
   - The "no known reader / not claimed unused" wording was checked and stays tentative.
- Generator change (commentary-local tool, not the toolkit): notes.py/annotate.py gained a `P` tag for explicit operand
  symbols. New notes are in commentary/tools/notes/80_final.txt.

## Verification
| Check | Result |
|---|---|
| `python3 /root/romatlas/scripts/commentary.py audit .` | ok. byte_identical=true, reviewed_regions=1062, reviewed_units=1808, editorial_audit=true. Written to commentary/audit.json. |
| `commentary.py verify .` | ok, byte_identical=true. game.asm sha256 c6ee38c018259e80466365445e4b779e597b4456325de2d377f6891641700d47. Written to commentary/verification.json. |
| `commentary.py read .` | Reading copy refreshed: commentary/reading-after.asm, 27154 lines. |
| `python3 run.py checkpoint final-001` | ok, byte_identical=true. Map sha256 cdcfc3c9..., identical to pass-007. Written to analysis/final-001-verification.json, maps/final-001.json and generated/final-001. |
| `romatlas map validate maps/current.json --rom input/game.nes` | `{"ok":true}` |

## Per-bank classification (bytes; physical; from analysis/state.json)
| Bank | Code | Data | Unknown |
|---|---|---|---|
| iNES header | 0 | 16 | 0 |
| 0 | 0 | 16384 | 0 |
| 1 | 0 | 16384 | 0 |
| 2 | 0 | 16384 | 0 |
| 3 | 1583 | 14801 | 0 |
| 4 | 9438 | 6946 | 0 |
| 5 | 188 | 16196 | 0 |
| 6 | 482 | 15902 | 0 |
| 7 (fixed) | 15004 | 1380 | 0 |
| **Total** | **26695** | **104393** | **0** |

## Execution coverage (code bytes, reported separately)
- Observed, natural: 10516 bytes.
  - These are Observed regions whose evidence carries no artificial marker: the S01/S08/R02A-S1/S2/R03A-S1/R04A-S1
    natural runs and the R05A-S2 natural two-player route.
- Observed, artificial only: 11610 bytes.
  - These were executed only after debugger RAM/PC edits (warps, god mode, forced boss defeat). Natural reachability
    is not claimed for them.
- Static: 4569 code bytes, classified by static control flow and decode evidence.
- All 104393 data bytes are Static. Read watches are cited as evidence, but they are not execution.

## Annotation coverage
- review.json:
  - All 1062 scaffold entries are reviewed (Code 851, Data 211; no Unknown).
  - All 1808 units are reviewed (routines and structures with source locations).
  - editorial_audit is reviewed.
- Source: 2518 labels, 272 RAM/constant symbols, no address-only L_/Sub_/Tbl_ labels, and no raw RAM operands.
  Every code region has an owning documented routine. Every data region has a region note, a structure doc or a
  map-evidence summary.

## Known residual uncertainties
These are recorded in commentary/uncertainties.md and the rejection reviews in
analysis/handoffs/round-05-redirect.md and analysis/handoffs/round-06-redirect.md. None of them affects classification.
- **No natural entry.** The unreferenced Static routines have no natural entry: SndSetTimerAdvance, ScriptStepD,
  Lvl2Event_Unlisted86F8/870B, DisableNmi and DeactivateAllActors.
- **Loader not found.** The StepList_8742 loader is not found.
- **Unrooted state-graph pieces.** The unrooted actor states $B07B/$B081 and $B35D-$B379 and the unreferenced
  AnimTail_B625 have no known reference.
- **Reduced-confidence pattern/position windows.**
  - Bank 3: $848B.
  - Bank 4: $83D7 and $8F87.
  - Bank 5: $B669, $B6C9 and the $BFC9 stale copy.
  - Bank 6: the $BFE2 stale copy.
  - Fixed bank: $FFF8.
- **No known reader.** These data bytes have no known reader: the bank-6 quad slots and strip prefixes, bank 5
  $8878/$8886, and bank 4 $92E0.
- **Not reached in play.** The hub exits after level 3 and entries 4-7 of HubExitLo/Hi were not reached. Level 4 is
  unavailable (null descriptor).
- **Game meanings not established.** Many actor states, the BgAnim frames, the level-1 strips, TileHitCounters,
  Var0547 and the class-$10 lift/B-button interaction.
- **Unverified bank-6 links.** Some static bank-6 operand links from the fixed bank rely on the default-bank
  assumption. This is stated in the file header.

## Toolkit issues
analysis/toolkit-issues.md is unchanged. There are no new issues this pass, and the commentary audit ran without
toolkit problems. Existing entries:
- TK-001: emulator.input ignores button/pressed.
- TK-002: discovery uses max_instructions instead of budget.
- TK-003: UxROM static discovery stops at JSR and indexed stores.
- TK-004: tracing slowdown.
- TK-005: Read trace includes fetches.
- TK-006: dummy reads are not marked.

## Whole-ROM completion criteria
| Criterion | Met? |
|---|---|
| Every byte classified on evidence (0 unknown, specific or generic roles with recorded rationale) | yes |
| Required annotations (all scaffold entries and units reviewed; region notes and docs) | yes |
| Valid maps (`map validate` ok; current = state = final-001) | yes |
| Final commentary audit | yes (passed) |
| Byte-identical verification (commentary verify/audit and checkpoint final-001) | yes |

**All whole-ROM completion criteria are met.** The residual items above are documented semantic or reachability
uncertainties, not classification gaps. No full hardware or game compatibility is claimed.
