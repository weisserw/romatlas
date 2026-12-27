# Commentary uncertainties

The isolated bytes in [the discovery handoff](../analysis/d1/handoff.md) have return opcodes but no demonstrated entry. See the physical Unknown entries in review.json. For redirect, compare the paired area handlers before $A353 and $A35F with adjacent handlers, checking branch destinations and stack depth through their shared tail. At resident $C084 compare the interrupt exits with the frame wait loop. Check pair $0E at $BF95 against the last call and the following symbol fragment separately. These are questions about boundaries, independent of whether normal play can reach them.

| Physical byte | Source line in game.asm | Bounded question |
|---|---:|---|
| $280CC | 1937 | Can any of the three duel vectors return through this point after the indirect jump? |
| $387A8 | 7517 | Check both contact role orders and whether any alternate handler enters the skipped byte. |
| $3A363, $3A36F | 9358, 9373 | Compare both palette toggle tails and address words in the area handler table. |
| $3B7C2 | 12216 | Check the item rule target and stack adjustment before the status redraw. |
| $3BCB0 | 12728 | Compare player and nonplayer calls with the direction tail and look for a standalone table return. |
| $3BFA5 | 13220 | Check where the last steering jump ends relative to the symbol strings. |
| $3C094 | 13371 | Compare the single RTI with the live NMI and mirrored interrupt exits. |

The password table has eighteen full entries. The search bound of nineteen means one extra possible read of code as characters. That operand alone gives no basis for changing the text extent. In pair fourteen the item lists indexed by the password setup accompany party members, as shown by the eleven-byte stride, member lookup and equipment readers. Precise member names and some item effects are undetermined.

The descriptions of packed image-like pools use repeated masks, grid spacing, pointer runs and known consumers reviewed in [the discovery records](../analysis/d1/handoff.md). There is no established common image format across those blocks. Actor state labels describe their use in control flow. Some cutscene identities, individual script effects, resource names and original symbol fragments remain uncertain. Temporary RAM aliases describe the selected mode or caller, with neutral working names retained for shared scratch.
