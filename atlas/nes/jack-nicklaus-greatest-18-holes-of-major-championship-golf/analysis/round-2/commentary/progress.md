# Commentary progress

## Round 2, pass-002

Current-source readability complete. [Round 1](../analysis/round-1/commentary/progress.md) retained in full. Both frozen inputs changed. [Comparison and carry](../analysis/com2/carry.py) checked the generated assembly difference, every source boundary and all unchanged views and evidence. The only changed interval is [110781,110784), PRG slots 12/13/14/15. ReturnContactFlagsDuplicate at game.asm line 11657 returns the same mask as the observed entry. Both established paths bypass this copy.

All 502 scaffold records and 787 unit records reviewed, including split records. All 131,082 classified bytes covered. Nine uniform runs and two encoded payloads retain boundary notes without separate unit names. Four explained unknowns total six bytes. No deferred classified work. Source references shifted with edits.

[Artificial ending](../analysis/redirect/r1/review.md) clarified ChooseReplayOption and AskForReplay. Compared the [statistics screen](../analysis/redirect/r1/stats.png) with ChartDestinations at 6164. The first eight destinations step down two tile rows at a time. DrawWideStats uses rows 0, 1 and 5 with offsets 0, 8 and 28 from LongestPair. DrawShortStats uses rows 2–4 and 6–7 from ClosestFeetPair, skipping the putt arrays. First-shot writers and the decimal carry at LaunchPutt support the revised RAM names. LookupTerrain at 19543 now distinguishes the unusual row high-byte comparison from the ordinary column bound.

[Fresh verify](verification.json) byte-identical, SHA-256 6990bd783ad278b804e469aaef913bd07b90f5037fc9e90cfbea2c101bbf4803. Refreshed reading-after.asm. Editorial audit pending. See [uncertainties](uncertainties.md) for redirect.

## Final editorial acceptance · pass-002

Map and state still match both frozen inputs. Reused round 2 review across the full source. Checked unit labels, direct operands, numeric suffixes, the terrain comparison and the four gaps against [redirect](../analysis/redirect/r2/review.md). Numeric object suffixes identify slots. The shared feature rejection branch also handles horizontal misses. Named it RejectTriple and traced the type and contact masks through flight, ground visibility and putt handling. Updated source locations in review.json. Lines after 11478 in the earlier handoff now fall nine lines later.

Fresh verify, read and final audit passed. Both rebuilds matched the SHA-256 above. All 502 regions and 787 unit records accepted, reading-after.asm refreshed. No editorial backlog. Structural classification remains incomplete with six bytes explained in uncertainties.md.
