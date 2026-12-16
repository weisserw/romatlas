# Commentary uncertainties — round 001

All current source was read. These are investigated limits, not unread ranges.
Physical identities include the sixteen-byte header; CPU table addresses below
are aliases in the stated effective PRG view.

- Sound engine (physical16..2249, view[0,1,14,15]): command decoding, dirty register flushes, priority arbitration, packed duration/note conversion and envelopes are explained. CPU $88B9/$8979/$8A3D are consumer-established period/sequence/envelope table aliases inside unknown 2249..8208. Their exact extents and resource identities remain unresolved. Commands with opaque continuations are explicitly described only to their classified prefix. Sound field12's deferred meaning is tentative.
- Player/actor state (banks8/9/12/13/14/15): separate arrays hold position, velocity, fractions, animation, contact partners and local counters. Some state bits and action ids retain numeric or address-based names because their triggering game events are unresolved. Names describe consistent mechanical use; no actor species, boss or exact stage identities are invented. Player-form changes and stage-specific mounted/forced/death sequences are only partly classified.
- Stage/graphics assets (physical8208..65552): reused prior full-bank/reference/format inspection in analysis/round-001/asset-bank-inspection.json. Music-event, coordinate/tile triples, map grids and encoded text are plausible families; exact boundaries and schemas remain generic. Four uniform runs retain unresolved purpose; padding is plausible, not established. CHR is pattern backing, with individual tile identities unresolved.
- Indirect dispatch: actor/player/script/scheduler consumers are explained and named in source, but table extents and every selected handler are not established. Existing R001-DISPATCH remains actionable. Address-minus-one scheduler/presentation tables are distinguished from ordinary pointer tables.
- Display compression: literal, backward-reference and preset-repeat behavior and the shared 256-byte OAM/decompression buffer are explained. Unclassified preset-update bytes and complete asset bounds remain open; no compression-family name or original encoding implementation is claimed.
- RAM $01FD is an IRQ JMP trampoline: reset stores opcode $4C; NMI writes $01FE/$01FF from prepared split handlers. This is direct CPU construction in RAM, not a ROM upload inferred from a matching numeric offset. Existing RAM-execution lead can be narrowed using these writers; no new dynamic provenance claimed.
- Stage slot $05FB comes from debug selector $03CE with accepted values below $4E; stage-specific region triggers can also select slots. Neither selector order nor these mechanics establish chronological progression, boss/ending coverage or terminal gameplay compatibility.

Exact unknown inventory remains analysis/round-001/unknown.json (57485 bytes).
Every unknown source span has a local opaque-boundary note. No classification was
changed to satisfy readability. Final editorial acceptance remains pending.
