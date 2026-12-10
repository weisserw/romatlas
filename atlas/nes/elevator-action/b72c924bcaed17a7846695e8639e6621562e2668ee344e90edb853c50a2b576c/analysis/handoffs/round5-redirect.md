# Round 5 redirect handoff (attempt r5-a1)

- Input checkpoint: round5-commentary-001 (map = round5-pass-001, maps/current.json = analysis/state.json sha256 a9a118ab...6401;
  game.asm a4e00bc1...). Research/lead records only; ROM, map, state, source and binary are unchanged.
- Classification is 100.00% (40976/40976, 0 unknown). Code 19329 (Observed 18359 / Static 970 in 143 regions: PRG0 136/23,
  PRG1 49/6, PRG2 466/64, PRG3 319/50), Data 13583, Image 8064.
- Attempt dir: analysis/redirect/r5-a1/ (attempt.json A1-A3, tools/wordscan.py, wordscan.out, leads-before.json). No runtime
  was used. scratch/ is empty. Disk has 27 GB free.

## New finding (A1): ready lead R7-L1
Earlier scans only tested references to the *start* of generic regions. Following the two consumers' pointer tables gives
an exact structure for $F394-$F4BE:
- $F394-$F3D3 EnemyDoorXTable: 32 per-floor words (SpawnEnemy @PlaceEnemy, ObjFloor*2).
- $F3D4-$F473: 10 x 16-byte spawn-X records, indexed by SpawnCycle 0..15 (NextSpawnCycle &15). The record union is
  contiguous and all 10 record starts are referenced. Floors 0, 24 and 31 point to all-zero records, and these are exactly
  the floors SpawnEnemy rejects (0, $18, $1F). That match is an independent consistency check.
- $F474-$F4B3 DoorXByFloor: 32 per-floor words (SnapToDoorX).
- $F4B4-$F4BE: five $FF-terminated door-X lists, which tile the range exactly. Floors 25-30 use the list at $F4BB
  (18 E0 FF), so **$F4BD is a list terminator**. Floor 31 uses $F4BE (empty list).
- So the map's "uniform $FF run (fill role not asserted)" $F4BD-$F4DA contains 2 consumed bytes. The remaining
  unconsumed run is $F4BF-$F4DA (28 B).

There is no byte-count change, but 297 generic bytes get exact roles and bounds, and a wrong fill claim is corrected.
R7-L2 (commentary) covers the explanation, plus the note on EnemyActionTable's 80-vs-81-byte ambiguity.

## Rejection review (residuals not covered by R7-L1)
| Group | Exact residual | Decisive artifacts | Methods tried | What they rule out / why no further prospect |
|---|---|---|---|---|
| Static code | 970 B / 143 regions (54 are 3-B stubs; largest $EAFD 33, $EBAC 30, $E036 27, $CD4B 27, $996B 25, $DCF8 25, $F7B0 24, $A2F8 23) | r4-a1 attempt.json "deferred"; round4-redirect.md; round5-commentary.md unexecuted list | bank-aware static decoding (structure already accepted), targeted RAM-patched scenarios r3-a1 e1-e8 and r4-a1 P1-P8 | The structure (Code, bounds, NROM fixed banks) is already supported; only provenance remains. Each remaining stub is a separate rare condition: enemy pit-crush jmps $E8B1/$E974/$EC62 (the enemy boards the car instead, P1), $D385 (frame-exact enemy-in-door plus a live bullet), $F7B0 (all 6 sound slots busy; never more than 2-3 observed), $9C07/$996B/$9996/$99A7 (linked cars). Cost per byte is rising (r4 P4 took about 1 h for 81 B), and no gain in structure or semantics is possible, so prospects are reduced. No negative evidence against Code. |
| EnemyActionTable end | $F22A-$F279 (80) vs $F22A-$F27A (81) | r2-a1 static_findings.md S4; attempt.json A2 | index-domain bound; value-domain check (new) | $F7 = BuildingNum*16 + time, with BuildingNum unbounded, so the read window $F22A-$F2AC overruns any candidate end. Values 0..3 continue through $F27A-$F27C, so the value domain does not discriminate. The 80-byte end rests on adjacency to the EnemyHopArc operand. The 81-byte reading is the strongest competitor and is equally consistent. A specific extent claim lacks a prerequisite: no finite index bound exists. The bytes are Data either way. |
| $D270-$D275 (6) | generic | r2-a1 S6 | word/immediate/indexed reference scans; FloorVramTable consumer arithmetic | The bytes continue FloorVramTable's word period, but the consumers add floor*2 with no negative offset, so they cannot read these bytes. The role cannot be established, and there is negative reference evidence. |
| $E676 (4), $F2EC (16), $F34A (14), $F378 (14) | generic | r2-a1 static_findings.md S1; r3-a1 Q7; attempt.json A3 | pointer, immediate-pair and shared-tail scans; side-selection arithmetic check (new) | The bytes are in animation-sequence format, but all Left/Right selection uses immediate lo/hi pairs with no base+offset. $F34A and $F378 are third variants that differ by one duration byte from the spawn sequences. An "unused variant" reading is plausible but has no consumer, so no specific label is justified. |
| $A281 (4), $973A (4), $C55B (14) | generic | R2-L2, R2-L4 evidence in state.json | adjacency and index-domain analysis | $C55B lies beyond the LayoutVariant&7 domain. $973A has no list pointer. $A281 is a word-like gap after a jmp. Negative reference evidence. |
| CHR routine $1670-$16EF (R1-L1) | 128 B Data in CHR | toolkit-issues.md TI-004; /root/romatlas/docs/nes.md lines 91-92 ("Uploaded execution views are currently rejected") | upload-view representation | The prerequisite is a toolkit feature that is still missing in the configured binary. Its semantics are commented. |
| Ending milestone | none exists | scenarios.json m-ending/m-later; r1-a1 attempt.json I9; game.asm PlayLife header (BuildingNum is written only at the game-start clears and incremented at level clear, with no cap) | static writer review; building 10 visited (artificial) | No ending or credits code exists. The terminal screens present (game over/high score, the BONUS scene tasks $2E/$30) have been visited. |

Scenarios: all milestones are visited except m-ending (unavailable, with evidence) and r3a1-e6 (attempted). The r3a1-e6
target was later reached by r4a1-p1 (visited), so e6 is superseded in substance. scenarios.json was not changed.

## Recommendation
A new disassembly/commentary cycle is warranted for **R7-L1** (structure, medium) and **R7-L2** (commentary). It is small
and static, and needs no replay: `python3 -I analysis/redirect/r5-a1/tools/wordscan.py <workspace>`. After it, the
remaining residuals are those in the table above. A later redirect can reuse this review unchanged unless new evidence
appears. Toolkit: no new issues (TI-001..TI-007 unchanged).
