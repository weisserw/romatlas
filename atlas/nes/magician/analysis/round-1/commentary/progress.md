# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001

Completed the current-source readability pass on the frozen pass-001 map and state.
[Assembly](source/game.asm) covers 16,957 canonical instructions in PRG banks
0, 2, 3, 4, 6, 7, 14 and 15. The data review covers the iNES header, PRG
tables, text, graphics references, all sixteen 8 KiB CHR blocks and the three
unclassified bytes. No source ranges remain deferred. The [review](review.json)
retains all 1,087 scaffold records. Its 1,254 distinct units include 54 overlapping
BIT entries. A unit crossing evidence boundaries appears in each affected record.
The editorial audit remains pending for final acceptance.

The principal changes are names for frame, animation, inventory, audio and
room handlers, typed actor and effect planes, board and spawn overlays, split
tables, banks, hardware ports and selected control constants. The control
labels distinguish the banked targets of identical CPU addresses. Examples
include the trigger records and alternate direction paths in ScanSpawnEdge, the shared
animation command interpreter, the shift chain in ReadCount and the short
FormatWord entry. The bank-two CheckActorMarker path executes TXA and TAY
within a single enclosing BIT. There are 17,012 starts counting both views.

Local inspection used the compact listing from [annotate.py](../analysis/r1/annotate.py),
the original discovery records, [notes](../analysis/r1/notes), [data notes](../analysis/r1/data-notes)
and review of the resulting assembly. Numeric table bases were checked against
the indexed accesses and effective windows. [Review checks](../analysis/r1/checkreview.py)
confirmed source locations and unknown inventory. The local rendering helpers
are specific to pass-001 and should not be reapplied over a changed baseline.

The initial symbolic build and the edited handoff both passed. Fresh
[verification](verification.json) reports byte identity with ROM SHA-256
64ba4e9c58243abb4b57a22758916317a26832422e6a7ff4cfb34cf0c76326a8.
[Reading copy](reading-after.asm) refreshed after the last build.
See [uncertainties](uncertainties.md) for outstanding research questions.
No structural annotations, ROM bytes or lead IDs changed.
