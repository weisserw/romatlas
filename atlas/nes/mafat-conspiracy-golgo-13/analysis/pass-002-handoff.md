# The Mafat Conspiracy · NES handoff

**Terminal incomplete at pass-002.** ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown). The rounded percentage conceals four gaps. The [investigation ledger](investigation.md) gives per-bank counts. The final physical map contains 23,222 code bytes and 238,934 other classified bytes in 742 regions. File offsets include the header.

## Evidence carried forward

Pass-001 established 261,859 bytes. The [first redirect](redirect/r01-tail/review.md) proposed the bank 0 null jump slot and a bank 7 copy of actor logic. Independent disassembly accepted R1-01 and R1-02 as Static. The latter runs from file $0FE88 through $0FFAD in the $BE78 view. Four divergent operands prevent assuming the same behavior as the fixed-bank counterpart. Neither proposed interval was observed executing.

The [scenario checklist](scenarios.json) records 4,838 distinct instruction starts, including 1,723 additional starts after debugger changes. Ordinary inputs reached Paris and street action. Patched transitions exercised train, road, maze, later action, duels, scope, ending, staff credits and extra menus. No unassisted completion or ordinary debug-menu route is claimed.

The [second redirect](redirect/r02-returns/review.md) and [coordinator review](progress.md) retain these one-byte uncertainties. No leads remain ready.

| File | CPU | Why unresolved |
|---|---|---|
| $1C8AD | $C89D | The branch skips a possible stack pull. Neither exit path supplies the extra byte. |
| $1E407 | $E3F7 | A possible return follows the last raster record. The next record would overlap IRQ. |
| $1E5F0 | $E5E0 | A possible interrupt return precedes NMI. The vector selects the following instruction. |
| $1EF5F | $EF4F | A tail jump already transfers the return path. Similar following bytes serve both code and data roles elsewhere. |

Reopen only with a discriminating stack, dispatch, copy or data relationship. No useful replay or alternative structural test remained after review. See [commentary progress](../commentary/progress.md) and [remaining uncertainties](../commentary/uncertainties.md). The original ROM, captures, source, internal state and local checkpoint histories stay in the workspace.

## Verification

The internal store and portable NES map validated. The pass-002 checkpoint and [final commentary verification](../commentary/verification.json) rebuilt all 262,160 bytes identically. The [editorial audit](../commentary/audit.json) passed for 746 inventory entries and 1,239 units. NES-001 remains a suspected input protocol issue. The tested workaround supplies the full buttons array and releases with an empty array.
