# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 redirect questions

* Bank 7 animation directory from bank 14 DecodeAnimation uses split pointers at $849D/$84C0 and command vectors plus command sizes at $F3ED/$F431/$F475. Test reachable script lengths against the three formats and stack convention of FinishCommand. Zero frame and high-bit command have different continuations.
* In bank 6, EvaluateCommand uses $A061/$A083 and SkipCommand uses $A0A5. Check whether all opcode lengths agree with Y progression including conditional nesting. Bank 12 DispatchDuelHit and bank 13 DrawUpright use unrelated tables despite overlapping CPU space.
* Check map descriptors in bank 1 from BindStageMap, then distinguish the selected map bank from the graphics bank. Map cell updates and spawn records have different strides.
* UpdateSound in bank 9 uses six voices with two priority slots. Test sequence pointers, pattern offsets, instrument stride eight and duration selectors independently. Inspect DMC start and length tables at $8B00 and $8B0F in bank 14 before interpreting candidate samples.
