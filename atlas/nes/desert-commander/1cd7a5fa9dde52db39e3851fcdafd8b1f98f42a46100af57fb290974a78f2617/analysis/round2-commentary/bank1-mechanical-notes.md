# Bank-one mechanical observations

These notes supplement nearby source comments. They do not change classification, claim natural execution, or request a structural redirect.

- Physical17893..18022 ($85D5..$8656): the nearest-candidate selector increments Work97 but compares A returned by the scorer with sixteen. $FF candidate padding supplies the usual stop; do not describe this as an explicit sixteen-count loop.
- Physical18496..18552 ($8830..$8868) and18623..18679 ($88AF..$88E7): prologue pushes X, target index, then target scratch bytes ascending. Epilogue pops target index first, then scratch descending, then X. The target byte/index ordering rotates saved values; comments do not claim faithful scratch restoration. Preserve ROM bytes.
- Physical19031..19180 ($8A47..$8ADC): source offsets WorkC0/C1 start0/2 and are never advanced in the visible loop. Only output X advances, wrapping zero-page writes. The first source X=$FF is the visible exit condition; sorting and normal termination are not asserted.
- Physical18760..18813 ($8938..$896D): distance<4 branches directly to returning status zero; it skips copying the goal. Distance>=4 returns$FF after setting the stored goal. This was checked against instruction addresses and corrected in current source/review.
