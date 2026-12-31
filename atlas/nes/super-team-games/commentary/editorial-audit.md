# Final editorial review for pass-003

Accepted all 146 regions and 302 units against the current map. Every unit fits its parent interval and its source reference leads to its label. All direct subroutine calls have reviewed destinations. The only numeric label suffixes identify the four CHR pattern banks. Retained the [previous checks](../analysis/round-2/commentary/editorial-audit.md) on unchanged material.

In the [reading copy](reading-after.asm), ChangedAcrossFrames and StableAcrossFrames select the lane pair, step through three samples of each row and return opposite carry results. LoopLateRecovery retries the end marker at frame zero. Corrected the mode-zero comment to distinguish resetting frame and speed from changing TaskMotion. FinishFollower restarts at index 16 and requests exit after six loops. Course name selection preserves the adjusted event index across the first update.

Checked both stride entries through the speed sentinel retry and horizontal displacement. DecodeRun explains the packed length, direction, repeat and fill bits beside their use, including the optional stride and the effect on stream consumption.

[BypassedDriverByte](source/game.asm#L10129) records the user-authorized Manual Data exception for [[30472,1]]. DriveRacer returns before it or branches past it. The apparent pointer spans sprite fields. The byte could be a literal or an independent RTS. Its meaning remains unknown. No source ranges await review.
