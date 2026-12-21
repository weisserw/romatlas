# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* DefaultPulseOne, DefaultPulseTwo and StartPulseTwoNote have register setup and exits matching the paired writers. The static caller scan found no direct transfer to the longer entries. Keep their alternative-entry interpretation separate from any assertion of execution.
* The zero before HeightLimits lies outside the 120-byte card sprite copy and the five-entry height scan. No more specific purpose emerged. PulseSweepOne selects its eighth byte once on entry and repeats the first seven. PulseSweepTwo uses the next instruction as a seventh value on wrap.
* The two wave latches initialized alongside grabTarget lack a clear reader. The last extra zero in each speed column also lies beyond ordinary movement indices. Preserve these bytes and writes.
* Bubble, grabber and pursuit names describe inferred behavior from positions, timing, target checks and control effects. The script names indicate apparent demonstration subjects. Exact original artwork terminology is uncertain. Direction selection in AimFromRest uses slot parity even in solo play, while ChoosePursuitPlayer checks player mode.
* No structural change proposed. Existing investigation records cover the dual-use opcode and adjacent data. Further reachability checks would need evidence of another entry route.
