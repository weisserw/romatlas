# Pass-002 uncertainties

The [round 1 checks](../analysis/redirect/r1/review.md) still apply. Two user-authorized Manual Data entries preserve single bytes whose meanings remain unknown.

- File $199C5 in bank 12, CPU $B9B5. [SpawnExitObject](source/game.asm#L13703) selects five odd-phase heights. The [extra byte](source/game.asm#L13780) could fit a spare height, but the loader reads records elsewhere.
- File $1CFCD in bank 14, CPU $CFBD. [StartSample](source/game.asm#L10265) programs playback through $CFB0 at most for the checked records. The [extra byte](source/game.asm#L15111) lies outside that span. Playback length cannot decide where the stored stream ends.

Both bytes decode as RTS in isolation. Neither has a supported execution path. A new consumer, transfer or independent format match could resolve them. [Other interpretation limits](../analysis/round-1/commentary/uncertainties.md) still apply, including overlapping work arrays, object identities, audio instruments, graphic subjects and natural password entry.
