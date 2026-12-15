# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 in progress

Prepared from pass-001b, initial verify byte-identical. Reviewed the 9,407 instructions in physical PRG banks 0, 1, 30 and 31 using analysis/c1/look.py. The units, vars and branches files there record the current names and interpretations. Applying them to source and reviewing data next. Inventory and handoff verification pending.

## Round 1 complete for the current source

Reviewed all 956 scaffold entries and 892 distinct units, comprising 475 code units and 417 data structures. Spanning units share their full physical span and label location across the affected scaffold entries. The 9,407 instructions occupy 21,395 bytes, with 1,317 named control-flow points including callback continuations. The source names RAM, PPU/APU registers, mapper write aliases, object fields, command values and the two patched RAM stubs. See game.asm lines 2457 (music), 3648 (save), 7572 (interpreter), 11226 (bank selection), 12328 (object decoding), 13112 (walk zones), 13924 (line stepping) and 14961 (monitor).

Room descriptions include dimensions, object counts and both hook offsets. Script descriptions identify the first encoded command, sound descriptions distinguish scores and effects, and compressed graphics include expansion lengths. D1 directory, format and boundary evidence is retained. No classified ranges deferred. The six unknown bytes have source notes. See uncertainties.md for the empty string lead and limits. This review changes no structural map or execution claims. Final editorial acceptance remains pending.

The final configured commentary verify returned byte_identical true, source SHA-256 e654395ac7a6a1ada572155f652863b851e422a389a6dd0be053e5196147f744. The read command refreshed reading-after.asm. Inventory checks matched every original scaffold identity, all unit label locations and the full code byte count. No audit run. The analysis/c1 files are local round-one working records tied to this exact baseline. Preserve subsequent source edits independently.
