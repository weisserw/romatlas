# Pass-002 editorial review

Retained the [completed review](progress.md) and checked continuity of all 2,090 units from the header through CHR. Every direct JSR destination has a reviewed unit. Checked assembly and include definitions for numeric names, ordinary memory operands for raw addresses, condition labels against their branches and mixed-case references in comments and summaries against definitions. Numeric thresholds such as IfBelow192 are comparison values. The phase-1 labels in the scaffold preserve the original evidence.

Checked 177 Cpu aliases against their targets within the 16 KiB window. At $B969 [FinishPoses](source/game.asm#L4283) uses pair 2 and [CreditNameFill](source/game.asm#L7772) uses pair 3. The animation stops indexing at 24 and loads the held pose directly. Checked the [transfer](source/game.asm#L17387) against the phase entry and reversal helper. Its caller remains uncertain. Followed the side flag from the two-byte subtraction through left placement. Clarified [MatchPushDirection](source/game.asm#L17432) and its inventory summary because the initial zero test includes the balloon fraction and ignores the player fraction.

The [rejection review](../analysis/redirect/r2a/review.md) supports keeping physical $035EB, $18007 and $18CE9 unresolved. The source explains all three boundaries. No evidence changed the other [interpretation limits](uncertainties.md). Classification remains incomplete at 262,157 of 262,160 bytes.

[Final audit](audit.json) passed for 1,432 regions and 2,090 units. The fresh rebuild matched the input byte for byte. The [reading copy](reading-after.asm) was refreshed. Both frozen snapshots match the current map and state.
