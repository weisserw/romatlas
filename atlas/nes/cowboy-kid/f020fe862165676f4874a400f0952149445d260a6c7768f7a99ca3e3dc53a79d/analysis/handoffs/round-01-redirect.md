# Round 1 redirect handoff (Cowboy Kid, NES MMC3) — attempt r01-a

Status: COMPLETE (redirect finished; ready leads for the next disassembly pass).

## Scope and checkpoint
- Input checkpoint pass-001 (maps/current.json == maps/pass-001.json; 2934 unknown bytes in
  95 ranges); commentary handoff gate met (commentary/verification.json byte-identical).
- No map/state/source/ROM/toolkit change. Research in analysis/redirect/r01-a/ (ledger.md,
  proposals.json, dd_hex.txt, refs.txt, gameplay-r01a.md, tools/, scratch/).
- Configured binary /root/romatlas/target/release/romatlas used via run.py serve; all my
  servers stopped.

## Findings
1. Whole unknown complement triaged: proposals.json partitions all 2934 bytes into 41 code
   proposals (1011 B) and 63 data proposals (1923 B). tools/checkprop.py checks the exact
   partition, legal decoding, terminators/fall-through and that every branch/JSR/JMP
   target lands in classified code or another proposal (all pass).
2. Code evidence is structural (Static), not reachability: sibling routines with matching
   contracts (PPUMASK stubs into WritePpuMask, DisableNmi/EnableNmi, inverse coordinate
   helper, alternate QueueVramRows entry, FarCall $12 stub), routines reading adjacent tables
   with exact index domains (25:$A3B0, 18:$8995, 18:$869F), and byte-identical copies of
   classified code (tools/dups.py: 18:$8995 ~ 23:$AF5A.., 23:$A793 ~ DelayLoop 18:$86D9,
   30:$D4A1.. ~ bank-19 SetAttributeBlock). One 22-byte object-flip helper appears four times
   (31:$F70C, 18:$881D, 19:$B4F1, 23:$ADE2), each right after the same -4 progression table.
   No classified control flow enters any proposal (tools/xref.py); word hits are coincidental.
3. L008 confirmed: bank-10 MusicCmdTable/SfxCmdTable are RTS jump tables (push word-1);
   $827C/$8287/$8422/$8711/$87C2 are handlers with the neighbours' tails (reachable by
   static dispatch).
4. Data with consumer-proven extents (L009): TriggerBoxes (16:$84E7, Tmp03 0..4),
   GalleryPositions/WalkerPositions (18:$8D99/$8E58, rand&$0F), RewardByEntry rest
   (17:$B9AC, $FF on 2-byte grid), pair-$0E far-call words (28:$8084 = FarCallTable word
   indices 66-72), pair-9 header words/pointer table (18:$8010, $8020-$80FF), card graphics
   (19:$A193-$A2C3, read via $A193/$A197 pointers and $A1A3/$A1A7/$A1B4).
5. L007 verified with no impact: only call `lda #$B4; jsr $C0AE` at 26:$8EEF, no banked call
   follows; no direct `jsr $D27B`.
6. Gameplay (artificial RAM patches, analysis/scenarios.json S15-S18): final stage (stage 8)
   start reached via the EndStageToSelect contract (Var06F4=$3F); stage-2 boss AI run via
   BossPhase=1; final room area $83 reached through entry record $A8 (16:$879E); boss not
   placed; ending not reached. Entry-record table (pair 8 $84FE + 4*entry) documented.
   A traced replay (5540 instruction offsets) hit only pass-001 Code, no unknown bytes.

## Ready leads (analysis/leads.json)
- L001 (updated): fixed-bank code proposals, 347 B + 5 B data ($F707-$F70B).
- L002 (updated): switchable-bank code proposals, 593 B (excluding L008); weak ones flagged
  (17:$B3A8, 17:$B9BD, 18:$992F, 30:$CB82).
- L008 (confirmed): 71 B bank-10 handlers.
- L009 (new): data with consumer-proven extents, 659 B.
- L010 (new): generic-data islands, 1264 B (supersedes L005; L006 resolved into L009/L010).
- L004 (updated): gameplay recipes and final-boss/ending frontier.
- L003 unchanged (optional semantic labelling); L007 verified.
Recipe for disassembly: apply proposals.json via map.annotate (code: Static, pair context
[2n,2n+1,30,31] or fixed; evidence text from ledger.md A/B/C, "no known caller,
reachability not claimed"), validate, checkpoint pass-002. Expected: 2934 B -> 0 unknown if
all accepted; the reviewer may turn weak 1-4 byte code stubs into generic data.

## Rejected / deferred
- Final boss / ending: deferred — missing fact is what normally clears PauseFlag and starts
  BossPhase in area $83 (event for entry $A8); forced BossPhase reached phase 5 without
  placing the boss. Direct entry-$A8 warp with $E5=0 crashed; BossFightCleared-output
  patch led to entry $FE/area $41 black screen. Recipe in L004.
- Real boss rooms for stages 2-7: not located (boss AI exercised in a town only).
- Semantic labels for generic data (L003) not pursued: classification does not need them.

## Unresolved questions
- Natural reachability of the unreferenced library helpers (likely linked but unused).
- Whether 1-4 byte stubs ($CB82, $B3A8, $B9BD, $992F) are code remnants or padding.

## Recommendation
Another disassembly cycle (consume L001/L002/L008/L009/L010; checkpoint pass-002), then
commentary for the new code, then redirect only for L004 gameplay/ending if desired.
