# Round 1 redirect handoff — COMPLETE (attempt r1-a1)

- Input checkpoint: `round1-disasm-final` (maps/current.json unchanged; 96.33% classified, 9,633 PRG
  bytes unknown in 56 ranges) + round-1 commentary (current-source readability complete).
- Attempt directory: analysis/redirect/r1-a1/ (scripts, ledger, evidence). Map, ROM, source and the
  configured binary were not modified. Runtime work used scratch copies of analysis/state.json.
- Result: **every one of the 9,633 unknown bytes has an evidence-backed proposal**
  (analysis/redirect/r1-a1/ledger.json: 70 entries, exact file ranges, 16K bank, ctx, kind, lead).
  Proposed: data 8,939 B, code 694 B. Nothing is accepted yet: disassembly must review and annotate.

## Ready leads (analysis/leads.json)

| ID | Bytes | Claim | Recipe |
|---|---|---|---|
| RD1-L03 | 4,610 data | Unreachable bank tails are **stale build-buffer copies**, byte-identical to another bank at the same CPU addresses: bank1 $803A-$803F (copy of bank0), bank2 $BEFF-$BF4D, bank3 $BE0E-$BF4D, bank4 $BB42-$BF4D (copies of bank1), bank5 $BB06-$BF4D (of bank4), bank6 $B735-$BF4D (of bank5). The match starts exactly where host live content ends; copied code jumps to addresses that are instruction starts in the source bank but not in the host (bank4 0/13, bank6 0/8). | `stale.py`, `stale_targets.py`; annotate generic Data/Static "stale copy of bank N". |
| RD1-L02 | 3,470 data | Bank 2 $B171-$BEFE is the type<$10 sprite structure of DrawObject_Bank2Frames (`LDA $B171,Y`): 16 type words, 88 frame-list words, 74 metasprite frames, contiguous with no leftover bytes. | `spr2.py`; three Data regions. |
| RD1-L01 | 570 data | Bank 0 $A6FC-$A947 is fully covered by sound tables: periods, channel bit/mask/type, vibrato 8x16, envelope 9x16, volume scale 16x16. The last table ends at SndStopAll $A948. | Annotate the sub-tables listed in the lead. |
| RD1-L07 | 573 code | 34 unreferenced code fragments (frag_check.json). Each decodes cleanly, fills its gap exactly, and all 31 external targets land on known instruction starts. They include sibling idioms, dead else-branches, a screen-space metasprite writer $D226 and a demo-input recorder $F67A. Only two indirect jumps exist (dispatch and far call), so these have no entry under the known contracts. | Review per fragment; Code/Static marked unreachable. |
| RD1-L06 | 215 data | Small tables with known consumers (index range = gap size) plus the attract-demo script $F57A-$F615 (78 pairs). Includes the non-code run 3:$A162-$A16B, which has no consumer. | Annotate each range with its consumer. |
| RD1-L05 | 121 code + 16 data | Two bank-1 dispatch tables cut short at a $0000 entry. StoryScreen_InitTable $9971 has 9 words (entry 7 = $9BAD, entry 8 = StoryState_End) and ends at handler $9983. CutS1_InitTable $ABF4 has 6 words (entry 5 = $AC90) and ends at handler $AC00. **$9BAD was observed through normal button input**: Select at story state 4 (S13). $AC90 ran only in an artificial test (S14). | Extend the tables (relabel generic data $997B-$9982 and $ABFA-$ABFF), add roots, Code $9BAD-$9BEE and $AC90-$ACC6, Data palette $9BEF-$9BFE. |
| RD1-L04 | 58 data | Bank 4 password letter tables $BB08-$BB24 / $BB25-$BB41 (29 entries each). | Two Data regions. |
| RD1-L08 | 0 | Commentary corrections. PlayerState $0C is the natural item pick-up crouch (written at bank 3 $8A25 and $8ACA), not just a debug state. Also: the stale-fill explanation, the demo recorder, and the R1-L08 bank context. | Next commentary pass. |

Superseded/updated: R1-L01..L07, L09, L10, L13 (history appended); R1-L08 deferred; R1-L11/L12 open.

## Gameplay progression (analysis/scenarios.json S13-S16)
- S13 story scene 7 reached naturally (Select skip). S14 stage-1 cutscene part 5, artificial.
- S15: boss/event tour of 9 rooms by EntranceIndex patch ($71, $29=0, $74=1). Each one played its boss intro and fight, and most then switched to boss dialogue. Slot-0 boss types seen: $0A, $08, $16, $0C, $11, $13, $15, $17, $18.
- S16: ending reached artificially. In room $21 the final boss is type $18 (21 damage stages); its last stage spawns the flying form, type $1B. Killing that form led to NmiMode 8 (ending dialogue with Emily), then staff credits (MainMode $0A).
  Patch recipe in analysis/redirect/r1-a1/exp4_ending.py. Natural boss play remains undone (not needed for classification).

## Recommendation
**New disassembly -> commentary -> redirect cycle.** The ready batch would bring classification to 100% if accepted. The final editorial audit and byte-identical verification are still required after that. No further redirect work is pending on unknown bytes.

## Deferred avenues (with reasons)
- R1-L08 (fixed-bank calls into the switchable window with the bank taken from $65): no unknown byte depends on it, because every bank JMP-table entry is already a root. It only affects commentary cross-references.
- R1-L10 remaining weak table ends: each is followed by words that are not code pointers, and no unknown bytes depend on them.
- R1-L12 meaning of the large generic-data areas: these bytes are already classified, so this is semantics only.
- Natural trigger for cutscene part 5 ($CC=5) and natural boss play: these are reachability and semantics questions, not classification. The recipes are recorded in S14-S16.
- Possible weak spot for review: RD1-L07 rests on structural evidence only. If disassembly rejects any fragment, it should stay unknown with that fragment's specific reason; the rejection must not be applied to the whole batch.

## Notes
- Scratch files in scratch/r1-a1/ can be thrown away (state copies, raw frames). Cited captures were copied to analysis/redirect/r1-a1/evidence/. Do not reuse scratch/r1-a1/snap_story_after_select.json: it came from an interrupted run and its contents are uncertain.
- Toolkit: TK-003 got a measurement note (traced stepping is about 7x slower, and one traced step stalled once under contention; not reproduced). No new issues.
