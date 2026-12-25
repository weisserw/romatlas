# Pass 002 questions for redirect

Physical hex offsets include the header. See [disassembly findings](../analysis/progress.md) and [listing](source/game.asm).

- $40A6 between the reset copy and DrawCircuitMap, $8096 with [2,3,14,15]. Test whether the shared low-window interface has a bank-specific callable slot distinct from the mapper return immediately before it. The direct call at $C0F3 selects a different bank. A single $60 alone leaves spare data plausible.
- $1B0BD..$1B0BF inclusive after ChooseUniqueActor, $B0AD with [12,13,14,15]. Compare the prefix against record starts in adjacent plane data or check for truncated fragments matching the embedded program. The apparent read of $0765 lacks an established continuation. Similar zeros farther into the image cannot settle this prefix.

The embedded program uses addresses in its own PRG window as writable fields. Its intended host, external calls and natural reachability remain open. The [prior questions](../analysis/round-1/commentary/uncertainties.md) retain gameplay and password caveats. Edited service evidence supports only the observed subset of pose entries.

The [final redirect review](../analysis/redirect/R2a/review.md) completed these checks. The local circuit entry skips the isolated byte. Row phase in later graphics does not fix the earlier boundary. Both fragments remain unknown.
