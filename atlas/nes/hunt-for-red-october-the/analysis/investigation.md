# Investigation ledger

## Method
1. Recursive trace from vectors, IRQ handlers, the 47-entry far-call table and all dispatch tables, tracking the $A000 bank (tools/trace_static.py).
2. Object scripts parsed with the interpreter contract at E:8C29 (tools/scripts_parse.py).
3. Level, sprite, hitbox, palette and nametable assets walked from the bank-F directories (tools/data_parse.py). No walked objects overlap.
4. Each remaining gap was listed, decoded and checked for references, then entered by hand in tools/tables_hi.py or tools/build_map.py.
5. CHR rendered and inspected in full (tools/chr_sheet.py).
6. Gameplay traces compared with the static map: no fetch fell outside Code.

## Corrections made on the way
- Script opcode $93 restarts the script at state $0776, so it ends a script. Treating it as fall-through had swallowed E:935B-9370; the fix removed the only parser conflict and changed nothing else.
- 9:A000 is the story page and 9:A204 the copyright page (seen on screen). D:A30C is the staff credits page.

## Weaker claims
- 25 routines plus three single RTS bytes (A:A74D, D:A6DA, D:A75D) have no known caller. They are classed as code from clean decoding between known neighbours; the RTS bytes rest only on the same pattern seen in front of eight referenced routines. Reachability is unresolved.
- Generic data with no known consumer: 9:B5A0 (12), C:B826 (9), E:935B (21), F:E8D2 (5), 2:DBBF (6), stray script bytes A:AF57, A:B253, B:B243, B:BBBB, C:B694, C:B9DA.
- Alternate collision pointer tables (2:D73E, 8:C88F, 8:CF11) match the used layout, but the directory selects the null list.
- Trailing $FF runs are padding candidates; their purpose is inferred from uniformity.
- Labels of object callbacks and 78 `sub_` routines are positional. Names for boss and weapon tables follow the code that reads them and were not all checked in play.

## Evidence
analysis/evidence/executed-contexts.json, analysis/evidence/gameplay-log.json, analysis/evidence/frames/. Logs omit snapshot loads, so replay with the drivers in analysis/tools (run_dock, run1-run6). run6.py gained terrain repositioning after the Dock run, so Dock's recorded steps come from the version without it.

## Later corrections
- E:935B-936F is no longer without a consumer: it is the frame pointer table of object type 15 (`no_object`) and its two sprite frames. Entry 15 of the frame table directory (F:F417) points to it and build_metasprite was seen reading it (redirect/r1-behavior/evidence/no-object.json). The classification as data does not change. In the commentary source the labels are `no_object_frame_ptrs`, `no_object_frame_0` and `no_object_frame_1`.
- 9:B5A0 (12 bytes) is `metasprite_steps_unref` in the source. The warship spawn table, whose last two columns have no reader, is a different one at 9:B971.
