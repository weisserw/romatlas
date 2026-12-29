# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

- The unknown [0x6810,0x7B97) resembles Reset through the audio interpreter. Compare instruction starts and in-bank targets under the candidate upper pair [2,3]. Check embedded data separately, especially duration and pitch references. The vector-like tail does not imply a normal boot there.
- The unknown [0xCB4B,0xCB4C) precedes DisplayRoundPoints. An incoming A could be transferred to Y, but the visible body overwrites Y. Compare nearby score wrappers and test independent target evidence before assigning a role.
- Intro marker, preview, alternative bounce and the long digit roller have mechanical entry descriptions. A normal caller is unclear. SoundData has recognizable streams but their individual bounds and use of extra voices are unresolved. CHR units describe storage and format only. See the [investigation](../analysis/investigation.md) for reference and boundary checks.
- Preserve unusual writes when porting. AddOverallWord folds a carry into the middle byte. FirstPizzaFault clears the second score. RelativeGate writes the low gate byte twice. These are observations about the listing, with no assumption about design intent or reachability.

## Pass 002

- The first pass's engine question is resolved structurally by [R1-ENGINE](../analysis/redirect/r1-pair/handoff.md) and [independent decoding](../analysis/r2/result.txt). [AltReset](source/game.asm#L1262) starts the static upper view. MMC1 reset can remove it immediately. The pattern writes target CHR ROM on this board, and request selector six puts a service list at the directory address while playback selects five. No natural use, particular original board or playable range is inferred.
- [R1-SEPARATOR](source/game.asm#L7257) remains unknown. The [wrapper and indexed-read checks](../analysis/redirect/r1-pair/handoff.md) bound but do not explain the byte. Revisit if an independent entry, data consumer or record boundary distinguishes it. The alternate engine comparison provided no such evidence. Other pass-001 limitations stand.

## Pass 003

[ByteBeforeRoundPoints](source/game.asm#L7257) is now generic Data by explicit user exception. The [score wrapper comparison and reference checks](../analysis/redirect/r2-prefix/handoff.md) found neither an independent entry nor a data consumer. An orphan TAY and a literal remain possible. The neighboring code context [6,7,14,15] locates the byte without establishing execution. No other interpretation changed.
