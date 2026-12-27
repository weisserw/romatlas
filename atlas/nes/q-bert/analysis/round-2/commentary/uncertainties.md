# Round 2 · remaining questions

Fixed PRG [0,1,2,3]. See [previous tests](../analysis/redirect/r1-tails/results.md) and [pass-002 evidence](../analysis/pass2.log). Neither accepted jump changes the neighboring exits at the two residual bytes.

* File $01DE, AfterAppend. AppendRaw returns before the byte. A distinct return target would support code. A repeated storage layout could help distinguish residue.
* File $21CF, PauseGap. The sound tail exits and the resume branch bypasses the byte. A separate incoming edge or independently bounded data crossing it would matter.

Both remain blocked. An isolated legal RTS decode cannot distinguish the alternatives. No fresh structural lead emerged. RoundAdvanceTail and SoundTriggerTail have static contracts only. DemoInputs playback bounds, SymmetricPairs usage, sound phrase ownership, some shared scratch and trailer meanings remain uncertain as in [round 1](../analysis/round-1/commentary/uncertainties.md).
