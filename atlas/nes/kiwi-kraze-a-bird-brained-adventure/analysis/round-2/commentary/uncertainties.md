# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 002 redirect questions

* At file $14A82 and $14C18 under PRG 10, [DrumPeriodGap](source/game.asm#L3505) and [NoiseEffectGap](source/game.asm#L3755) each resemble the skip idiom. Both leave $07 after swallowing just two bytes of the ordinary period load. The earlier [mode commands](../analysis/round-1/commentary/uncertainties.md) instead consume complete immediate loads. Given the [stream and suffix checks](../analysis/d2/review.md), can the paired branch layouts establish a stray skip opcode as code independent of a working continuation? Check whether an actual overlapping decode can preserve the absolute loads under [NES-001](../analysis/toolkit-issues.md). An injected hold alone cannot answer this.
* At $18F4C ([contact](source/game.asm#L7766), PRG 12), $1DE81 ([drop](source/game.asm#L14777)) and $1DEFA ([walker](source/game.asm#L14869), both PRG 14), each $60 follows a tail transfer. The stacked entries adjacent to the latter two resume one byte later. Does any handler family share a larger layout that includes a return in this position? Matching the transfer alone did not distinguish redundant code from intervening bytes. The [column case](source/game.asm#L17022) has a relocated counterpart through the return itself.
* The new burst entry has a viable contract but no known caller. The duplicated score suffix has no established consumer. Art identities, extension rows, temporary portal stage reads under PRG 12 and startup $4800 intent remain uncertain. The four recordings support controller playback. Writes alone do not show mutable CHR.

## Final disposition

The [accepted redirect](../analysis/redirect/r2/review.md) supports attempted BIT skips at both noise gaps. Only DrumPlain has an observed entry. NoiseFxPlain is static. The map cannot represent either overlapping start while keeping the full ordinary load. Neither attempted skip establishes a working continuation.

No handler comparison extends through any of the three possible returns. The attached probe lacks the player's margin exits. Six passive vectors begin after the drop gap, and the item vector resumes beyond the walker gap. The portal offset wraps modulo 256, so subtype 162 could reach the contact gap. [All 32 stage records](../analysis/redirect/r2/report.txt#L79) instead use 0–31, skipping that byte. Revisit on overlapping-view support or independent evidence for an exit or consumer.
