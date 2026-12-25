# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 — questions for redirect

Physical ranges below are hex with exclusive ends. Source lines refer to [game.asm](source/game.asm). Table aliases describe reads even where adjacent bytes are unresolved. Recheck physical context before extending any range.

- At line 11529 LoadRace copies 112 bytes from fixed $F558 to $0080. WaitSpriteHit at 12018 calls $0083 twice. Compare file $1F568..1F5D8 with RAM after the copy and trace the entry and any later writes separately. Check whether the copied object abuts the gear tables. InstallInterrupts at 15636 sets the IRQ jump to $C6F0, a single unresolved byte at file $1C700. Check the RAM target and return contract.
- WritePauseLabel at 13441 reads eleven tiles. Check file $1D4A1..1D4AC against its exact loop, then use digit and phase selectors to separate adjacent HUD and steering tables. ReadCourseCommand at 15773 and AdvanceCourseIndex use pairs of command and boundary values. Compare the sixteen course pointers at $E846 against the FF wrap test.
- EnterPose at 10240 tail-dispatches via $B268 in 16 KiB program bank 5. Test the pose counter up to $48, branch targets and overlapping tuples before dividing file $17275..1742E. CheckPitEntry at 16101 tests strip step seven, position $66, Right, lap eligibility and race mode before setting pit state. A controlled pit test could exercise the clock and pose path.
- Compare the second possible sound program at file $1A697 with the bank 6 driver, especially self-writes and entry assumptions. StartVoice at 10894 resolves four modulation streams. Instrument semantics beyond those consumers and the intended runtime of the second program are unclear.
- DecodePassword at 1952 provides the bit widths and checksum operations for comparing the font and entry loops. No valid password round trip or natural season end is claimed. The alternate mode flag, some setup effects and shared scratch uses need gameplay confirmation.
