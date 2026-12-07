# Round 1 redirect handoff (attempt r001-a)

**Status: READY-FOR-DISASSEMBLY** (batch below). Not interrupted; remaining avenues are listed with
reasons under "Deferred".

## Checkpoint identity
- Input checkpoint: pass-001 (maps/current.json and analysis/state.json unchanged; sha256 checked before and
  after the runtime test). ROM sha256 c341bfb5... unchanged. Classification still 48.07% (126008/262160).
- Research directory: analysis/redirect/r001-a/ (scripts, JSON evidence, unknown ledger, proposals).

## Proposed batch (exact ranges: analysis/redirect/r001-a/proposals.json)
Each entry has phys range, bank16, prg_banks context, CPU address, category, evidence and lead id.

| Lead | Category | Bytes | Content |
|---|---|---|---|
| L010 | Code (Static; bank 7 partly Observed) | 8480 | bank 13 event scripts $9000-$B4B9, bank 14 pieces, bank 7 prologue/attract code $9140.., fixed-bank gaps |
| L010 | Inline .word args / jump table | 502 / 8 | FetchInlineWord users, FarCallReturn words; $C10C table at bank 14 $92F1 |
| L010 | Correction | 7 | region id 451 (Static Data 0x3554E+507): last 7 bytes 0x35742..0x35749 are code (bank 13 $9732 entry) |
| L011 | RAM-executed inline routines | 1447 | 34 RunInlineRamCode blocks, RAM origin $0601 = site+3 |
| L012 | Candidate code (no caller) | 232 | bank 13 $9CCE/$A8FD/$A9D7/$ADFA, fixed $D55D/$E985 |
| L013 | Data: message text | 28736 | bank 10 $8000-$BF0B, bank 11 $8000-$817F + $8200-$B1B3 |
| L014 | Data: tables | 15567 | dictionaries (bank 12 $9B01-$A2FC, bank 13 $B701-$BDE4), items bank 11 $BA00-$BD2C + $BE00-$BF36, NPC lists bank 12 $9001-$9AD6, triggers+battle records $8C00-$8EEF, map lists $8805-$89D6, 5x20 tables $8A00.., generals $A600-$BE88, soldiers $BED2-$BFD7 |
| L016 | Generic data | 1037 | bank 12 $8000-$8316, $84B8-$84BF, bank 13 $BDE5-$BED2 |

Total proposed new classification: 54972 bytes (+1037 generic) = ~56.0 KiB (~21% of ROM), plus the
7-byte correction. L015 (~5.4 KiB residual data tables inside explored gaps, consumers listed in
residuals.json/datarefs.json) is ready but not packaged as exact proposals.

## Key evidence and contracts
- RunInlineRamCode ($C4E4) + FarCallReturn ($C4FB): RAM $0601 = ROM site+3; `jsr $C4FB; .word W` resumes ROM
  at W+1 in SavedBank (observed at title screen: word $8831 -> $8832).
- Message codes: $F9 lo hi at line start = jump to script (hi<$80 -> bank 13 hi|$80, else bank 14);
  $F8 lo hi = call (bank 13 if hi<$80, else home bank). NPC record byte 3 bit 5 -> 2-byte bank-13 setup
  routine pointer, return to $E908.
- Runtime check (natural, no edits): title idle timeout runs bank 7; 20 fetches on unknown bytes all equal
  static instruction starts; 0 fetches in proposed data (obs_title_timeout.json).
- Coordinator check TK-005: confirmed that Read events include opcode/operand bytes (1147 read offsets on
  code). None of the 230 read-derived Data regions is a code/branch target or reached by static exploration;
  contents are tables/map/music/tiles. No overlap with plausible code. Separate finding: Static gap-table
  region 451 contains 7 code bytes (correction above).

## Recipe for disassembly
1. `cd analysis/redirect/r001-a; python3 labels.py; python3 explore.py -1:0 $(cat roots_msg.txt roots_npc.txt roots_misc.txt) > ex.txt; python3 gapcov.py` reproduces L010/L011 (explore_main.json). L012: add roots `13:9CCE 13:A8FD 13:A9D7 13:ADFA 15:D55D 15:E985` (explore_cand.json).
2. Apply proposals.json via map.annotate/map.load with the given prg_banks; RAM blocks per toolkit limits
   (uploaded views rejected -> Data with RAM-code rationale, or report). Split region 451.
3. Spot-check with `python3 rdis.py l <bank16> <cpu> <end>` / `ramdis.py <phys> <n>`.
4. Then run resid.py + datarefs.py for L015 residuals.

## Lead IDs
Ready: L010, L011, L012, L013, L014, L015, L016, L007 (RAM contract, runtime recipe), L006/L009 unchanged.
Superseded: L001 (->L011), L002 (->L010/L012), L003 (->explore.py), L004/L005 (->L013/L014). Resolved: L008
(targets already classified code in bank 14).

## Deferred avenues (with reasons)
- Sound sequence data 8K banks 16/17 (~12 KiB, L006): consumer format documented in commentary but the
  music header table walk was not done this pass (time/context); concrete next step: walk
  SoundCommand_LookupHeader pointers and Snd_MusicReadEvent byte format to bound sequences.
- 16K bank 9 (8K 18/19, ~14.6 KiB map/block data) and 16K banks 5/6 + bank 7 data (8K 10-15): consumers
  (MapGetMetatile $A700 block table, bank-7 code tables at $92C4/$94AF, 9-byte records) identified but not
  bounded; need record-count proofs.
- Bank 14 remaining unknown (~4.4 KiB incl. $8DB8/$8F69/$92F9 code-like residuals with data refs inside) and
  fixed-bank gaps $C217/$D0BC/$D72A/$FAE0/$FE0D: no root reached them; need caller search (indirect jumps
  through $F3/$EE/$34 vectors listed in explore notes).
- L007 runtime progression shortcut: RAM addresses identified statically; the flag order per chapter needs
  reading SetEventFlag arguments in the L010 scripts (better after disassembly/commentary of L010).
- Unknown complement with dispositions: analysis/redirect/r001-a/unknown_ledger.json (74723 bytes remain
  unresolved after this batch).

## Continuation r001-b (2026-12-04)

**Status: READY-FOR-DISASSEMBLY.** Not interrupted. Checkpoint pass-001 unchanged (map/state/ROM hashes in
analysis/redirect/r001-b/sha_before.txt = sha_after.txt). Classification still 48.07% (126008/262160).

### Combined batch (apply both files; they do not overlap each other or the map)
1. analysis/redirect/r001-a/proposals.json - 54972 bytes (L010-L014) + region-451 correction (7 bytes).
   Note: r001-a's L016 was described but NOT in that file; it is packaged in r001-b.
2. analysis/redirect/r001-b/proposals.json - 81159 bytes, 351 entries (id prefix P2-), each with phys range,
   bank16, prg_banks, cpu, category, label/evidence; RAM entries carry ram_cpu/ram_site.
   Reproduce: `cd analysis/redirect/r001-b; python3 build.py`.

| Lead | Category | Bytes | Content |
|---|---|---|---|
| L018 | Data | 59968 | map blocks 72 B (16K banks 5, 6, 7 $A208+, 12/13 $8000-$8317), world block table bank9 $A700-$B6FF, bank-9 tilesets/field CHR/graphics, bank-7 warp tables+records $8000-$9140, bank-7 prologue data $9FAB-$A207 |
| L006 | Data 12346 / table 26 / code 52 | 12424 | sound headers+sequences $8A50-$BFD7 gaps, period/mask table gaps, $854E jump tables, targets $8638/$890F |
| L015 | Data | 6368 | consumer tables (bank 7/13/14/fixed), window descriptors + WindowDescPtrLo/Hi |
| L016 | Data (generic) | 1567 | fixed $EE08-$EE78, $FAE6-$FDD2, $FE0D-$FFD7; bank12 $84B8; bank13 $BDE5-$BED2 |
| L017 | Code 331 / RAM 301 / inline 36 | 668 | window $F8 callbacks, 4 RAM blocks after classified JSR $C4E4, $A49D fall-through, $D5E0 |
| L019 | Candidate code | 164 | $C12C, $C217, $D72A, bank14 $AE23, $B429 (no caller) |

r001-b by category: data 80249, code 545, inline 38, RAM-executed 301, jump tables 26.
Combined r001-a + r001-b: 136131 of 136152 unknown bytes. **Residual after batch: 21 bytes** (7 ranges,
all ambiguous fillers with reasons: analysis/redirect/r001-b/unknown_ledger.json).

### Recipe notes for disassembly
- Window $F8 callbacks run in the caller's home bank (bank 14 except windows 39-44 -> bank 13).
- RAM blocks: RAM origin $0601 = site+3; uploaded views may be rejected (as in L011) -> Data with RAM-code rationale.
- Sound/map data entries are header/table-bounded; labels in proposals are suggestions.

### Progression (L007)
Visited (artificial): later-region castle + scripted boss battle vs Cao Pi via $60-$63 patch + battle RETREAT
(scenarios.json M-warp-late-boss; snapshot analysis/redirect/r001-b/snap_warp11_trigger.json).

### Deferred avenues (with reasons)
- Ending/credits: missing prerequisite - event flags/visited bits live in SRAM $6000-$7FFF, which
  emulator.memory.write cannot modify (TK-006); PC edits do not execute in the cooperative task context.
- Per-sequence sound parsing / bank-9 tileset sub-layout: reduced prospect - only labels would change.
- L019/L012 callers: negative evidence - no absolute, lo/hi-table or descriptor reference found; only
  indirect vectors remain, with no concrete writer identified.
- 21 residual bytes: negative evidence - no consumer, code-vs-padding ambiguous.
