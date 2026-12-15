# Commentary uncertainties · pass-002

The [D2 review](../analysis/d2/handoff.md) settles the one-byte empty string, title prefix and spare return. The missing-item read was artificial. No consumer or field meaning is known for TitlePrefix, and no entry into SentenceWaitSpareReturn has been established.

Three isolated bytes remain structurally ambiguous in the fixed pair [null, null, 30, 31]. See [the comparisons](../analysis/redirect/r1-boundaries/review.md) and source/game.asm.

* File $3C140, line 7139. The frame loop jumps back without a known return contract here.
* File $3C36F, line 7464. The actor paths converge before the first return. The second byte has no separate known caller.
* File $3FCEC, line 15020. The monitor restores registers before the first RTI. A second interrupt exit lacks its own known path.

A matching final byte alone cannot distinguish a spare instruction from a literal. Reconsider if a distinct target or a longer repeated exit sequence establishes its role. No new redirect lead emerged.

The three unidentified inter-resource blocks and fourteen bank prefixes retain their data classification. Their consumers remain unknown. Other open meanings include the external monitor device and normal entry path, unused title fields, actor property selectors one and five, the intended effects of operand-only script handlers and individual sound and story meanings. See [prior notes](../analysis/round-1/commentary/uncertainties.md).
