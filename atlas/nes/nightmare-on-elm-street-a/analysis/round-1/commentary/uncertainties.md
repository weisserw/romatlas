# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round one

C1 for redirect. Check GroundInputWords in source/game.asm, main window banks 0 through 3. Physical $3D55 through $3D5C ($BD45 through $BD4C) appears to be four little-endian input handler pointers. The preceding LDA #0 and STA preserve a set zero flag for BEQ $BD2C. Static discovery followed the impossible fallthrough. Read the two indexed table loads near $BD31, compare their four targets with IdleInput and MovingInput, and confirm the lack of another incoming edge before correcting the map. The next handler begins at $BD4D. No other unanchored fallthrough after an immediately forced zero, sign or nonzero branch appeared in the bounded load/store scan.

The two pairs before ServiceSplitFrame and RequestStreet remain unknown. See analysis/investigation.md in the parent workspace for the missing reference evidence. Test biased table reads and adjacent scene transitions before considering generic data.
