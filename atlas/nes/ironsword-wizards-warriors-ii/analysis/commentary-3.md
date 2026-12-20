# Round 3 commentary on pass-003

[Progress](../commentary/progress.md), [inventory](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [verified byte-identical rebuild](../commentary/verification.json). [Pass 002](round-2/commentary/) preserved. Both frozen comparisons match pass-003. All 1,225 entries and 1,545 units reviewed. No deferred classified ranges.

New static EmptyExitAfterHorizontalStep and EmptyExitAfterTimedImage at game.asm lines 11403 and 28263 have no known callers. Documented the signed camera interval at 11410. Area 15 at 6052 excludes type $58 with stable seed. Its handler jumps directly into RAM at 30128. See [limits](../commentary/uncertainties.md) for unresolved selectors, composite fields and the two remaining unknowns. NES-1 unchanged. No new toolkit issue or structural lead. Editorial audit pending. Redirect next.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).
