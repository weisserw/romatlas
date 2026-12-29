# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1. Prepared pass-001 and checked the frozen map hash. Traversed routines in fixed banks, gameplay, audio, scenes and enemy logic. Working annotations in notes keyed to the CPU views by 16 KiB pair, with instruction dependencies in digest.py. Baseline byte identical. Remaining integrated edits and verification span the full image [0,262160), including shared symbols, data and branch references. The two gaps at physical $1679C and $1E6E8 retain unknown status.

## Round 1 current source handoff

Reviewed [0,262160) across the header, all sixteen physical PRG and sixteen CHR banks. [Inventory](review.json) contains 751 reviewed regions and 1,495 unit fragments for 1,187 distinct named units, split at structural boundaries. All location references use [game.asm](source/game.asm). The 15,314 instructions now use symbolic control, hardware, RAM and table operands. Shared scratch aliases distinguish collision probes, animation, strip transfers and score conversion. Key mechanisms include task dispatch by stacked words, floor page streaming into collision RAM, animation command returns, rolling contact attribution, and the two channel story display. The physical pair keyed working notes are retained in this directory. The source is the maintained copy.

Current readability has no deferred ranges. Two individual bytes remain structurally unknown at $1679C and $1E6E8, with notes at game.asm lines 9651 and 20343 and [redirect questions](uncertainties.md). Enemy identities, event meanings, unreferenced table tails and natural use of the selector and mirrored resets are uncertain. Movement descriptions describe the observed arithmetic or static contracts. The selector store in the demo window writes to MMC1 hardware. The two low pointer arrays precede the two high arrays. No reachability claims added.

Baseline and both phase maps SHA256 95d4c75c8d989e4a78945db7109aacc9428f518dfcaba9f6763ee688c715caaa. After integration and branch review, commentary.py verify rebuilt identically, SHA256 3f10699d1d0b39451c80dfd0fd78ceb1205e767ae53197b159b59206839f07f9. [Verification](verification.json) and [refreshed reading copy](reading-after.asm). Region line references checked against their physical markers. Editorial audit remains pending. Free disk 20 GiB and scratch 204 KiB. [Toolkit report](../analysis/toolkit-issues.md) — no toolkit issues found.

### Handoff correction

The initial verification command also piped its console output into the same file written by the tool, leaving a trailing JSON fragment. Reran verification directly after replacing the remaining numeric condition names, including PollCourseChoice, PollForUnpause and CompareNextDirection. All ten commentary JSON files now parse. Source hash 4d82faf47a5205576068e2bbfa1be583e2b7a3da795e00760bff77ce234c53f2 matches verification.json. Rebuild byte identical, reading copy refreshed and checked against source, inventory locations rechecked. No classification or coverage change. No toolkit issues found.

## Final editorial acceptance

[Targeted review](editorial-audit.md) and [audit](audit.json) complete on unchanged pass-001. 751 regions and 1,495 unit fragments accepted. Fresh byte-identical verification and reading copy passed. All eleven commentary JSON files parsed, the wrapped copy matches the full source and both result hashes match game.asm SHA256 50ba9511d7842c1b0ebaf297db8aca5db723b23f0d1c2ca6ef9c5cf274d4d434. The two explained unknowns remain at $1679C and $1E6E8. No additional classification or execution claims. No toolkit issues found.
