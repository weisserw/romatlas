# Current-source uncertainties

All currently classified fragments have been read and described mechanically. These limits do not leave a readability backlog.

- Graph route/state: $60..$64 and the 54-byte selector slice support packed handler/scene selection, but node names, route initialization and terminal progression remain unresolved. Inspect `DecodeGraphSelector`, `LoadGraphScenePackets` and R1-GRAPH-JOURNEY before assigning narrative or ending meanings.
- Actor scripts: fields 5/6 identify a base script, 7/8 the current stream, and high-bit records commit flags/delays. Full command schemas and every field's game meaning are unresolved. `DecodeActorRecordFlags` and `CommitActorRecord` explain supported mechanics; retained numeric fields avoid inventing names.
- Input filtering: button history value 3 triggers menu actions. `ReadAndDecodeController` explains the four-bit histories; the names do not promise a universal press/repeat cadence.
- Audio: channel ownership, note periods, envelope nibbles, duration and stream redirection are explained. Per-track identities and complete table domains remain unresolved. The period index base overlaps preceding instruction bytes at index zero; only the supported nonzero slice is data.
- Graphics: six full 8 KiB pattern banks and eight-slot 1 KiB upload sets are supported. Individual tile-to-scene assignments and sprite identities remain unresolved. Journey counted-sprite layout is now described below.
- Scratch pairs are reused by rendering, audio, text and actor code. `ActorPtrLo` and `OtherPtrLo` describe their principal actor use, not permanent storage types; local comments specify other uses.
- Every unknown extent retains bytes without decoding. Numeric cross-bank calls whose effective callee is not established remain numeric. Unknown gaps between classified fragments do not imply routine completeness, dead code or data.

Redirect questions remain R1-GRAPH-JOURNEY, R1-STATIC-RETURNS, R1-AUDIO-DATA and R1-LATE-ENDING in analysis/leads.json. No additional structural claims were made during commentary.

## Round 3 current limits

Nine journey descriptors, 107 handler words, 82 counted sprite records, 51 metatile columns and their paired background/spawn/timed command containers now have bounded structure and source explanations. The full global selector domains, partial final type groups and natural stage/event selection remain unresolved; these are distinct from the recovered container extents.

Actor setup headers/pointers/paired records and collision/parameter tables have mechanical names. Numeric fields without an established reusable role remain numeric, with their exact use described in the surrounding functional block. Event identities, attacks, sprites and the 6,507 bytes of generic bank-five data have no invented narrative/music labels. Bounded reference/consumer/pattern inspection supporting that generic fallback is recorded in round-003 data/residual-data review.

The DE88 ordinary-return premise is narrow: the supported $88,$06,$00 record and its actor/stage/reader preconditions do not establish every caller's selection or universal return. Caller suffixes were independently classified and are explained as such. Explicit TSX/TXS return-address removal and transient mapper-five boundaries remain localized. Bank-four E21E/DC5B continuations do not resolve bank-five opcode four. Unknown ranges retain physical boundaries and do not imply dead code, complete routines or data.

Changed older dependencies were checked by physical identity. Descriptor/animation container notes and the connected HUD suffix were updated, and misleading inherited field-offset aliases used as absolute zero-page operands were corrected. Earlier commentary is frozen unchanged under analysis/round-002/commentary. No current readability or naming range is deferred. Final editorial/archive acceptance remains pending; whole-ROM classification remains 89.61% with 13,624 bytes unknown.

## Round004 resolved boundaries and remaining meanings

The CF sign path uses net offsets four/five. AF92 stores caller A at queue slot17, then copies template16..0. F853 indexzero overlaps code; sprite selectors1..11 and four separate bank-three PPU pointers have narrow supported contracts. TXS-rooted RTS is structural evidence without a recovered exposed return destination. D7CA/DA2C restore exact physical banks12/13 after temporary10/11.

AF59 physical1AF69 stays Unknown: wrapper C0CC ordinaltwo enters the unresolved bank-five graph. R4-AF59-RETURN remains the bounded redirect question; no universal wrapper/DE88/D013 return is claimed. D013 mechanically preserves A while clearing partner response flags and tail-enters the response initializer; selected-header support is downstream and local, not a conflicting direct stream-reader interpretation. Generic packed/text/parameter data retains unresolved partitions, game meanings and complete natural selector domains. These are documented semantic limits, not deferred readability.

## Round005 updates

The AF59 return question above is resolved for GraphNode=0, GraphState=0, BE=0, BF=6 and a valid stack: actual inline words are B98F/B511/B9EB; B98F returns through a balanced bank-six restoration. This does not establish arbitrary wrapper returns or natural callers. B9C9 clears $63..$6A, then B98F writes GraphState. The $0360 record second field is compared and stored without increment. Its game meaning remains unresolved.

Physical $13FD7 is $B4 and stays Unknown; only the nineteen $FF bytes $13FD8..$13FEB exclusive are classified. Mixed CE5E/CEC5/CF4F/AF8F seams remain explicit unknown boundaries. Scene and selection meanings, natural selector domains and generic data partitions remain local semantic limits; mechanics are explained in source. No current-source naming/readability ranges are deferred.
