# Disassembly progress

At initialization, workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no baseline, no previous checkpoint or leads.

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

## Round 1 — commentary active
Input pass-001, structural inventory checked for contiguous coverage. No lead IDs consumed or produced in disassembly. Full current source review pending.

## Round 1 • commentary handoff

Input and output structural checkpoint pass-001, unchanged.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Completed current-source readability, 281 regions / 800 reviewed units
including all PRG, CHR and header. No deferred commentary ranges. See
[progress](../commentary/progress.md), [inventory](../commentary/review.json),
[reading copy](../commentary/reading-after.asm) and the fresh byte-identical
[verification](../commentary/verification.json). Source SHA-256
e784597209d9c20b2e54f8431c41c13b60e4cf4eef733ddea0f5306fbff681c5.
No ready lead IDs consumed or produced. Redirect question
[C1](../commentary/uncertainties.md) concerns five apparent station data
bytes in selection 2 code. Check and carry changes by physical identity.
Remaining ambiguity includes clip meanings, strategy weights and mixed
payload boundaries. Editorial audit reserved for final acceptance.

## Round 1 — redirect active
Input pass-001 with verified commentary. Investigate C1 and independent structural consistency.

## Round 1 redirect complete • r1-flow

Input pass-001 unchanged. ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
[Handoff](redirect/r1-flow/handoff.md) and [leads](leads.json) add R1-C1
and R1-PRESET. Forced branch and full indexed consumers supersede apparent
fallthrough. Sample lengths plus nine cross-bank video list pointers identify
the auction boundary. Proposed 5 Code to Data and 288 existing Data bytes
refined. Accepted changes zero. Return both to disassembly for independent review.

## Round 2 — disassembly active
Input pass-001 plus r1-flow. Review R1-C1 and R1-PRESET.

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

## Round 2 — commentary active
Input pass-002. Carry round 1 review with R1-C1 and R1-PRESET changes.

Round 2 commentary completed on pass-002 (unchanged). Carried unaffected reviews from [round 1](round-1/commentary/progress.md), corrected R1-C1 and R1-PRESET and associated consumers. No new leads. [289 regions and 819 units](../commentary/progress.md), [byte-identical verification](../commentary/verification.json) and refreshed [reading copy](../commentary/reading-after.asm).

## Round 2 — redirect active
Input pass-002 and current commentary. Check closure of both accepted leads and any remaining structural conflicts.

## Round 2 redirect complete • r2-contracts

[Handoff](redirect/r2-contracts/handoff.md) on pass-002. All 289 physical
source intervals agree with state, 32,916 code and 229,244 other, zero
unknown. No proposals or map edits. Both leads remain verified. Final editorial
should clarify that score loads skip handler words and the last mortgage
penalty address coincides with the first acceptance threshold. [NES-01](toolkit-issues.md)
remains unblocked. No new toolkit findings.

## Round 2 terminal handoff — whole-ROM classification complete

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Final [pass-002](pass2.md) and [map](../maps/current.json) unchanged through
commentary, redirect and acceptance. 32,916 code bytes, 229,244 other bytes.
All 289 regions have evidence and all 819 units are reviewed. Both
[leads](leads.json) verified, no ready lead or unresolved structural
conflict. [Final redirect](redirect/r2-contracts/handoff.md) resolved the
trade score bounds. [Editorial review](../commentary/editorial-audit.md),
[final audit](../commentary/audit.json), [reading copy](../commentary/reading-after.asm)
and [verification](../commentary/verification.json) reflect those corrections.
Current map validated and both generated and commented builds match input.
Execution covered 6,749 bytes including 931 additional bytes after the
timer edit. [Scenarios](scenarios.json) document the artificial endpoint.
[Semantic limits](../commentary/uncertainties.md) remain. No claim of
full game or hardware compatibility. [NES-01](toolkit-issues.md) is a
nonblocking missing feature, no confirmed or suspected bugs. Document
selection in ../archive-options.json preserves both handoffs, plans,
prior review findings and the pass-002 summary. Only duplicate historical
instructions are omitted. No archive or publication performed.
