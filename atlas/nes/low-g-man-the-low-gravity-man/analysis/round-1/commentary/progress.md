# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001 — current-source commentary complete

Reviewed the header, all 16 physical PRG banks and all 16 CHR groups, including the 1,052 code regions and six unknown boundaries. The [inventory](review.json) retains 1,349 regions with 2,095 range fragments of 1,544 named units. Checked partition continuity, names and source locations through physical end 262160. No pending current-source ranges. Final editorial acceptance remains pending.

The [source](source/game.asm) names the low and high actor dispatch, all player modes, scroll and collision profiles, audio and PPU protocols, presentation and password paths. Calls are qualified by bank for switched code. Parallel actor fields distinguish byte indices from interleaved position words. All 65 known return tables now use symbolic handler-minus-one words. See [uncertainties](uncertainties.md) for unresolved roles and redirect questions.

[Fresh verification](verification.json) passed after the source edits. The configured release rebuilt the original SHA-256 e22f7a2adda4e63ebb9f9d7f2f66c40322c1ded0c3246dd5a2eeefd2dfeb9ac1. Refreshed [reading copy](reading-after.asm). Frozen map/state match pass-001. No audit run. The local [editor notes and scripts](../analysis/r1/editor/) document this first baseline only and must not be replayed over later work.
