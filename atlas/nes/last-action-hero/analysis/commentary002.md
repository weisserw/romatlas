## Round two commentary

Pass-002 readable across all 32,298 code bytes and 229,860 classified non-code bytes. All 951 ranges reviewed. The two possible stranded returns at physical 63259 and 124323 remain explicitly unknown. No deferred classified ranges. Editorial acceptance pending.

[Reading copy](../commentary/reading-after.asm) and [symbols](../commentary/source/names.inc) include MoveByPhase fractional movement, TestWalkerContact hit gating, bank-specific stage transfers, linked sprite poses and the four-page raw screen. [Inventory](../commentary/review.json), [progress](../commentary/progress.md) and [uncertainties](../commentary/uncertainties.md) retain the remaining interpretation limits. Prior commentary preserved under round-1/commentary.

Fresh verify matched SHA-256 2a95d084dd26cedbaa915d489be44a0cc53f56cb19315f2e0734cb8c7dedbcd1 and read refreshed the listing. No map changes or lead IDs consumed.

## Final acceptance after redirect 002

[Audit](../commentary/audit.json) passed with 951 ranges and 1,257 units. The action table fixed the start of TravelRight, removing a spurious inventory split. Corrected its layout names, column counts and signed wave period. Added motion and action constants and tightened branch names. Fresh byte-identical verification and reading refresh passed. [Final progress](../commentary/progress.md) supersedes the earlier pending editorial status. The map remains incomplete at the same two bytes.
