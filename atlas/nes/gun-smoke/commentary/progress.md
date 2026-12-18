# Commentary progress

At preparation, the verified baseline had all semantic review entries pending.

## Round 2 handoff — pass-002

Completed readability for all 651 regions and 859 physical unit records, covering 19,400 code bytes and 111,688 non-code bytes. No unknown or deferred ranges. The [round 1 tree](../analysis/round-1/commentary/) predates this fresh baseline. The [carry check](../analysis/carry2.py) matched unchanged physical spans and phase evidence, checked each unit partition and code view, and refreshed source locations. The source inventory has no remaining raw direct address operands. Final editorial audit is pending.

In [game.asm](source/game.asm), see FourthActionReturn at 3602, Stage5EntryColumns at 4135, the profiles and split pointers starting at 4143, and FinalGaitReturn at 4500. QueueSelectionDigits at 2228 explains the overlapping branch. ScrollCredits at 2638 distinguishes per-frame queuing from row selection. ApplySecondPhase at 4631 and ClearArenaSignal at 11241 describe the second encounter. Prior audio, actor and scheduler reviews remain in place. See [evidence limits](uncertainties.md).

[Verification](verification.json) rebuilt byte-identically against the original SHA-256 4ad9629a2bacc158a7f50975869c7dfe533567ae399a5bdc5df2240286df259f. Source SHA-256 89c3d61d46e8dfd710f4451b95c7815c443256d2c21b4b8c840d347e170b2e7a. Refreshed [reading copy](reading-after.asm) SHA-256 29589a48f2ffb2a39bcb4d0f559f28844be37495ae2cb2e24756b72dc49fb92c. Map and state match pass-002. No toolkit issues found in this phase.

## Final acceptance

The [editorial review](editorial-audit.md) supersedes the pending status and intermediate hashes above. The heading note and service evidence are current. [Audit](audit.json) and [verification](verification.json) passed with 651 regions and 859 units. The reading copy was refreshed.
