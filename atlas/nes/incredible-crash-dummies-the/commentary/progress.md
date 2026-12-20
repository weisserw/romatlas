# Pass-004 commentary handoff

Both baselines changed. Preserved the entire [pass-003 commentary and acceptance](../analysis/round-3/commentary/editorial-audit.md) before fresh preparation. [Carry checks](../analysis/comment4.py) confirmed every prior physical region, unchanged assets and layout, and only four added Manual Data headers in generated assembly. All 1,471 entries reviewed across 393,232 bytes, including 1,182 code, 248 data, 32 image and nine padding entries. Checked all 1,703 unit records for overlap and source labels covering 894 distinct names. No readability gaps or deferred ranges.

Retained the reviewed symbols and explanations. Updated four [boundary notes](uncertainties.md) and their reviews. For example, [WaitForSongOrStart](source/game.asm#L10806) already shares its return between both exits. The next byte could independently return or be residue. These four unlabeled fallbacks complete map coverage by user authorization. Structural evidence still covers 393,228 bytes.

[Verification](round4-verify.json) rebuilt byte-identically. [Reading copy](reading-after.asm) refreshed. Final editorial acceptance pending.

## Pass-004 final acceptance

The [strict editorial audit](audit.json) passed across 1,471 regions and 1,703 unit records. [Review findings](editorial-audit.md) cover the carried inventory and four changed boundaries. Fresh [verification](verification.json) was byte-identical. The [reading copy](reading-after.asm) matches the current source expansion. No pending reviews.
