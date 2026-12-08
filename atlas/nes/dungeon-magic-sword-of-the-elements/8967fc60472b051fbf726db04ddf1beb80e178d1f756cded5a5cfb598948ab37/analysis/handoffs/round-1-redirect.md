# Round 1 redirect handoff

- Input: checkpoint pass-001 (map sha 8ffa8221..., unchanged) + round-1 commentary (commentary/source/game.asm).
- Attempt dir: **analysis/redirect/r1-a1/** (scripts + JSON evidence; no map/source/ROM changes).
- Leads file: analysis/leads.json (pass entry `round 1 redirect r1-a1`; new L-010..L-016; updated L-001..L-005, L-009).
- Status: **ready proposals for a new disassembly/commentary round**. Combined proposal resolves
  13,276 of 13,927 unknown bytes (plus 21 generic-Data bytes -> Code, 3 Code bytes -> Text). Residual 651 bytes.

## Method (all reusable, bank-aware, physical offsets)
- `rt.py` map/kind loader + disassembler; `refscan.py` every absolute operand in Code regions (no JSR/JMP/branch
  lands outside a code instruction start in resolved context; data refs into unknown listed in refscan.out);
- `disc.py` bounded static discovery from table/branch roots with explicit 16K bank, stops at existing code,
  reports conflicts; `datareview.py` re-decodes generic Data; `xref.py` byte-pattern references;
- `ptrrec.py` per-bank $8010 table targets -> constant-stride record chains; `metaspr.py` metasprite tiling;
- `proposals.py` -> proposals.json (ranges, kinds, gain) and residual.json (exact unknown complement after proposals).

## Findings
1. L-009 targets are code: 1157 unknown bytes; plus two **counterexamples to the generic-data heuristic**:
   bank3 $BA3B-$BA44 (branch from new $BA1B) and bank6 $89AE-$89B8 (SndControlHandlers[8]) are code now
   classified Data (ids 901, 955). Bank5 $BC00 = equipment -> attack/defense ($5C/$5D) routine.
2. Generic-data heuristic review (65,571 B in 403 regions, conf 0.6): any >=12-byte plausible decode keeps bytes
   unknown, so long code is not swallowed; blind spot is short code islands <12 B. All generic Data <=24 B re-decoded:
   only the 2 counterexamples + 1 unreferenced candidate (fixed $C18D-$C195). Evidence: datareview.out.
3. Unreferenced code-shaped fragments (L-011), incl. a Joy2 debug shortcut to the ending ($C237).
4. Data structures with independent extents: outdoor maps 64x64 + 64x32 (bank1 $A000-$B7FF), 144-byte pictures
   (CopyPictureToView copies $90), entrance/destination records bank1 $BC00-$BCB7, metasprites bank3 (173 records
   tile $8316-$AD90 exactly; end = first $8010 target) and bank4 ($9CC8-$9FF7), sound headers/streams bank6
   ($8DB6-$B0BB; effect-routine pointers only from code immediates) and x86/DOS residue $B0BC-$BFF9,
   area-bank view-graphics layout $81E0-$8726 shared by banks 0/1/2/4.
5. Gameplay contract (L-003 verified): entrance records give (GameSubstate, AreaId, cell-by-facing); town exits
   bank0 $BA00 give building substates 04 weapon shop, 06 item shop, 08 guild/apprenticeship, 0A inn.
   Artificial patches ($03,$95,$8A,$11=0,$9A=0 from forest snapshot) reached town 1, dungeon $80, area $89 (sub $14),
   area $40 (sub $18), weapon shop, item shop, guild, inn, and the in-code ending trigger (AreaId $8B + PlayerCell $F8
   -> GameState 5, ending text shown) (scenarios S10/S11/S13; S14 victory/level-up/save deferred).

## Ready leads (recipes in leads.json)
- **L-010** (high) code from tables/branches + $ECF5-$ECFF text fix; `python3 analysis/redirect/r1-a1/disc.py analysis/redirect/r1-a1/roots_l009.json`.
- **L-011** (medium) unreferenced code fragments; review each, Code (Static, reachability unresolved) or keep unknown.
- **L-012** (high) bank1 outdoor maps, pictures, entrance records (5484 B).
- **L-013** (high) bank3/bank4 metasprite tables/records (2486 B); `metaspr.py` reproduces tiling.
- **L-014** (high) bank6 sound headers/streams + residue (2008 B).
- **L-015** (medium) area-bank view-graphics blocks, bank0 record chain, $8010 tables of banks 2/5 (1882 B).
- **L-016** (low) consumer-anchored small tables/fills (132 B).

## Residual ledger (651 B, analysis/redirect/r1-a1/residual.json) - dispositions
- bank0 $8A3B (24), $B6E1-$B7BB (92: near LDA $B6E6,Y/$B711,X in bank-0 combat code): data-table candidates; need index domains.
- bank2 $89D4, $8A10, $9218, $94D0, $95D1, $A5EF, small PP gaps (193): inside area-bank data; next step = pointer-delimited
  records from bank-2 $8010 targets ($8A07,$8A1F,$8A67,$8D12..,$9311,$93A6..) - not stride-regular, deferred.
- bank3 $B0C6, $BC44, $BCCF, $BDC1, $BE3D (142): coordinate/figure tables near $8130-table targets ($AFAD-$B253, mixed formats).
- bank5 $80E8 (23, word table), $84AD-$857C (160): records delimited by bank-5 $8010 targets $84C0,$8518,$858C.
- bank6 $876F-$8770 (A8 1B, ambiguous prefix of L-011 fragment), $88A2-$88A4 (tail of SndControlHandlers words), bank1 $8766 (1), b7 $E469 (11).
None is blocked; they are small and should be retried after L-010..L-016 are accepted (fresh ledger).

## Deferred / rejected avenues
- Full sound-stream parse (exact per-stream ends): not needed for generic-data classification (pointer-delimited
  contiguous region); optional for labels. Battle victory/level-up and inn save (S07/S12): need weapon/gold RAM
  (gold $41?/inventory $60C0-$60C9 equipment) - next redirect can patch Equipment/gold; Boss encounter itself not visited.
- Rejection review not required (non-terminal handoff).

## Recommendation
Run a new disassembly round on L-010..L-016 (independent review), then commentary for the new code
(effect/warp handlers, story VBlank jobs, event sprite jobs, $BC00 equipment stats, sound control commands),
then redirect on the refreshed residual ledger.
