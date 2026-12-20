# Round 3 commentary handoff

- Status: complete on checkpoint `pass-003`; no remaining ranges. ROM classification is unchanged at 100.00% (131088 / 131088 bytes; 0 unknown).
- Source: `commentary/source/game.asm`. Reading copy: `commentary/reading-after.asm`.
- Verification: byte-identical rebuild. `commentary.py audit` passes with 774 regions and 847 units. An in-memory `archive.py` recipe from a fresh baseline restored the exact source. The archive command was not run.
- The round 2 commentary was moved unchanged to `analysis/round-2/commentary/`. Review credit was carried by physical range; 87 regions changed.

## L8
All 30 corrections are applied, with the four amendments. Map and source labels agree. Without comments, the old and new source differ only in label names.

Two places go slightly beyond the proposed wording:
- Delete, entry, board and clock-tock sounds have their own notes, as in the map, as well as the group comments on `EffectKeyPressed` and `EffectClockTick`.
- The footer and podium tiles in `DrawBoard` and `DrawColumnStrip` name the tile block they come from.

## Data parts without their own comment
255 before, 202 now.
- Topics: a topic has no single subject. It is a pack of 13 unrelated categories, and the source now says so. All 29 topics have a note naming three categories and the final category.
- Portraits: all eight have a short description, from pictures rendered from the ROM. Expressions 5-7 are for right answers and 8-10 for wrong ones. Four layouts have a note about how they are used.
- Songs: the noise parts of the board and legal songs are silent.
- The 202 left are clear from their name and group comment.

## Checker (`analysis/tools/check_commentary.py`)
Numeric immediates: 791, unchanged, 146 of them explained on the line. Raw operands, split ROM pointers, generic or address-like names, duplicate or unused symbols, and code without a purpose comment: 0 each. Eight pairs of similar comments remain, as before; each describes a different routine or table.

## Found in this pass
`Portrait1_Expression7` and `Portrait4_Expression7` are in the pointer lists, but no reaction selects them. They need more tiles than either reaction set loads.

## Markdown for the archive step to classify
The files listed in the [round 2 handoff](round-2-commentary-handoff.md), that handoff itself, this one, and:
- `analysis/round-2-redirect-handoff.md`, `analysis/round-3-disassembly-handoff.md`
- `analysis/round-2/commentary/`: `AGENTS.md`, `prompt.md`, `workflow.md`, `progress.md`, `uncertainties.md`, `editorial-audit.md`

## Open
No new question for redirect and no ready lead. Remaining unknown meanings are in `commentary/uncertainties.md`. No new toolkit issue; the TI-3 workaround is kept.
`analysis/tools/data.py` still holds old names because it builds `pass-001`; its header now says so.
