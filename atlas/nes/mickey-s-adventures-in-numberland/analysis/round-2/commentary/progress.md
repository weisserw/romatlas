# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 handoff on pass-002b

Both baseline digests changed from 214ec451 to fd568531. Preserved the complete previous commentary in [round-1](../analysis/round-1/commentary/) before preparing a new baseline. Carried physical annotations after comparing lengths, kinds, evidence and views on all 666 previously classified intervals. The [source comparison](../analysis/c2/check.py) identified 12 prior intervals with dependency or prose changes. All others retained their listing verbatim. Rechecked aliases and mapper continuations, including the puzzle writer, stage drawing, map label transfer, script motion tables and sample interrupt vector.

Reviewed the entire physical span [0,262160). All 743 entries have explanations and locations, with 937 unit slices for 540 named routines and structures. Covered all 10888 instructions (24687 bytes) and 237469 classified non-code bytes, including 4229 newly classified bytes. All four residual singletons have [uncertainty notes](uncertainties.md). No current readability work deferred. Classification remains incomplete and editorial acceptance pending.

Fresh [byte-identical verification](../analysis/c2/verification.json) against d59b3a0f87643d55878e232a1981455a9a039328bdb9a29ac4e848c5187f9dac. Refreshed reading-after.asm. The local analysis/c2 aids describe this pass only. Preserve reviewed source and compare dependencies before any future edits.

## Final editorial acceptance on pass-002b

Compared both frozen inputs with the live files. Reused the complete physical review and [terminal redirect findings](../analysis/redirect/r2/review.md). Checked numeric operands and names, source boundaries and short routine explanations. Replaced numeric branch tests with their conditions or outcomes, shared exit, actor and flag constants, and explained the probe stride, priority changes, carrier arithmetic and display transfers. Numbered pattern banks identify CHR order. No editorial work deferred.

[Final audit](audit.json) passed for all 743 regions and 937 unit slices. Fresh rebuild matched all 262160 bytes and the audit refreshed reading-after.asm. Structural coverage remains 262156 bytes. The four singletons and unresolved game meanings remain as documented in [uncertainties](uncertainties.md).
