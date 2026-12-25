# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-001
Names reflect the shown operations. Zero-page scratch can change purpose within a routine. Shared indexed bases may describe only the first object or voice. The Mario copies in menu space retain the Mario terminology for corresponding register accesses. External calls in these copies are CPU aliases whose destinations can contain different material. No execution of those copies is asserted. Block multiplayer and demo paths, race mode and resource meanings and specific sound identities remain partly inferred. RAM code targets name their inferred interfaces only.

Redirect questions using physical offsets with header included

- At $B6B..$1FB4, compare message boundaries obtained from ShellSelectMessage and ShellStreamMessage with the flag-controlled stream at ShellLoadInlineDisplay. Check low-six-bit lengths and repeat handling separately. The $9AC region recovers flags from a stacked status. Check the inline word after each call against ShellConsumeInlinePointer.
- Bound the dispatch words following calls to MarioDispatchState ($8D4F), BlocksDispatchInlineWord ($12953) and their callers. Use state initialization and comparisons to establish selector sets. MarioCreditCoin at $BC0E compares the coin count to fifty and starts a 120-tick exit countdown. Test a single pickup with count 49 on the existing analogue, logging the RAM exit and next event.
- RacePowerOn ($3FE99) copies two pages to $0600 and $0700. Check the uploaded instruction boundaries and RAM operand replacements in RaceSetRoadPhase and RacePositionRaceHud before inferring source identities. RaceShiftProgramSelect ($3FB30) changes the lower slots. Test the window on both sides of returns. RaceDecodeCourseCommand ($3D402) and RaceReadCourseStream ($3D4C4) suggest an opcode and object split. Resolve the banked cursor origin before assigning records.
