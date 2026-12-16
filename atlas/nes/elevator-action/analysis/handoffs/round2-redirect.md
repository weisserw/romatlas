# Round 2 redirect handoff (attempt r2-a1)

- Phase: redirect, round 2. Input checkpoint: round2-commentary-001 (map = round2-pass-001, sha256 15260f8e...c249).
  The phase changed no map, source, ROM or binary. It wrote research and lead records only.
- Classification is unchanged at 100.00% (40976/40976, 0 unknown). The unknown-complement ledger is empty.
  Code 19329 (Observed 16394, Static 2935), Data 13583, Image 8064.
- Attempt dir: analysis/redirect/r2-a1/. It holds attempt.json (questions, methods, results, negative results),
  static_findings.md (S1-S7 index-domain proofs), r3l1_hits.json, r3l2_sequences.json, provenance_upgrades.json and tools/.
  Traces and snapshots are in traces/redirect-r2-a1/.
- Scenarios: analysis/scenarios.json entries r2a1-c1..c4 and r2a1-r3l1.

## Findings
1. R3-L1 is answered. A deterministic replay of g2 hit $F0CC exactly once, at frame 964. The registers were A=$01=ObjFlags+7
   (the player was dying: bit7 clear, hit bit0 set) and X=8, with enemy 8 on floor 1. The compare is equal only because the
   dying player's flags value, $01, matches the floor number.
2. R3-L2 is re-verified from the bytes. All 16 shared-tail starts are exact: 11 were found by a mechanical path check and
   5 by manual path. The physical ranges are in r3l2_sequences.json. LampDarkPalettes now has its own extent proof: the
   BuildingPaletteOffset domain {0,32,64,96} times the 32-byte LoadPalette copy gives exactly $D6BE-$D73D.
3. The four table blocks deferred in rounds 1 and 2 now have index-domain proofs (static_findings S3-S6):
   - $E61D: the jump phases read JumpArc+0..17. PlayerHop reads $E630-$E632 with indices 3..1, so $E62F is never read.
     CarBobTable is indexed with &7, so it has 8 bytes. The rider masks are indexed by objects 7..11, so their effective
     tables are $E63A-$E63E and $E63F-$E643.
   - $9CA1: FloorShaftTable is 32 rows x 5. ShaftXRange (11x2) and ShaftCenterX (11) follow from the shaft ids 0..10 and the
     `cpy #$0b`/ElevLink fold. Together these cover the block exactly.
   - $D187: a 3-byte lamp row, then two 5-word car-strip lists (ElevSubTilePx 0..8 in steps of 2), then a 70-row tile pool
     whose overlapping reads cover $D19E-$D26F exactly. After that come 6 unreferenced bytes in FloorVramTable format at
     $D270-$D275, then FloorVramTable (32 words).
   - $F1E3: DecisionTimeTable has 7 entries and FloorStairLeft/Right have 32 each. EnemyHopArc reads $F27B-$F27E.
     EnemyActionTable cannot be bounded: its read window $F22A-$F2AC overruns the next tables (negative result).
4. The FloorScrollY "8-entry tail" is a 9-entry tail. The consumer domain is 0..30 because of `cpy #$1F`. The content is
   periodic. No tail consumer exists, so the regions stay as they are and only the note changes.
5. Readability gap: three FloorVramTable pointer pairs are still raw (`adc #$76` / `lda #$d2`) at $CB7C, $CC8E and $D0B7.
6. Targeted runtime: c2 aborted the attract demo with Start (natural input) and c4 used the stairs up and down (artificial).
   Together they executed 96 opcode starts in 12 Static regions, all of which are instruction starts (checkcov reported
   0 non-starts). The first shaft-fall and 2P runs missed their targets; the continuation below reached both.

## Continuation (coordinator request, same attempt)
7. Shaft-fall RAM contract, derived from CompareWithCarY ($9891) and detail traces at $D9B9-$D9D9 (c1e, c1f):
   - Runs c1b-c1d failed because I used the wrong X ranges. ShaftXRange is indexed by shaft id (id3 $70-$88, id4 $D0-$E8,
     id5 $10-$28).
   - A car on the player's floor or one floor away is boarded on the roof (flags $94), or the player waits at the edge
     (A!=0 at $D9C9).
   - A fall needs C=0 A=0. That means the car is at least 2 floors below (or above, with a low-byte borrow), is not linked
     (ElevFlags bit2 clear), and ObjFloor != ElevBottomFloor.
   - PlayLife places every car at clamp(FloorProgress), so the far-car state has to be waited for.
   - c1h: cont_be56_lives1 + $058F=24, then 420 frames until car 7 is on floor 26; ObjX+7=$AC plus Left. The path ran
     $D9C9 -> PlayerAtShaftEdgeStart -> PlayerFallShaft ($E174, 69 opcodes). The player fell onto the car and lost the life.
     Snapshot: traces/redirect-r2-a1/snap_farcar_F24.json.
8. CompareWithCarY defect (commentary): the branch at $98BB is taken when the car is above the player, despite its name
   @CarBelowFloor. It computes the high byte from ObjWorldYLo/ElevWorldYLo again, so a car above is classified only by the
   low-byte borrow.
9. 2P out-of-lives (c3d): a kill set while the player is still in the rope-intro car (flags $8C) is ignored, which explains
   c3/c3b/c3c. c3d first walks the current player out of the car using that player's own pad. $BC12 executed after the
   5th kill. With LivesCounter=0 the out-of-lives branch, the alone loop and GameOver ($BC12-$BCA8, 25 opcodes) ran, then
   the title screen returned.
10. R4-L2 now covers 315 opcode starts (726 bytes) in 32 Static regions. checkcov reported 0 non-starts.



## Ready leads (for one disassembly + commentary cycle)
- R3-L2 (low): split the 16 sequences and LampDarkPalettes. The exact physical ranges are in the lead recipe.
- R4-L1 (medium): split the $E61D, $F1E3, $9CA1 and $D187 blocks into exact Data sub-regions. The recipe lists each range.
  EnemyActionTable keeps its adjacency-only end, and $D270-$D275 stays generic.
- R4-L2 (medium): Static->Observed for 315 opcodes / 726 bytes in 32 regions (provenance_upgrades.json, 7 coverage files).
  c2 is natural input; c1, c1e, c1f, c1h, c3d and c4 are artificial.
- R4-L3 (low): commentary corrections: the FloorVramTable operands, the $F0CC state, the hop-arc index offsets, the
  EnemyActionTable read window, the FloorScrollY domain, the $D270 orphan, and the CompareWithCarY hi-byte defect and
  inverted label, plus the shaft-fall contract.

## Unresolved questions
- Game meanings of the CarPositionClass/FloorPositionClass codes.
- Whether the CompareWithCarY hi-byte slip changes gameplay noticeably (a car above the player can count as "near").

## Deferred work (with reasons)
- Enemy shaft fall (EnemyFallShaft $EE3D, 195 B). It is not attempted. The contract is the same CompareWithCarY far code
  via EnemyCheckShaft, but enemy walking is driven by AI timers, so placing an enemy needs its task state
  (ObjMode/ObjThinkTimer) as well. Next recipe: from snap_farcar_F24.json, wait until an enemy object (8-11) on floor 24
  walks toward shaft 7, with detail on $ED24-$ED5A.
- EnemyActionTable extent: the index window overruns, so only adjacency supports the end. Prospects are low and this is
  meaning only.
- R1-L1 CHR payload: blocked by the missing upload views (TI-004).
- Other AI-dependent Static code (enemy car animation $ECAB, EnemyWait $E9F9, bullet duck/jump hits $D3AD). Random-input
  gains were falling in round 2 (77 then 36 opcodes per 8-minute run), and each target needs its own RAM contract.

## Rejection review
Not terminal: ready leads exist. Narrow rejections only:
- Earlier shaft-fall attempts c1b-c1d. Corrected premise: the X ranges were mis-indexed. With the contract derived above,
  c1h reached the fall, so that negative result is withdrawn.
- 2P runs c3-c3c. They failed because kills are ignored inside the intro car; c3d succeeded with the corrected method.
- EnemyActionTable 80-byte extent. The domain arithmetic ((NmiCounter+1)>>1 up to 127, plus y up to 3) rules out an
  index-domain proof only. The generic data classification stands.

## Recommendation
A new disassembly/commentary cycle is warranted for ready leads R3-L2, R4-L1, R4-L2 and R4-L3. This is not a terminal handoff.
Toolkit: no new issues (analysis/toolkit-issues.md unchanged, TI-001..TI-007).
