# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

Fixed PRG slots 0/1/2/3. Two structural questions remain for redirect, both in PRG 1. See [investigation](../analysis/investigation.md) and [policy](../evidence-policy.md).

- [PossibleAudioSlot](source/game.asm#L8359), file $381C through $381E. Four public audio entries tail-jump to ROM. A fifth equally sized slot would target zero and end at the split repeat-stack pointers. Compare all dispatch table extents and any RAM execution contracts, distinguishing reserved slot structure from actual use.
- [BetweenEvents](source/game.asm#L8992), file $3C7E. The effect parser jumps back and the next event starts via a direct call. Check stack return sites, BRK behavior and the location of all stream operands before deciding if this zero has a defensible role.

[Sequence comparison](source/game.asm#L1232) reads different storage from the capture path. No claim of a working secret. The TIME fragment decodes in the HUD alphabet but its use is unclear. The alternate interrupt hook and probe lack established callers. The timeout decision pushes a byte with no obvious balancing pull. Audio modulation parameters and some write effects remain uncertain. Generic data review reused the map's consumer and uniformity checks, then examined tile alphabets, dispatch and pointer bounds. A similar-looking contact tail, extra color set and packed sample continuation lack confirmed consumers. Individual CHR tile usage and exact sound stream boundaries remain open.
