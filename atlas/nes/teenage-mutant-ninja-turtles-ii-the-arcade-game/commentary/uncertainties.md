# Pass-003 uncertainties

## Remaining structural question

The [manual exception](../analysis/r3/summary.md) classifies one byte as Data without structural proof. Its meaning remains unknown at physical [0x16078,0x16079), CPU $A068 under [10,11,30,31]. See [reading copy](reading-after.asm#L17168) and [prior checks](../analysis/redirect/r02/findings.md). The preceding movement path already returned. The type dispatcher starts one byte later, with both indexed bases biased back one word. Four of its twenty slots use the null return at $A0A3. None selects $A068. The byte could be another return or residual data. A useful redirect would need a separate entry contract or a matched structure accounting for this exact byte. A repeated opcode match or replay of the established return would leave the distinction unresolved.

## Prior findings and limits

The [first-round questions](../analysis/round-1/commentary/uncertainties.md) about the companion, action entry, packet copy and odd slots now have static boundaries. Both movement exits and both audio prefixes have static interpretations as well. Fresh audio entries bypass the increment. No caller is established for the isolated tails, the audio prefixes or the odd-slot helper. Those limits concern reachability. The repeated words after the peer triples lack a confirmed index. Higher trajectory classes or extreme coordinate bins may cross into neighboring structures. The nominal grid and speed ranges describe the recovered layout, without asserting runtime bounds.

Pair 16 has three hazard calls whose numeric target falls inside a stream in that pair. The counterpart in pair four alone does not establish the context at those sites. Shared scratch, actor fields and scene arrays change roles across modes. Local names describe the use in the annotated path. The first status message appears to spell GAME OVER from the tile pattern. Other display meanings, character identities, some packed asset boundaries and rare selectors remain uncertain.
