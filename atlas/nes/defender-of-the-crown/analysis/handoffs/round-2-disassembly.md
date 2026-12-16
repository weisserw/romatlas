# Round 2 disassembly handoff

ROM classification: 99.86% (261799 / 262160 bytes classified; 361 bytes unknown).

Status: **incomplete**: 361 bytes remain unknown, and all of them are L-014 unreferenced code-like fragments.

## Scope
- Restored analysis/state.json (pass-001, 489 regions) and kept every existing classification.
- Verified and annotated the ready redirect leads L-008..L-013, then reviewed L-014 with narrower claims.
- No toolkit changes and no ROM changes (sha256 7d47...1cf0 unchanged). No new gameplay runs: the existing round-1
  and r1-a1 captures were reused as evidence.

## Checkpoint and verification
- Final: **pass-003**: maps/pass-003.json (= maps/current.json), generated/pass-003,
  analysis/pass-003-verification.json: ok=true, byte_identical=true, map sha256 87935ae1206c712a782a6ee19f04a48d60eca0e87cbc5c7b30058577fb3e37bd.
- Intermediate: pass-002, after L-008..L-013 only (99.77%, 591 B unknown). Also ok and byte-identical.
- map.validate ok. The internal store is analysis/state.json (682 regions: 375 Code, 248 Data, 59 Text; 176 Observed / 506 Static).

## Per-bank counts (8K banks; code | data+text (text) | unknown)
Banks 0-19, 21, 22, 25, 29: 0 unknown (banks 0-19 all data). Bank 20: 173 | 8019 (492) | 0.
Bank 23: 1429 | 6747 (1334) | 16. Bank 24: 486 | 7659 (4257) | 47. Bank 26: 471 | 7721 (1182) | 0.
Bank 27: 542 | 7569 | 81. Bank 28: 2274 | 5886 (625) | 32. Bank 29: 683 | 7509 (410) | 0.
Bank 30: 5838 | 2322 | 32. Bank 31: 5120 | 2919 (588) | 153. The full table is in analysis/progress.md.

## Lead outcomes
| Lead | Outcome | Bytes |
|---|---|---|
| L-008 music song blocks banks 10-14 | verified, annotated Data (MusicSongData_B10..B14) | 5164 |
| L-009 shape sets 1-17 | verified (pointer tables match fixed tables; contiguous records), Data | 42049 |
| L-010 scene packages + natives | verified, 3434 Data + 336 Code (54 Observed, 282 Static 0.85) | 3770 |
| L-011 ShapeSet0 / StepDelays / InstrumentTable | verified, Data | 149 |
| L-012 title picture 19 | verified (descriptor re-read), Data; set-14 gfx shared region annotated once | 2624 overlap + rest new |
| L-013 generic candidates | verified (no fetch, no code target; consumers listed), Data | 6363 total incl. extra rows |
| L-014 unreferenced residue | narrowed: 230 B became Data ($BC1F table with a missed `cmp $BC1F,y` consumer; $F880-$F8EF $FF bitmap; bank-9 slack, data-only bank); 361 B retained | 230 |
| L-007 | unchanged (review) | 0 |
Leads consumed: L-008..L-013. L-014 updated. New leads produced: none.

## Remaining unknown (361 B; disposition: retain, L-014)
- Bank 11 $B49F-$B4AE (16): code-like, no reference.
- Bank 12 $96F4-$9722 (47): an unreferenced "PRESS BUTTON TO RESTART" routine.
- Bank 13 $A2CF-$A31F (81): condition-routine-like fragments.
- Bank 14 $9C87-$9CA6 (32): code-like, inside classified code.
- Fixed bank:
  - Duplicate RTS bytes and short fragments: $C4EC-$C4ED, $CE2F, $D1C4, $D390-$D391, $D61C, $E3C6, $E599, $E59E, $E7C0.
  - $C78C-$C790.
  - $D06A-$D07D (Q-3).
  - $F799-$F7AD (misaligned stub duplicate).
  - $F7ED-$F7EF (stub tail).
  - $F870-$F87F (stale code).
  - $F8F0-$F918 (SFX-by-index routine).
  - $F985-$F9B3 and $F9FC-$FA0C (Q-4).
  - $FFF6-$FFF9.
- Evidence: analysis/scripts/round2/refscan.py checked every classified code instruction (absolute, indexed and
  indirect operands, branches; bank-aware) and found no reference into these bytes. The r1-a1 word, JSR and JMP search
  was also negative, and no capture fetched them.

## Unresolved questions
1. Should the coherent unreferenced routines ($C78C, $F8F0-$F918, $F985-$F9B3, $F9FC-$FA0C, bank 11 $B49F-$B4AE,
   bank 12 $96F4-$9722, bank 13 $A2CF-$A31F) get the L-007 treatment, i.e. Static code at reduced confidence? It
   would be a judgement on structure only, with no entry evidence. That decision is left to the coordinator or redirect.
2. Are the stale duplicates, single RTS bytes and $FFF6-$FFF9 code or fill? The bytes are too short to discriminate.
3. Semantic labels for the generic L-013 tables (joust, strength, health and sword tables listed in the commentary
   handoff) are for commentary. The consumers are recorded in each region's evidence.

## Deferred work
- **Commentary.** The new regions need commentary, including the round-1 redirect corrections
  (TerritoryFlag57A = catapult garrison, FieldBattle_Next = occupy territory, descriptor 19 = title picture,
  bank 14 $990B Buy Army table) and the new label SwordRandomThresholds.
- **Gameplay.** The rescue-a-lady run (S-014) is deferred: it would add only Observed provenance.
- **Toolkit.** No new toolkit issues found in this pass. TI-001..TI-004 are unchanged and none is a blocker
  (analysis/toolkit-issues.md).
