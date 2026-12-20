# Round 2 commentary on pass-002

[Progress](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [byte-identical verification](../commentary/verification.json). The [prior commentary](round-1/commentary/) is intact. Both new frozen comparisons match pass-002.

All 1,225 regions reviewed across the header and eight windows, with 1,543 code/data unit records. No deferred classified ranges. Ten new static entries include EmptyHudHandler (game.asm line 8563), ResumePlayerStatusTest (10900), ReturnProbeMiss (19768) and seven NmiJumpPlaceholder copies (first at 19090). Updated related HUD and probe mechanics. The mapper write switches away before the placeholder fetch. No new reachability claim.

[Remaining uncertainties](../commentary/uncertainties.md) include four isolated bytes, contextual fields and composite data. No new lead or toolkit finding. NES-1 unchanged. Final editorial audit pending. Continue to redirect.

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).
