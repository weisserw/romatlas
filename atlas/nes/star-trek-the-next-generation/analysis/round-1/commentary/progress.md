# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current source reviewed

Frozen map and state SHA-256 d6d1e490130f695677785e4fcfce6c5420972eac2ce8b84e6cb644b0d89dc456. All 896 scaffold intervals reviewed, with 1,323 distinct unit starts in [review.json](review.json). This covers 15,432 instructions across 32,856 code bytes, 98,228 header, data, text and padding bytes, and boundary explanations for four individual unknown bytes. No classified ranges or known naming or explanation repairs remain pending. Final editorial audit is reserved for acceptance.

[Buildable assembly](source/game.asm) uses the physical page sequence with shared CPU origins. [Symbol definitions](source/symbols.inc) include controller and hardware names, page and screen constants, stack and video buffers, split ship and object arrays, and aliases for work cells reused across scenes. Direct control targets and memory operands were checked across all pages. Hardware register writes to the mapper use the fixed latch table. Numeric values remain for literal arithmetic, positions, shape and message IDs and opaque parameters where a separate name would add little.

### Reading-copy checks

* [Crew selection](source/game.asm#L1366) scales by eight, skips the count and installs four shape IDs and a callback. The [four lists](source/game.asm#L1487) use explicit destination and callback symbols. [Transport motion](source/game.asm#L3946) distinguishes indirect mask and duration reads from carrying the stream pointer.
* [Grid scanning](source/game.asm#L8971) retires passed gates and preserves carry through a stacked flag. [Projection](source/game.asm#L9390) uses sign and a scaled unsigned product. [Grid layouts](source/game.asm#L9836) document all sentinel groups and the overread question.
* [Voice resolution](source/game.asm#L10726) follows outer jumps, repeats, event triples and tempo controls. [Routing outcomes](source/game.asm#L13142) dereference the winning system address after choosing among three counters.
* [Object drawing](source/game.asm#L16062) orders requests, resolves page-three offsets and dimensions, clips mirrored rows and skips transparent cells before consuming OAM. [Pattern transfer](source/game.asm#L17584) distinguishes prefix suppression, input lengths, top-three-bit token decoding, the [header](source/game.asm#L17700) and output stride.
* [Screen entry](source/game.asm#L18512) uses biased RTS initialization and the [symbolic records](source/game.asm#L18614). [Ship projection](source/game.asm#L19334) estimates range as major plus quarter minor and indexes a reduced direction grid. [Message rendering](source/game.asm#L23514) changes banks between directory, format and text, then inserts substitutions, wraps rows and emits width-limited packets.

Corrected several interpretations while inspecting [reading-after.asm](reading-after.asm), including indirect tile reads, the packed selector bit positions, message pointer reuse and sign-aware projection. [Fresh verification](verification-round-1.json) rebuilt the maintained assembly byte-identically to the original 131,088-byte ROM and the reading copy was refreshed afterward. Neither structural map nor ROM changed.

### Redirect questions and limits

[Uncertainties](uncertainties.md) includes new evidence for the installed grid pointer and its incidental lookahead, plus the correction that the pause routine writes a display packet. Physical $0195B, $13D78, $1C38C and $1D278 remain unknown. See [crew boundary](source/game.asm#L1522), [grid boundary](source/game.asm#L9843), [screen wrappers](source/game.asm#L15554) and [pause boundary](source/game.asm#L18481). Investigate whether an independent repeated empty-handler convention distinguishes a return from a spare byte at each boundary. Graphics subformats, unused header fields, exact sound meanings and unobserved execution remain limited as described locally.

## Final acceptance · unchanged pass-001

[Targeted editorial review](editorial-audit.md) completed after [redirect](../analysis/redirect/r1-boundaries/review.md). Rechecked the [actual grid overread](source/game.asm#L9387), [orbit and transporter gates](source/game.asm#L1068), [Borg transition](source/game.asm#L20136) and [mission timing](source/game.asm#L21154) in the refreshed reading copy. Updated affected symbols, boundary explanations and review summaries in place. The [official audit](audit.json) passed with 896 reviewed regions and 1,693 unit records covering 1,323 distinct starts. Standalone [verification](verification.json) and the audit rebuild both matched the original ROM byte-for-byte. Reading copy SHA-256 b46e0a89bbfe1b1ccf0b7edaef842f19e2b658134e6e825d3746124842f33b97. The structural map remains incomplete by the same four unknown bytes.
