# Investigation ledger

## Round 1 method
1. Static bank-aware trace from the vectors through every inline jump table and object state table (analysis/tools/trace.py, roots.py).
2. Data found from the instructions that read it and from pointer trees (anchors.py, ptrs.py, names.py).
3. classify.py rebuilds the whole region list; savemap.py validates, saves and exports it.
4. scenes.py replays scenes; covcheck.py compares fetched instruction starts with the static code: 7,777 of 7,777 agree (static total 27,525). Nearly all scenes are artificial warps.

## Strength of the evidence
- All code regions are marked Static. 525 of 1,600 also have at least one fetched instruction, noted in their evidence text.
- 18 complete code fragments have no known caller (ORPHANS in roots.py). They are classified as code because they decode as whole routines; whether they ever run is not claimed.
- Generic data: 6 bytes (1:$B4C0 four bytes, 1:$B9AB two bytes). No reader was found.
- Table_* regions (414, 3,872 bytes) are known only by the instruction that reads them. Their meaning is not established.
  - Since round 2 they carry names that fit their readers; their extents were checked in redirect r1.
- Many data regions run up to the next referenced address. The start is evidenced; the end is inferred, so trailing unread bytes could be hidden inside them.
- CHR (128 KiB) is image data by its physical role in the cartridge. Individual tiles were not reviewed.

## Open questions
- Object type 65: its state-table pointer does not lead to plausible code; skipped.
  - Answered: a placeholder that no list, spawn table or type writer uses; its pointer falls on BossMirror. [r1 findings](redirect/r1/findings.json)
- $DCDC reaches a bank 4 path that does not decode sensibly in the assumed context; the tracer stops there.
  - Answered: that context does not occur; bank 6 never takes this exit. [r1 findings](redirect/r1/findings.json)
- 5:$B4E4 TileDoorBlocks: the pointed-to blocks were not split.
  - Answered: the pointers lead into metatile records of banks 5 and 2, so nothing needs a split; the label is now FloorBlockPointers. [r1 findings](redirect/r1/findings.json)
- The bank used by some radio strings is inferred from their callers.
  - Answered: the texts named by RadioTextPointers lie in bank 3 beside their reader and decode to complete sentences. [commentary source](../commentary/source/bank3.asm)
- Room number and object type of Big Boss.
  - Answered: type $3F in room $34 of area 8, second form type $40. [r1 findings](redirect/r1/findings.json)
- 5:$BACD: 64 bytes copied to $0670; purpose unknown.
  - Answered: Y, X start places of the 32 dots behind the cable car (SkyDotStart). [r1 findings](redirect/r1/findings.json)
- Routine names in names.py come from reading the code; short ones are working names for the commentary pass to confirm.
  - Answered: replaced by the reviewed names in rounds 2 and 3. [label map r2](disassembly-r2/label-map.json), [label changes r3](disassembly-r3/label-changes.json)

## Rejected ideas (do not repeat without new evidence)
- Hidden code in data: scans for calls to known routines and for legal runs ending in RTS gave only coincidences.
- 6:$ABD3 as hit points: its caller 1:$8414 stores the nibble as the object's next state.

## Round 2 (disassembly)
- 21 region leads of redirect r1 checked with separately written decoders (analysis/disassembly-r2/verify_leads.py), all hold, applied by apply.py in the same directory. One note corrected: BossMirror is indexed by heading.
- Generic data without a found reader or pointer is now separate: 6:846F (30 bytes), 6:9AF7 (2), 6:A6A7 (8), two shaft strips, two room layouts, six metasprites. "Unlisted" and "Unread" in the labels mean only that no reference was found.
- Map labels are now the reviewed commentary names. The old address-based labels are in analysis/disassembly-r2/label-map.json.
- Gameplay states $18 and $1E are not fights (see scenarios.json).
- classify.py would undo all of this. extent_audit.py of redirect r1 needs the old labels; feed it the output of structural_state.py.
- Open: does the elevator-shaft view ever read EmptyObjectList (5:88EC) with a room number that is not a multiple of 8? The list reader would then run on into the side-view lists.
  - Answered: no path found reads it at all. [r2 findings](redirect/r2/findings.json)

## Round 2 (redirect)
- Settled: 5:88EC is not read through the elevator-shaft view on any path found (all door records, area exits and callers checked; one ride traced with no read).
- Settled: 4:867A compares the area where the room is meant, so its rooms 5, 8 and 15 branch cannot run.
- Commentary checks, pictures, weakest classifications and what would change them: analysis/redirect/r2/findings.json.
- Natural play stopped in room 0:0F because the bot chose a wrong exit there, not because of a game barrier. It can resume with a corrected route.

## Round 3 (disassembly)
- Metadata only: 185 labels, evidence text and two comments. Kinds and bounds equal pass-002. Method and records: [apply.py](disassembly-r3/apply.py), [label-changes.json](disassembly-r3/label-changes.json), [text-changes.json](disassembly-r3/text-changes.json).
- Six code regions with a caller-less head: only 31 bytes in all are unreferenced, the rest is ordinary code ([fragment_heads.py](disassembly-r3/fragment_heads.py)). All 18 heads and fragments together are 112 bytes, as counted by hand in redirect r2.
- Correction: the DiverCycle records belong to the side patrol guard (type $26). Type $2B walks the watch routes. Lead r3-side-patrol-cycle.
- Text that contradicted later findings is corrected: WatchRoutePoints holds positions, not speeds; ObjectWeaponMask is indexed by type less 1; MetatileRoots and AttributeRoots have eleven words; state $1E is the cable car ride.
- Still open: callers of the 18 fragments; the role of 1:B4C0 and 1:B9AB; the look of types $12, $14, $15, $16, $22, $33, $34, $3B and $3C; what type $07 is in the story and whether type $2C is a creature or a mine.

## Round 4 (disassembly)
- Six labels only, see [label-changes.json](disassembly-r4/label-changes.json).
- Correction to the round 3 entry: the side patrol guard is object type $25; $26 is the side sentry. The map evidence was right.
- The weapon page marks its two boxes with the button letters B (fist, knife) and A (weapons); 4:AF99 draws them together with the two line ends.

## Round 5 (disassembly and commentary)
- Digits: in every font of the game tile n is the digit n-1 (evidence: [handoff](round-5-disassembly-handoff.md)). Readings of texts made before round 5 are one too high: key cards 2-9 are cards 1-8, Metal Gear 2 and 3 are 1 and 2, operation 858 is 747.
- The key card number is the equipment number plus 1; the same equipment number is the condition of a door (4:94AF). Item 12 is card 1, and its message is $02.
- 46 labels changed in the map for this reason or because they named the wrong scene; the entries above used none of the old names.
