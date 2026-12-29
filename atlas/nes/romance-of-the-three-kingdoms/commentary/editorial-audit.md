# Final editorial review on pass-002

The [strict audit](audit.json) covers all 2,822 regions and 800 units. The [verification](verification.json) rebuilt all 262,160 bytes identically, and the [reading copy](reading-after.asm) is current.

## What was read

- All 468 bytecode procedures: header, argument and local names, and labels against the statement comments. This compares text with text; the statements themselves come from the scripted decompiler.
- The native kernel, the interpreter, the hex-step helper and the audio module, against their instructions. After the corrections, nine procedures and the audio module were read once more against their operations.
- Not read again one by one: the remaining native routines, and the tables, texts and pictures.

## What was wrong

| kind | found |
|---|---|
| procedure headers with a wrong, inexact or incomplete claim | 24 of 468 (5%), including those listed by redirect |
| headers where only the argument notes were wrong | 12 |
| native routines with inexact text | 16 of 331 (5%) |
| fields named after another record type | `FindCastleTarget`, `BubbleSortPointers`, `AiShipSupplies` and `Master_Hostility` in several procedures |
| general or numbered branch labels | all numbered labels and most general ones renamed |

The last reading after the corrections found one incomplete header (`RecruitPersuasionRoll`) and two small omissions in other headers. Record sizes in some steps were still plain numbers. All are fixed. A few similar gaps may remain.

## What stays plain

- 21 word constants and 6 long constants of 256 or more are dice ranges, divisors and scales inside formulas. Their statement comment shows the formula. No raw RAM address is left.
- 86 branch labels are `@ReturnResult` and 85 are `@Return`. They mark shared exits. Some other labels name only the first call after them, for example `@SetCursor`.

Open meanings and oddities are in [uncertainties.md](uncertainties.md). 0x3C254 remains the weakest classification: Code by inference, with no known path to it.
