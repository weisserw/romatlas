# Commentary uncertainties · pass-003

File offsets include the header. The four bytes below are Manual Data by user instruction for this batch only. Their meaning and structural role remain unknown. This bookkeeping change supplies no new evidence. The [first redirect review](../analysis/redirect/r01-tail/review.md) and [pass-002 comparison](../analysis/investigation.md) detail the competing interpretations.

* $1C8AD could pull a saved byte before StayInStage. The established exit paths bypass it and provide no such stack item.
* $1E407 could be an independent return after the 30 raster records. Extending their stride would consume the IRQ prologue. Neither the handler words nor known calls select this byte.
* $1E5F0 resembles an interrupt return. The preceding road routine already returns, and the NMI vector enters one byte later.
* $1EF5F could be a redundant return after StreamMapCell. Its tail jump already passes the caller’s return to QueueMetatile. At file $1FA5C the $60 after a similar jump is the low byte of the first handler in ActorClass20Phases. Adjacency alone cannot decide this case.

The [second redirect review](../analysis/redirect/r02-returns/review.md) found no independent entry, stack contract or indexed data use that settles any of these four bytes.

No selection of MazeNullGate or current use of the bank 7 actor copy is established. In particular the two calls to $E9C9 land in RandomSequence. The fixed version supplies a comparison for the mechanics without establishing a viable entry here.

Mode 5 was entered artificially. The ordinary route, purpose of the strip cursor writes to MMC3, and use of the null stage record remain unresolved. Several class and effect names describe movement or drawing only. Asset boundaries group stage lists, sound streams, scripts and pattern data. Some selector meanings, tile identities and authoring formats remain unknown.
