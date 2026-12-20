# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 in progress. Verified preparation and indexed all 31,814 instructions. analysis/cindex.py and cnames.py hold the physical join and callable role lexicon. See uncertainties-r1.md for redirect questions. Remaining work at this checkpoint includes source edits, operand and block review, inventory and verification across the full baseline.

First whole-source build passes byte comparison. Edits in source/game.asm and operands.inc, supported by analysis/c*.py. All regions covered by edits, source consistency and prose checks plus review inventory and reading refresh remain pending. Preserve cedit.sha as a change guard.

## Round 1 current-source review

Covered the full baseline [0,262160). All 2,402 scaffold entries carry locations and summaries. The 3,052 review units include split routine fragments at provenance changes. Reviewed 31,814 instructions, routine and control destinations, all data/text/padding and the 16 unknown ranges. The local operand include identifies registers, stage workspaces, field offsets, computed alternatives and banked resource bases. Named 830 immediate halves of supported pointers. Changed call-list and comparison-only prose into explanations of the mechanisms, including the actor priority chains, clipping, scroll synchronization, two-plane RTS audio commands and message waits. Removed numeric region tags, including sound dispatcher suffixes. No remaining classified ranges deferred.

Checked matching source coverage of each code region, numeric naming patterns, unresolved control operands, pointer pairs and source locations. [Final verification](verified-round1.json) was byte-identical. Refreshed [reading copy](reading-after.asm). Final editorial audit remains pending. See [uncertainties](uncertainties.md) and [handoff](../analysis/handoffs/round1-commentary.md). The c*.py commentary helpers in analysis are specific to this baseline. Preserve the actual source and review records for any carry-forward.
