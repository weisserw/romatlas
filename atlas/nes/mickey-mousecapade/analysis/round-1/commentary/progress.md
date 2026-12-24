# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 commentary handoff

First preparation verified the frozen map and state, both SHA-256 93dc7bb67da5dc666c11c82b38795ebf46e544cb5400b53e3bacd29bffbc2023. The [buildable listing](source/game.asm) now explains the full current source. [Inventory](review.json) covers 122 scaffold entries with 623 reviewed units including the boundary note for the one unknown. No deferred classified ranges. The 527 routine and block summaries and 736 additional branch labels span 9,013 instructions. All direct memory and control-flow operands use symbols. Separate names express RAM reuse across room and scrolling play. Named constants include buttons, motion opcodes, effect and track requests, palette and PPU controls. Dispatch tables use symbolic words, including the RTS bias.

Follow the video queue and frame ownership from ServiceNmi, the two levels of metatiles in SampleBackground, the object interpreter in RunMotionScript and the sound paths in ServiceEffects and ServiceMusic. Split address construction resolves gate and replacement art at $A030, $A0E9 and $A38D. The 32-pixel groups begin at $C779. See [limitations and redirect evidence](uncertainties.md) for the remaining audio byte and the route-record counterexample.

Fresh [verification](verification.json) matched all 65,552 bytes. The [reading copy](reading-after.asm) was refreshed after the final edits. Unit boundaries fill each scaffold range and their line references resolve to their named labels. Source SHA-256 28eb83a445e9f19706a1ae520f817f3dcc168fa2187c7e7a65c2b6c0fa5d2191. The assembly and review are maintained locally. The first-pass editing helpers and notes under ../analysis/r1 are historical working records for this exact baseline. Preserve the maintained source as authoritative. Final editorial audit pending by design.

## Round 1 — pass-001 final editorial acceptance

[Audit](audit.json) passed for all 122 regions and 623 units. The fresh rebuild matched all 65,552 bytes and the refreshed reading copy matches game.asm line for line inside its wrapper. Source 28eb83a4 and both frozen comparisons are unchanged. Every unit resolves to a commented label and the ranges fill each region. Checked 1,980 definitions for numeric aliases and suffixes. EmitType44 names the child type and PatternBank3 names the CHR bank. No renames or source repairs were needed.

Rechecked the decay tail call, command directory and ending restart against [redirect](../analysis/redirect/r1-audio/review.md). The final wait tests TrackRequest before Start. The observed restart followed an artificial track clear. [Uncertainties](uncertainties.md) now records the closed investigation. No editorial gaps remain. Classification still excludes file [0x7058,0x7059), CPU $F048 in PRG 3.
