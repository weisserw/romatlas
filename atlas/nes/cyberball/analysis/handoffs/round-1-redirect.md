# Round 1 redirect handoff (attempt r1-a)

Status: COMPLETE for this redirect; ready proposals for one disassembly + commentary cycle.
Input checkpoint: pass-001 (maps/current.json == maps/pass-001.json, unchanged). No map,
state, source, ROM or toolkit changes. Classification still 100.00% (0 unknown);
proposed changes are corrections/refinements, not new coverage.
Research record: analysis/redirect/r1-a/notes.md (S1-S6 static, Experiments table);
tools analysis/redirect/r1-a/tools/; evidence analysis/redirect/r1-a/evidence/.

## Questions investigated (commentary handoff items 1-5 + L1-L4)
1. Bank 12 $903C-$9044 -> confirmed data (S1). A ROM-wide scan of every Code region for
   data operands that hit Code found this as the only real conflict.
2. Bank 11 $BD00-$BFFF -> 768 B logo nametable+attributes copied by ShowLogoScroll (S2).
3. Bank 13 $B4CB-$BF65 -> 7 page-aligned song blocks + $FF fill, bounded from SongTable (S3).
4. Bank 11 $A000-$A960 -> DefenseFormations tail (13 x 35 across banks 10/11), 256-word
   BehaviorScriptPtrs, BehaviorScripts ending at $A960 (S4).
5. No-caller static routines -> no references of any kind; structurally coherent;
   retained Static, reachability unresolved; no inline-data barrier (S6).
Additional: PlayReceiverSlots tail (bank 13 $A000-$A013), bank 15 $F745-$F998 split,
SfxScripts tiling (resolves L2), bank 5 $A749-$A7FF format (S5).
Gameplay (L1 contract): period end, halftime, final period/crane/match over/title, upgrade
offer, ball explosion, reserve quarterback, attract demo + timeout (RAM-patched =
artificial), 2-TEAM (natural route). analysis/scenarios.json has exact patches/inputs.

## Ready leads (analysis/leads.json; recipes there)
- R1-1 high: split Static code 101547..102639 -> Data 102476..102479 + 102480..102484
  (explosion tile lists), Code either side.
- R1-2 high: Data 97552..98319 (logo rows 97552..98255, attributes 98256..98319) replaces
  Padding 97772..98319 and the tail of Data 97533..97771; 97533..97551 zero fill.
- R1-3 medium: split bank 13 Data 111835..114549 into Song1-7 blocks + $FF fill (keep fill
  as Data: some streams run into it).
- R1-4 medium: split Data 90128..92528 at 90272 and 90784.
- R1-5 medium: label 106512..106531 as PlayReceiverSlots continuation.
- R1-6 medium: split 128853..129448 into two 32 B address tables, 4 B BgChrPairTable,
  528 B palettes (current BgChrPairTable label wrongly spans 532 B).
- R1-7 medium: label 102705..102802 SfxScripts (14 scripts, 98/98 bytes).
- R1-8 low: split bank 5 Data at 43024 (nametable tail note).
- R1-9 medium: commentary corrections (ShowFinalScoreScreen = HALFTIME screen; 6 periods;
  crane removal at match end; QbCondition = quarterback, reserve replacement).
- R1-10 medium: merge evidence/*.ctx.json.gz contexts; 3814 B Static code observed in 124
  regions (list: evidence/coverage-summary.txt), 0 roots outside Code, 0 misaligned.
  Mark as observed in artificial scenarios (e8 natural).
Lead history: L1 verified, L2 superseded (R1-7), L3/L4 partly addressed.

## Deferred / rejected avenues (reasons)
- Purchase branch of OfferRobotUpgrade (~100 B still static): executed up to the offer;
  buying needs a deterministic button at the offer screen. Diminishing prospect: the
  structural claim already has partial execution and a coherent contract; recipe if
  wanted: e4b patches, press A at the offer after frame ~800.
- Consumer of $F745/$F765 screen-address tables: negative evidence (no abs/indexed or
  immediate lo/hi reference in ROM); classification as generic data does not need it.
- Remaining ~9 KB Static code not executed: further random play yields small increments
  (e8 gave 338 B); no specific missing state identified. Reachability only.
- Banks 0-4 per-screen splits, banks 6-9 PCM read confirmation: readability/consumer
  detail only; read tracing impractical (TK-002, ~1 fps traced).
- Behaviour ids sharing the $F2 run ($A893-$A8EC): semantics only; no structural effect.

## Another cycle?
Yes: R1-1 and R1-2 correct wrong classifications (9 B Code->Data, 548 B Padding->Data)
and R1-3..R1-10 give exact extents, labels, provenance and corrected meanings. Not
terminal, so no rejection review is included. Next redirect could start from the deferred list.

## Housekeeping
Scratch /root/r1a_scratch removed; daemon/server stopped. Disk ~2.0 GB free.
Toolkit: TK-002 reconfirmed; no new issues (analysis/toolkit-issues.md).
