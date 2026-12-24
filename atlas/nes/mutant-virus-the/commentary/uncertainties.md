# Commentary uncertainties

Pass-002 treats the eight $40 bytes after the reset jumps as generic Data by [manual exception](../analysis/manual-fallback.md). Their meaning remains unknown. File offsets are $003F plus multiples of $4000 through $1C03F. The reset path jumps to $C030 and the IRQ vector names $C16A. A copied RTI and a spacing byte both fit. The [redirect review](../analysis/redirect/r1-reset/review.md) found no discriminating layout rule or independent interrupt entry.

In the low window, BeginTrial, Rebound and TryAnotherAxis decrement from four and exit at zero before the indexed load. The $802F base therefore gives reads at $8032, $8031 and $8030. That access does not establish a consumer at file $1803F. Reopen only with fresh evidence of a frame-compatible entry, a read spanning a singleton or a distinguishing layout rule.

Stage script selection, equipment names, individual sound cues and some sprite identities remain interpretive. Labels follow stored state, update mechanics and hardware effects. Packet and music subrecord boundaries beyond the documented lookups remain open. The NOP sequence in the common pair has uncertain timing purpose. Similar stage implementations and indirect targets support static explanations without implying all callbacks execute during play.
