# Investigation ledger

At initialization — No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 • Rambo NES • incomplete

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

One physical byte remains unresolved, despite rounding. [Internal map](state.json) has 522 evidence-bearing entries, 69 labels. Editorial review pending. Counts below use disjoint physical intervals including header, and group image/text with data.

| PRG 8 KiB bank | Code | Data | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0 through 9 each | 0 | 8192 | 0 |
| 10 | 4300 | 3892 | 0 |
| 11 | 0 | 8192 | 0 |
| 12 | 76 | 8116 | 0 |
| 13 | 7926 | 266 | 0 |
| 14 | 7826 | 365 | 1 |
| 15 | 6582 | 1610 | 0 |
| Total | 26710 | 104377 | 1 |

The [baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) both rebuilt byte-identically. map.validate succeeded before save and export. [Current](../maps/current.json) equals [pass-001](../maps/pass-001.json), SHA256 374415b0cef20891ae4cb3441e176604adb002df5eef0bcb8582ebfc0dafebaf. [Generated assembly](../generated/pass-001/game.asm) has no generation diagnostics. Input SHA256 remains b9c0530abaad9ab98a714f03aa5aa2e135fed82f2f2f990da62d9e9505e78cb3.

Execution is separate. [Routes](scenarios.json) and [gameplay notes](gameplay.md) document the title and both choices, mission-code entry, natural prison briefing, helicopter landing and movement at base, RAM-assisted water area, final helicopter fight, return and closing scene through THE END. Trace windows yielded 3763 natural starts spanning 7766 bytes and 4805 edited starts spanning 9858 bytes. Union 5617 starts spanning 11581 bytes. Aggregate drops zero. Detail intentionally discarded, see d1/*.summary, physical contexts in d1/*.ctx. All starts also fit the independent static graph. Observed annotations represent natural instructions only (7760 bytes after selecting the longer view at overlaps). Edited execution carries no natural reachability claim. No inherited leads. [Toolkit report](toolkit-issues.md) has one confirmed input-parameter issue, NES-01, worked around with complete button arrays. No blocker.

Redirect question is physical $1C4CA, CPU $C4BA in bank 14. The $C4B6 scene call returns to $C4B9 RTS. A second $60 follows before a separately called routine at $C4BB. No direct edge, trace hit or literal $C4BA word found. The other fixed-bank double RTS at $D71D/$D71E has explicit conditional branches to the second return. Test for a computed or stacked return convention, or evidence of a separate stub or boundary byte. The one-byte decode and adjacency do not distinguish these. No need to replay routes without a new discriminator.

### Structural review and handoff

[d1/check.py](d1/check.py) and [discovery summary](d1/discover.json) supplement the validated $C000 reset/IRQ and $EE55 NMI discovery (43 candidates from those roots alone). [Recursive traversal](d1/scan.py) uses ROMAtlas opcode lengths, direct branch/call/return contracts and explicit indirect handlers. [Reference review](d1/refs.py) lists inline gaps and their consumer operands. [Map decisions](d1/map1.py) record exact data bounds and evidence. These are historical scripts, do not rerun the annotation script over later work. The interim state was refined with natural traces before the checkpoint.

* UxROM CPU $C000+ fixes banks 14/15. $C2B1 selects a 16 KiB page via $0144 and identity writes at $C2CF. $C4AE selects 5 before JSR $8000 (10/11), scene interpreter $81C4 doubles opcodes and dispatches via $8A74. The 42 words end at the next drawing routine. Handlers use script state and converge on $81C4. Main logic restores page 6 (12/13), including $C568 and $C6B6. $DE83 calls $9FB4 which loops eight actor slots, unpacks state then dispatches via $A423. 64 entries match the mask and next routine. Type zero is fixed $E7F1. Fixed $E069 loops twelve smaller slots and dispatches via $E39C. Its valid-looking 31-word sequence ends at the next established code block. Handler paths operate on prepared slot fields and rejoin iteration or call common motion routines. These contracts resolve indirect and cross-window uncertainties locally. No inference of all selectors in use.
* Direct traversal found only official opcodes and five deliberate overlapping decodes. Physical $14E7D and $1C294 begin absolute LDX skipping an immediate controller address load, $1CD88, $1CE65 and $1F11A begin BIT skipping an immediate nametable address load. In each case a branch also enters at +1. Preserve both meanings in commentary, count the bytes once. No other overlaps. Trace-start union added no structural bytes outside static closure.
* Data checked at directory/code ends and in 1 KiB windows, with page-level references and finer targeted reads. Pages 0/1 each have two indexed pointer directories at $8000 and $8040. $CBC0 masks and splits the selector, $CC1A/$CC66 consume the two streams. Packed motifs change to note-duration records at the lowest music origins $B26C and $B08D, supported by $C173 and $F590 indexing plus $FF tails. Pages 2–4 contain aligned CHR pattern data. Page 6 lists at $8400 and $8500 jointly with the extra scene list at $8600 account for 62 of 64 background page IDs and 125 of 128 sprite page IDs. Remaining pages share bitplane structure. No selection inferred for gaps. $CB1D and $CB8C copy to the two pattern tables. Page 5 dialogue commands, encoded lines and graphics follow the script interpreter. Page 6 room arrays, page lists, packed fields, record offsets and delimited runs terminate immediately before $9FB4. Individual actor records and unselected graphics remain open to semantic refinement. Inline gaps bounded by code have indexed data consumers, except for the unresolved return. Named tables and labels are subject to commentary review.

## Round 1 redirect on pass-001 • incomplete

[Exact ledger and rejection review](redirect/r1-return/review.md), [audit results](redirect/r1-return/results.txt), [leads](leads.json). No incoming IDs. Added r1-return-entry and r1-boundary-data as blocked history, none ready. Proposed 0 bytes, accepted 0. The remaining physical $1C4CA in fixed bank 14 ($C4BA) could be an extra return or a boundary byte. Known stack flow balances, directory domains provide no target and the inventory lookup would require an unsupported index. No further productive discriminator identified. Prior per-bank totals and execution coverage unchanged. No new gameplay or source changes. [Pass-001 verification](pass-001-verification.json) retained. [NES-01](toolkit-issues.md) remains one confirmed bug with workaround, no new issues or blockers. Pending coordinator review.

## Pass 002 • Round 2 disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

This count includes the user's batch exception. Structural evidence still covers 131,087 bytes. Before editing, independent interval checks of the saved state and exported map both gave exactly `[[115914,1]]`. Only physical [0x1C4CA,0x1C4CB), fixed PRG bank 14 at CPU $C4BA, received generic Data via map.annotate (Manual, ID 663, confidence 0, unlabeled, unknown meaning). The [prior review](redirect/r1-return/review.md) found a balanced scene return at $C4B9 and a separate transition at $C4BB. Dispatch and inventory checks could not distinguish an extra RTS from a boundary byte. Both [leads](leads.json) r1-return-entry and r1-boundary-data remain blocked as structural hypotheses. No new research, gameplay or reachability claim. Execution coverage remains 11,581 distinct bytes.

| PRG bank | Code | Data including fallback | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| 0–9 and 11 each | 0 | 8192 | 0 |
| 10 | 4300 | 3892 | 0 |
| 12 | 76 | 8116 | 0 |
| 13 | 7926 | 266 | 0 |
| 14 | 7826 | 366 | 0 |
| 15 | 6582 | 1610 | 0 |
| Total | 26710 | 104378 | 0 |

All 522 prior regions match pass-001. The 523 regions are disjoint and cover the file. Internal validation passed before and after annotation. Saved state, [export](../maps/current.json) and [pass-002](../maps/pass-002.json) share SHA256 f90cd7596547cf4510b7a7354d56a7bc0896bee4d6d50444a7d50036a1e14c6b. Portable validation passed and the [fresh assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json). [NES-01](toolkit-issues.md) remains a confirmed bug with a workaround. No new issues or blockers. Commentary should retain the explicit uncertainty when updating to pass-002.

## Pass-002 conclusion

Redirect closed without a new lead. The [terminal decision](handoff.md#round-2-terminal-decision-on-pass-002) retains the user-authorized one-byte exception and prior rejection reasoning. The [strict editorial audit](../commentary/audit.json) and byte-identical rebuild passed. No unresolved editorial work remains.
