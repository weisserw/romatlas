# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 002

The ordinary fixed-bank play paths use pair 0/1 as a working interpretation. Slots, effects and message fields are reused on other screens. A descriptive field name covers its primary use. The exact scoring feature behind each channel, lamp and speech code is still uncertain. [Event selection](source/game.asm#L13119) and [zone replacement](source/game.asm#L11850) suggest a useful route through later play, but neither establishes a specific enemy or its natural trigger.

### Questions for redirect

* Track ProgramPair and both restored slots through [CallProgramPair](source/game.asm#L19705) and [HandleNmi](source/game.asm#L19803). Check the fixed calls to $A684 from [BuildAttractScreen](source/game.asm#L12363), $A690 and $A6B2 from [TickPlayEvents](source/game.asm#L18353), $D0BF and $D0C7 from [PlaceOnSurface](source/game.asm#L18884), and $AA58 from [PrepareRankEntry](source/game.asm#L13891). Under [14,0,1,15] their candidate file starts are $0694, $06A0, $06C2, $30CF, $30D7 and $0A68. Confirm entry, return and overlap before extending.
* [InvokeSpeech](source/game.asm#L14096) selects pair 10/11 with low byte zero. Check file $14010..$1402C inclusive before [CenterDac](source/game.asm#L10028) against the stored vector high byte and the token pointer. A call does not itself establish whether the whole prefix executes.
* [DispatchSoundCommand](source/game.asm#L9060) uses a bounded index into $B7A8 in pair 6/7. Inspect the sixteen vector words at file $D7B8 against return paths to the stream decoder. Check the [RAM jump](source/game.asm#L10995) separately by comparing its staged bytes and stores against the mask template in pair 12/13. Execution alone gives no ROM identity.

Reused d1/gaps.py and the phase-one bank evidence for mixed data. Descriptor heads, bitplane repeats, square tables, pitch envelopes and voice runs have useful mechanical interpretations. Interior boundaries within generic blocks and the precise meaning of unreferenced motifs remain open. No structural changes made.
