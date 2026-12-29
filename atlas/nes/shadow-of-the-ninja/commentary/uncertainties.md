# Round 3 uncertainties

The [first questions](../analysis/round-1/commentary/uncertainties.md) refer to the [preserved source](../analysis/round-1/commentary/source/game.asm). [R1 evidence](../analysis/redirect/r1/findings.md) and [pass-002 decisions](../analysis/d2/review.md) establish seven static roles. Lines below refer to [current source](source/game.asm).

* R1-stub and R1-contact at lines 23850 and 23767 resolve the wrapper target and the copied contact exit. The wrapper's gameplay use and independent entry to the zero exit remain open.
* R1-effect at 16778 preserves the conflicting call from SetUpCenterEffect. The expected frame store would follow a BRK into IrqStop. The intended destination and the alternating data's internal format remain unclear.
* R1-index at 16893 advances by four. The directory stride and coordinate pair both fit. No alternate record path is established.
* R1-stack, R1-push and R1-axis at 25983, 28334 and 29100 document skipped entries. The stack path needs nested returns clear of scratch storage. Normal camera motion cannot exhaust AxesRemaining. No code was repaired.
* C1-final and C1-credits were exercised [with patches](../analysis/redirect/r1/findings.md#artificial-progression). See FinishFinalLeader, SetUpFinalEncounter and TickCredits. Ordinary victory and a complete roll remain unverified.
* Other semantic limits include the apparent seventh fan triple crossing into code, the two second-pad indexed envelope writes at 10643 and 10766, and internal boundaries of generic resource blocks. None supplies a current link to an unknown interval.

## C2-exits

The [nine Manual Data spans](../analysis/fallback.md) cover ten bytes of unknown meaning. The [prior review](../analysis/redirect/r2/review.md) found no independent entry or data use that resolved the nine possible returns or the possible NOP. Their local notes describe which paths skip them. For example, SelectGroundPose jumps to LoopPlayerPose before the last candidate and the attack path resumes at the following supply test. Manual placement carries zero confidence and establishes neither structure nor execution. No new redirect test proposed.
