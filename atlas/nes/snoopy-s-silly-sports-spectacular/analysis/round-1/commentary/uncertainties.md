# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

- The unknown [0x6810,0x7B97) resembles Reset through the audio interpreter. Compare instruction starts and in-bank targets under the candidate upper pair [2,3]. Check embedded data separately, especially duration and pitch references. The vector-like tail does not imply a normal boot there.
- The unknown [0xCB4B,0xCB4C) precedes DisplayRoundPoints. An incoming A could be transferred to Y, but the visible body overwrites Y. Compare nearby score wrappers and test independent target evidence before assigning a role.
- Intro marker, preview, alternative bounce and the long digit roller have mechanical entry descriptions. A normal caller is unclear. SoundData has recognizable streams but their individual bounds and use of extra voices are unresolved. CHR units describe storage and format only. See the [investigation](../analysis/investigation.md) for reference and boundary checks.
- Preserve unusual writes when porting. AddOverallWord folds a carry into the middle byte. FirstPizzaFault clears the second score. RelativeGate writes the low gate byte twice. These are observations about the listing, with no assumption about design intent or reachability.
