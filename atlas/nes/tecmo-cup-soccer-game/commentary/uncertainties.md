# Commentary uncertainties, pass-003

Names describe mechanical roles inferred from this image. The exact in-game terms for the contest response types, event locations, portrait IDs, score variants and some player stat categories remain uncertain. A scripted route or a named policy entry does not establish that normal play selects it. The field layouts describe accesses at their call sites. Some temporary registers have several uses within one routine, and RAM overlays differ by mode. Sequence directories, graphic pages and mixed data are documented at known consumers and anchors. A named start inside a larger binary span need not own every trailing byte. In particular, the variable-length dialogue, sprite and sound records have no claim of exhaustive internal subdivision. CHR page numbers are pattern selections.

[D2](../analysis/investigation.md#d2-static-review) settles three static roles. No entry to [the comparison](source/game.asm#L5671), selection of [the constant choice](source/game.asm#L9150), or executable RAM destination for [slot nine](source/game.asm#L18599) is implied.

The three [manual Data exceptions](../analysis/fallback.md) in PRG 10, context [0,1,10,11], each contain $60. Their meanings remain unknown. The mapping exception establishes neither execution nor padding. See the [tested alternatives](../analysis/redirect/r1/review.md) before revisiting.

* [$14380](source/game.asm#L19165) follows the first delta reader. The next reader has the same length but dispatch uses explicit addresses.
* [$14395](source/game.asm#L19185) follows the return explicitly shared by types two and three.
* [$14503](source/game.asm#L19441) follows the directly called hook and precedes the first directory target.

Separate stubs and boundary fill remain possible. A supported independent slot layout or an alternate entry could distinguish them. Existing tests of word matches, selector coverage and repeated return bytes did not. No new structural proposal.

[Final R2 checks](../analysis/redirect/r2/review.md) found no separate consumer for any of these bytes. [Part track 17](source/game.asm#L19506) accounts for the bytes skipped by walks from the other nineteen initial tracks. Its use remains unconfirmed. The [jitter calculation](source/game.asm#L19036) increments X between axes, while the indirect read continues to use Y. The second byte of each divisor pair has no established role here.
