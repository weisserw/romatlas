# Current-source uncertainties

All currently classified fragments have been read and described mechanically. These limits do not leave a readability backlog.

- Graph route/state: $60..$64 and the 54-byte selector slice support packed handler/scene selection, but node names, route initialization and terminal progression remain unresolved. Inspect `DecodeGraphSelector`, `LoadGraphScenePackets` and R1-GRAPH-JOURNEY before assigning narrative or ending meanings.
- Actor scripts: fields 5/6 identify a base script, 7/8 the current stream, and high-bit records commit flags/delays. Full command schemas and every field's game meaning are unresolved. `DecodeActorRecordFlags` and `CommitActorRecord` explain supported mechanics; retained numeric fields avoid inventing names.
- Input filtering: button history value 3 triggers menu actions. `ReadAndDecodeController` explains the four-bit histories; the names do not promise a universal press/repeat cadence.
- Audio: channel ownership, note periods, envelope nibbles, duration and stream redirection are explained. Per-track identities and complete table domains remain unresolved. The period index base overlaps preceding instruction bytes at index zero; only the supported nonzero slice is data.
- Graphics: six full 8 KiB pattern banks and eight-slot 1 KiB upload sets are supported. Individual tile-to-scene assignments and all sprite-definition layouts remain unresolved.
- Scratch pairs are reused by rendering, audio, text and actor code. `ActorPtrLo` and `OtherPtrLo` describe their principal actor use, not permanent storage types; local comments specify other uses.
- Every unknown extent retains bytes without decoding. Numeric cross-bank calls whose effective callee is not established remain numeric. Unknown gaps between classified fragments do not imply routine completeness, dead code or data.

Redirect questions remain R1-GRAPH-JOURNEY, R1-STATIC-RETURNS, R1-AUDIO-DATA and R1-LATE-ENDING in analysis/leads.json. No additional structural claims were made during commentary.

## Round 2

Journey object dispatch/table domains, stage descriptor extent, variable DA/DC/DE streams and sprite lookup extents remain structurally incomplete. Source explains their established consumers. Actor opcode four remains unsupported; graph/text/audio natural selector domains and exact event identities remain unresolved. All unknown extents retain boundary notes. No classified readability ranges are deferred.
