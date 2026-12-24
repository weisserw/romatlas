# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 redirect question

File $003F + n × $4000 for n from zero through seven remains unknown. All eight bytes equal $40 immediately following the reset jump. The vector IRQ words target the fixed return at $C16A. The reset copies' first three polling branches stay in the entry mapping until the mapper reset. The later jump selects $C030 and cannot enter $C02F by ordinary fall-through. A meaningful remaining test is whether independently bounded interrupt or reset layouts require a one-byte return slot at that particular point and distinguish it from a layout trailer. Compare low-window uses separately.

In particular, see BeginTrial, Rebound and TryAnotherAxis in source/game.asm. The apparent $802F,X read starts from four attempts, decrements before loading X and exits when zero, yielding indices three through one. In the common pair the first referenced byte is therefore $8030. The other reflection paths also start at or above $8030. This excludes the biased operand as positive evidence of data at $1803F. It does not establish an instruction. No new structural classification made.

Stage script selection, equipment names, individual sound cues and some sprite identities remain interpretive. Labels follow stored state, update mechanics and hardware effects. Packet and music subrecord boundaries beyond the documented lookups remain open. The NOP sequence in the common pair has uncertain timing purpose. Similar stage implementations and indirect targets support static explanations without implying all callbacks execute during play.

## Round 1 resolution of the redirect question

[The redirect review](../analysis/redirect/r1-reset/review.md) tested interrupt frames, low-window uses and alignment analogues. No independent return contract or discriminating padding pattern emerged. All eight bytes remain unknown.
