# Round 3 re-check of docs against code

Method: the compact view of tools/compact.py was read for every PRG bank and each doc compared with
its instructions. Fixes went through tools/setann.py and are logged with old and new text in
annotations/round3-changes.json (kind fix = text wrong or imprecise, lead = RD2-L01/RD3-C01 item,
add = extra note).

Re-checked: banks 0, 1, 2, 3, 4, 5, 6 and F, all code ranges.
Not re-checked byte by byte: table and data docs (level data, metasprites, sound streams, text),
inline notes on single instructions, ram.json and constants.json docs not named in a fixed routine.
Runtime behaviour was not tested in this phase.
