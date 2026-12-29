# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

RAM names describe roles in the indicated paths. The same storage serves other modes. In particular, the upper zero page, the trailing part of the last RAM page, page-one effect storage and the video queue during fades have several uses. Movement and pose names describe state changes inferred from code. Exact enemy species, cue names, effects of every animation, regional differences and the original authors' terminology are unresolved. First-stage flight, aquatic particles, cavern movement and encounter sequence names are interpretations of behavior and of the existing scenario observations. No new gameplay reachability is asserted.

The generic blocks retain pass-001 inspection of consumers, tile patterns, field groups and repeated values. Additional indexed reads appear as CPU bases in the assembly. A read base can be biased for a nonzero index, and does not establish the beginning of a table. Uniform tails have no proven fill purpose. CHR usage is not assigned tile by tile. Unknown notes describe current limits and possible consumers. Even an exact word value needs a supported handler contract. See the questions below.

### Redirect questions

Physical ranges below are hexadecimal and half open. Source lines refer to source/game.asm. These are questions for investigation, not lead records or classification changes.

* CheckPlayerEffect near line 39887 queues the CPU pointer $F708. TickSequence at 38943 reads a handler word on each tick. CheckSequenceDelay and AdvanceSequence explain why a command may stay active. At physical [3F718,3F722) in fixed bank 31, compare the five candidate words with StartPlayerHit, the unknown [3F755,3F75D), delay, clear and stop behavior. Check whether the second command has a balanced exit to the next word. Also check the sequence entries around CPU $F7E0 via TickPowerTimers. Use the fixed view with PRG slots 30 and 31.
* NextObjectRecord at 26503 in [20,21,30,31] reads $80FA at physical [2810A,2810C). The bytes plus seven give 18 and 14, matching the two field walks. Test field seven in lists whose bases can be recovered through objectStart and objectStream. Compare terminators, allowable low-seven-bit selectors and next starts within [281D9,2A9C5). Do not assume all bytes in that data block belong to the same list.
* InstallEffect at 27334, DispatchEffectStep at 27544 and LocateEffectRecord at 27615 address the gap [346BC,34ACC) in [26,27,30,31]. Check word selection by effect ID and eight-byte records at CPU $8756 against callback entry contracts. Use SelectTrack at 26774, instrument pointers, phrase traversal and the sentinel checks to split [35032,37784). These are separate consumers.
* In fixed bank 31 BeginAlternateProbe at 38379 falls into [3ECFF,3ED4A). Test whether the scan returns a valid X and carry to TryAlternateAllocation or takes another path. Separately compare callers of CPU $E57C and $F176 with the fixed contact code and the gaps [3E58C,3E5EC) and [3F176,3F22D). CheckSecretPlacement at 8959 in [2,3,30,31] contains a placement claim and embedded extended actor record. Compare nearby local words and fixed calls across [5FC6,614F), [6197,6A86) and [6A97,7B10) before proposing callback boundaries. The analogous questions for [4,5,30,31], [6,7,30,31] and [12,13,30,31] remain open in the pass-001 handoff.
* PrepareStageDisplay at 41146 remaps the saved pair before the conditional call to CPU $94C0. Compare the arena setup path with other callers rather than assuming the Limbo pair. The same CPU value can select unrelated code. RAM collision trampolines patched in SelectFirstVerticalSweep at 33269 provide destinations for the chosen sweep, not an upload origin.
