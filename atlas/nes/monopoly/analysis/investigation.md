# Investigation ledger

At initialization, no regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 • Independent structure and execution checks

No input lead IDs. Used workspace input only. See [m1.py](m1.py) for the
physical root sets and [build1.py](build1.py) for annotation, exact offsets,
aliases and trace cross-checks. Bank notation here is a 16 KiB MMC1 selection,
so selection n uses physical 8 KiB indices 2n, 2n+1 below $C000 and 14,15
above. Fixed code has no assumed lower selection. Discovery from vector entries
returned 37 candidates. Static contextual discovery on the expanded entries
used budget 5000 with first 500 reviewed, reaching its candidate bound.
Unresolved indirect exits and cross-slot targets were checked separately,
not traversed under an invented bank. The local walk stopped at JMP indirect,
RTI and RTS. No unofficial opcode interruptions or overlapping instruction
alignments on accepted paths. Static traversal never assumes a mapper write
preserves the switchable window. $FFC4 saves and restores $1C through $FFDC,
and $FFD5 transfers via the X,Y address. $C060 selects 2 for $8069 and $8054.
The frame calls through $C7DC use $1E/$20 and $22/$23, loaded by the paired
address and selector arrays at $C995/$C9F7 and $CA28/$CA64. Selector 7 skips
switching. Non-fixed jump slots start at $8008 in selections 0,1,2,5,6.
Corroboration includes 3-byte JMP stride, caller alignment, coherent bodies,
and tails back to the same state or screen routines. The local handler tables
at 0:A564, 2:83D3, 2:9CFB, 2:A06B, 5:B64C, 7:E882 and 7:F399 resolve
the otherwise disconnected clusters. Inspected siblings between these paths
for RAM read/modify/write, stack and local branch balance, calls and tail
exits. These structural contracts stand independently of actual selection.
The fixed table dispatch near F399 has mixed parameters after the handler
addresses, no claim of an exhaustive pointer array across the entire interval.

Every 16 KiB block has EA 40, JMP restart and JMP interrupt forms at the
front (fixed copy branches to initialization and full NMI), plus a matching
second EA 40, short NMI save/restore, reset, mapper calls and vector trailer
at the end. $FF66–FFF8 inclusive is identical except reset wait count 4
versus 5 at $FF82. The entry and trailer copies are code in a high-window
view, even where MMC1 reset can replace the executing bank. No assertion
that each copy executes. The separator at $FFF9 and vector words are data.

Checked consumer operands, adjacent control flow, starts/ends, pattern
runs, record stride and apparent call sites in remaining data. For example
$20 in 5:B827 onward recurs in the sprite attribute position as tile indices
and coordinates progress. Similar four-byte fields occur in 1:B290, 5:85C1
and 6:8774. 4:AF1A has a chance JSR-like sequence within packed nibble data,
without a viable routine around it. $40 in 2:935E and $07 in 5:A786 are
BIT operands, not handler starts. 7:DCFF holds 100,10,1 adjoining conversion
and digit routines. 7:DCC5 is pointed to immediately by $F2/F3 setup.
Code-like runs of repeated $66 and $99 bytes in selection 6 do not survive
the stride and control tests. Tile codes 11–36 read as A–Z in dialog records.
Kept mixed streams generic where substructure and use are unconfirmed.
The CHR span follows the 8 PRG units with no trainer and has paired planes,
recurring aligned 16-byte patterns and 257–510 distinct patterns per 8 KiB.
Classified as physical image storage independent of which tiles are used.

## Pass 001 • Structural handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

32,921 code and 229,239 non-code including 131,072 CHR image bytes. Checked
the sorted internal map for exact adjacency and no Unknown. All 281 regions
have evidence, 276 Static and 5 Observed, 27 named. Whole regions with only
partial runtime support retain Static. Structural pass complete. Editorial
review and independent classification review remain pending.

|Physical 8 KiB unit|Code|Data including image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5828|2364|8192|0|
|PRG 1|4305|3887|8192|0|
|PRG 2|195|7997|8192|0|
|PRG 3|147|8045|8192|0|
|PRG 4|5066|3126|8192|0|
|PRG 5|1679|6513|8192|0|
|PRG 6|8|8184|8192|0|
|PRG 7|147|8045|8192|0|
|PRG 8|8|8184|8192|0|
|PRG 9|147|8045|8192|0|
|PRG 10|113|8079|8192|0|
|PRG 11|3805|4387|8192|0|
|PRG 12|20|8172|8192|0|
|PRG 13|313|7879|8192|0|
|PRG 14|4633|3559|8192|0|
|PRG 15|6507|1685|8192|0|
|CHR 0–15 each|0|8192|8192|0|

[Investigation](investigation.md) records MMC1 vector and slot contracts,
local control flow, duplicated reset code and record evidence. No incoming
leads. [Scenarios](scenarios.json) and [gameplay](gameplay.md) cover Monopoly
demo, player setup, Big Boys preset, construction, own-property landing,
opponent buy prompt and patched standings. Natural paths contributed 2,729
distinct physical opcodes / 5,818 bytes. The timer shortcut contributed
437 additional opcodes / 931 bytes. Combined 3,166 opcodes / 6,749 bytes
within the static model. Analysis used traces/natural1.json, turn1.json and
artificial1.json. No aggregate drops. Capacity zero intentionally discarded
853691, 36570 and 60313 detail events respectively. A fresh deterministic
replay recovered contexts after a pagination loop was interrupted (stop at
total, not null). An early 160-frame trace hit a timeout and was discarded.
All accepted step budgets completed. No natural match completion inferred.
Additional permutations have no remaining structural target.

Baseline confirmed byte-identical. map.validate passed, saved state.json
and exported ../maps/current.json. [Pass 001 verification](pass-001-verification.json)
confirms validated [checkpoint](../maps/pass-001.json) SHA-256
bdc8b2d8d6db97163bd1759c2bb9fe00e4f43b69ce116da31ba3e3e6224a9ea8
and [source](../generated/pass-001/game.asm) rebuilt byte-identical to input
0c08c12f0c7f88f02ec6dfcdb2057ba6e43acd05870073d866c2a7f0761bdc71.
[Toolkit report](toolkit-issues.md) NES-01 is one missing feature for
controller parameter validation, no blocker. No confirmed or suspected bugs.
Next review the high-window stubs, frame dispatch, sibling handler boundaries
and mixed record evidence independently, then label and explain the current
source. Unknown complement empty. No claim of all states or hardware fidelity.

## Pass 002 • structural handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Input pass-001 with [redirect](redirect/r1-flow/handoff.md). [Independent checks and edits](pass2.py)
used immutable ROM, prior source and saved fetch sets. Static changes only.
All 289 internal regions adjacent with evidence, 284 Static and 5 Observed,
35 named. Code 32,916 and data including CHR 229,244. No unknown intervals.

|Physical 8 KiB unit|Code|Data including image|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|5828|2364|8192|0|
|PRG 1|4305|3887|8192|0|
|PRG 2|195|7997|8192|0|
|PRG 3|147|8045|8192|0|
|PRG 4|5061|3131|8192|0|
|PRG 5|1679|6513|8192|0|
|PRG 6|8|8184|8192|0|
|PRG 7|147|8045|8192|0|
|PRG 8|8|8184|8192|0|
|PRG 9|147|8045|8192|0|
|PRG 10|113|8079|8192|0|
|PRG 11|3805|4387|8192|0|
|PRG 12|20|8172|8192|0|
|PRG 13|313|7879|8192|0|
|PRG 14|4633|3559|8192|0|
|PRG 15|6507|1685|8192|0|
|CHR 0–15 each|0|8192|8192|0|

* R1-C1 verified in [4,5,14,15]. Card words $83D7/E5 point to $82AE,
  whose LDA #3 forces BNE $82B9. $83E9 enters $82B7 for utilities.
  No local transfer or saved instruction overlaps [33474,33479).
  Earlier linear ORAs conflict with CMP $82B2,X scanning X=3..0 after
  each modulo-40 advance and BIT $82B6 testing mortgage before setting
  opponent rent. Split four positions and one mask out of region 66.
* R1-PRESET verified. In [10,11,14,15] choice AND 7 and explicit 8
  index nine $B41B words. In [12,13,14,15] all match $B539+32*i.
  UploadVideoList consumes $22C4, 24 tile bytes and FFFF, then
  AdvanceVideoList reads zero pending high byte. Eight names plus
  LOAD PREPARED span [111945,112233). Fixed sample driver uses six
  fields then source pointer. Mode 5 nominal counts 3000 and 3125
  plus eight-byte headers at 105804 and 108812 meet the next records.
  Counter increments before reading, so last nominal bytes excluded.
  Loader $B7A1 independently starts at $B659 + choice*32, consuming
  28 deed entries and one of two stock pairs. Split region 173 at
  samples, lists, games and fields including four five-digit balances
  selected by eight words at $B791. No assertions of natural selection.

Both [leads](leads.json) closed unless contradictory evidence arises.
Reviewed [milestones](scenarios.json) through construction, purchase and
patched terminal result. No levels or bosses apparent. Reused natural1,
turn1 and artificial1 traces without replay. Natural 2,729 opcodes /
5,818 bytes, timer patch adds 437 / 931, total 3,166 / 6,749.
No new reachability or remaining actionable gameplay question.

map.validate succeeded. Saved state and current export match
[pass-002](../maps/pass-002.json) SHA-256
a701af49f382b035cd5f694afcb404a3b0d3c2e9b4a0ff3414e2009c3359ebce.
[Verification](pass-002-verification.json) confirms [generated source](../generated/pass-002/game.asm)
rebuilt byte-identical. [Toolkit issues](toolkit-issues.md) NES-01 controller
validation missing feature remains unblocked, no confirmed or suspected bugs.
Disk 22 GiB free and scratch 360 KiB before and after.
Structural coverage complete. Full current-source commentary and final
review pending. Replace former ORAs and mask alias, split AuctionSample
from lists, explain payloads and confirm retained labels by physical identity.
