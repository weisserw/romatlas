# Round 1 redirect handoff (attempt r1-a1)

- Status: **finished** (connected investigation closed; ready batch for disassembly).
- Input checkpoint: pass-002 (50.41%, 198244/393232; 194,988 unknown). Map/state/source untouched.
- Research dir: analysis/redirect/r1-a1/ (tools/, proposals.json, mapsets.json, story.json,
  msets.json, msgs.json, trav_13.json, trav_14.json, roots_b14_extra.txt, residual-ledger.txt).
- Leads: analysis/leads.json, new L008-L019 (all ready); L002/L004/L006/L007 annotated
  (L004 superseded).

## Method
Static, consumer-anchored: started from the commentary's banked consumers (LoadAreaHeader,
StartSample, DrawPpuStream/StoryScreenTable, SpecialSceneFillRow, StartMusic, SfxStart,
OpenText/PrintTextLine, DrawMetasprite/DrawObjectSprite, ProbeMoveCollision) and walked the
self-delimiting formats in ROM with python (tools in r1-a1/tools). Each family tiles its bank
contiguously and its ends coincide with independently known boundaries (FF fill, reset stub,
next family's header, observed code), which gives the extent proof.  Code: bounded static
traversal (trav16.py) from jump tables and dispatch tables with corrected extents.

## Ready leads (proposed unknown-byte gain if accepted)
| ID | What | Gain |
|----|------|------|
| L008 | Area map sets banks16 0,1,5,8,11 (row tables, cells, hi-bit plane, metatiles, metatile palettes, BG palettes, 14 headers) | ~57.9K |
| L009 | 12 PCM samples (header+data) banks16 2,3,5,6,7 | ~32.3K |
| L010 | DrawPpuStream screens: bank16 10 $8000-$B4B2 chain (30 streams, 19 via StoryScreenTable) + bank 7 $BDFF-$BEAA | ~13.5K |
| L011 | Special-scene pictures bank16 10 $BA00-$BE80 | ~1K |
| L012 | Music bank16 3 $8000-$AE14 (24 songs) | ~11.8K |
| L013 | SFX data bank16 6 $AC78-$BB47 (39 effects) | ~3.8K |
| L014 | SfxOpTable $A931 + handler code $A941-$A9BE (bank16 6) | 141 |
| L015 | Bank $0D: behaviour table is 69 words ($946A-$94F4; existing data region overshoots 30 bytes into code at $94F4), JT $8500 (35) -> ~5.8K static code | ~5.8K |
| L016 | Message ptr table (199) + text bank16 12 $803C-$ABBD | ~10.4K |
| L017 | Metasprite sets (palette + 64-word offsets + chained records) banks16 1,2,4,5,9; anim scripts bank 9 $B800-$BE82 | ~49.4K |
| L018 | Tile collision attribute pages bank16 11 $B760-$BF60 | ~1K |
| L019 | bank $0D $8000-$8480 tile data (generic), bank $0E dispatch tables/roots (~1.5K code), bank $0A JT slot $B4CC | ~2.7K |

Total ~189.8K of 194,988 unknown; residual if all accepted ~5.2K (r1-a1/residual-ledger.txt).
Recipe: `python3 analysis/redirect/r1-a1/tools/props.py x` reproduces coverage/residuals;
proposals.json = [lead, bank16, cpu_start, cpu_end, label]; physical = 16 + bank16*0x4000 + (cpu-$8000).
Code traversals: `trav16.py 13 <35 JT slots $8500+3k> <in-bank targets of $946A table>` and
`trav16.py 14 <40 JT slots $8000+3k> $(cat roots_b14_extra.txt)`; validate with map views
(context prg_banks [26,27,30,31] / [28,29,30,31]). Traversal = hypothesis (no unofficial
opcodes, no overlapping decodes, JSRs to fixed bank only hit bank-restoring JT services).

## Scenarios (artificial; see analysis/scenarios.json)
- Death/continue: stage1 snapshot, write $0067=0, $0006=$0E (EnterPlayState0E contract) ->
  PlayState 8 continue screen ("CONTINUE FROM HERE / START NEW GAME / ..."), START returns to
  play with full energy. 145 new instruction offsets.
- Boss: stage1 snapshot, write PendingCommand $0034=$33 (Cmd33_Entrance14 -> area 14, Greek
  temple) -> boss type $24 spawns in slot 3 (SpecialObject=$24), boss fight, player killed.
  519 new offsets. Boss defeat: also writing $0067=$FF and $0136=1 each step, a hit removes
  the boss (slot 3 -> $FF, music 18 -> 21). Stage-clear transition not seen in 300 frames
  (deferred: probably requires walking to an exit/event rectangle; next try from that state).
- Evidence: analysis/redirect/r1-a1/evidence/ (PNGs, logs, new-offset lists, scripts).
- Snapshots are session-only (daemon); routes are reproducible from traces/snaps/stage1.json.

## Deferred / not actionable (reasons)
- Residual ~5.2K: small inter-code gaps in banks 25-29 and fixed bank (e.g. $E6F9, $F763,
  $F908 — L003), bank13 $B7A2-$BA95 text (consumer not traced), bank13 $89AD/$8C23/$9584
  code-like fragments without a found caller, bank14 indirect sites already tabled. Need
  caller search per fragment (ordinary disassembly/L001/L003 work), no missing prerequisite
  beyond that.
- Music/SFX internal stream boundaries: not needed for code/data separation; optional walker.
- 10 unindexed PPU-stream screens in bank 10: consumer not identified (structure proven by chain).
- Bank 0 $BA16 palette and bank 4 $84BC single byte: no consumer; generic data.

## Recommendation
New disassembly/commentary cycle warranted (large, well-specified batch). No rejection
review needed (non-terminal).
