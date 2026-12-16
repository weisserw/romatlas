# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001b

**Redirect candidate at file $1456, CPU $9446, PRG 0.** EmptyMarker, DrawVerb and DrawInventoryItem construct the same pointer from immediate halves at $9334, $9359 and $938A. All set the bank to zero. The missing-item path also clears FollowNameOffset. RenderBoxText passes the pointer to CopyBoxText, which reads offset zero, treats NUL as the end and space-fills the remaining width. See game.asm lines 3213, 3227, 3253, 3331, 3378 and 11924. Test the missing-item path against one enabled inventory box and check the banked read at Y zero. This supports one byte of string data between the return and GetSelectedBox. Keep this question separate from whether BRK is ever executed there.

At $1E10 the byte before TitleInterruptEntry might be a module prefix. At $3C140 and $3C854 a jump bypasses a return-shaped byte. At $3C36F and $3FCEC a matching return immediately precedes the gap. No alternate entry was identified by the D1 control-flow and observed-address checks. Compare independently established shared exits or split targets before assigning roles. See game.asm lines 3911, 7133, 7458, 8190 and 15012.

The three unidentified inter-resource blocks and fourteen bank prefixes keep their structural data classification. Directory starts, copy lengths and repeated pairs bound them. Their consumers remain unknown. The external monitor device and normal entry path, unused title fields, actor property selectors one and five, the intended effects of operand-only script handlers and individual sound and story meanings remain uncertain. Names describe accesses and transformations. Static paths and script command selections do not imply natural execution.
