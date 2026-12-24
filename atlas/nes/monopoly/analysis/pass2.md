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
