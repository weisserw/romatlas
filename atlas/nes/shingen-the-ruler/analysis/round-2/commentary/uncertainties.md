# Commentary limits · pass-002

Physical intervals include the header. Line numbers refer to [game.asm](source/game.asm). See [tested alternatives](../analysis/redirect/r1/handoff.md) and [accepted changes](../analysis/round2/handoff.md).

## Remaining structural questions

- R1-MOVE [0x352A6,0x352A7), line 18591, $9296 [26,27,30,31]. The movement jump skips an apparent RTS. The analogous hide sequence has its own caller. Revisit only with an independent return path or data use.
- R1-SLOT [0x38265,0x38268), line 24070, $8255 [28,29,30,31]. A possible active-slot load is skipped and RefreshCampaignPanel replaces A and flags. Compare other redundant loads before calls across the program, including different RAM operands. The known active-slot loads all preserve or use the value.
- R1-BOX [0x3C51E,0x3C51F), line 33237, $C50E [*,*,30,31]. Calls enter SaveScreenBox one byte later. A NOP entry and an isolated spacer remain possible. An independent timing sequence or alignment convention could distinguish them.

## Meaning and reach

The January test used artificial conditions. Natural succession and the purpose of shifting PartnerX remain uncertain. SupportActions at line 25032 has no demonstrated selector for 5, 7 or 8. Revisit if a computed X source arises. R1-D2 at line 33020 has no established reader or format after direct, indexed and split reference checks.
## Interpretation limits

Rating, reserve, stock, award and grant labels refer to field use in calculations and transfers. Precise interface terms, event names, timing of some alternate scenes and the cause of individual spin paths remain uncertain. Work areas have overlapping roles, especially the first side row, dialogue storage, save copies and field search pages. An alias describes a use in a specific routine. The paired bit mask and period views in the sound driver overlap by two bytes. Large binary spans with mixed tile patterns, word lists, character controls and constant runs retain conservative boundary notes after the reference and island review. See [r1refs](../analysis/r1refs.py) and [r1islands](../analysis/r1islands.py).
