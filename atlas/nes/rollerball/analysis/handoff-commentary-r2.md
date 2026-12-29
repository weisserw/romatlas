# Handoff: commentary round 2

Input: pass-003, 163853/163856 classified. Classification and toolkit unchanged. Verification: byte-identical. Audit not run.

## Corrections from redirect
All seven were checked against the code and applied: 0:83A2, the $F0 cells at 4:A6B3/AA93, period over-read at 7:E45A, 4:924D, $057F, shared effect headers, bank 5 reset stub.

## Measured
| | Before | After |
|---|---|---|
| Global labels without comment | 299 of 2154 | 0 of 2151 |
| Plain numeric immediates | 2072 | 1336 |
| Named immediates | 804 | 1540 |

Bank 5 repeats bank 6 in these counts. The three labels that went away named the unknown bytes. What stays numeric is coordinates, speeds, thresholds, timers, indices and zeros.

## Defects found in the reading
- Speeds were described as magnitude plus sign. They are two's complement.
- The limits of the random bumper push are swapped in all five copies (0:87BE, 1:8735, 2:8507, 3:851C, 4:871B). New finding, from the code only.
- Wrong label at 7:C354 (the right player won there, not the left).
- Wrong or unclear comments: 7:D2B1, 7:ECE6, 7:ED39, 7:EDA5, 7:EDEE, 7:DF1D, 6:9E9E, 6:A59C, 6:A5B7, currentScreen in Match Play.

## Reading credit
See commentary/progress.md. Each review summary names its basis: read again, carried over, or bank 5 copy.

## Open for redirect
1. Can a ball reach the $F0 cells in normal play?
2. Does the swapped limit show in play? Expected: a fast ball that hits a bumper reverses its sideways speed.
