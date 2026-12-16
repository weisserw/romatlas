# Round 001 unresolved meanings and redirect questions

Current classified-source readability is complete. These are investigated interpretation/structural limits, not a naming/comment backlog.

- Overlapping scene selectors at physical $1F8E0..$1F8EB use BIT to consume bytes that are alternate LDA entry points. The source preserves phase-one physical boundaries and explains the idiom; it does not invent a merged representation. Continue L003 using the known observed roots and shared scene-store target. Bounded next check: inspect both entry streams with fixed effective banks 14/15 and identify a byte-preserving merged source representation.
- Object dispatch builds a JSR/RTS stub at CPU RAM $046A..$046D from a two-byte type table. This establishes generated dispatch mechanics, not a ROM upload origin. Many slot types, scene parameters and mode flags still lack exact game meanings; mechanical array/flow names explain their established roles.
- Collision probe result classes are defined by ordered threshold comparisons. Names identify class numbers and effects without assigning unsupported materials or terrain names. Location descriptors use four-byte bank/metadata/pointer records; some table consumers and return-bank continuations remain unclassified.
- City-to-interior/location/arrest contracts remain L004. The commentary explains the location normalization, map-window producer/consumer handshakes and spawn-bit bookkeeping that can guide bounded contract investigation. No natural interior/arrest/completion is claimed.
- Uniform classified data slices retain their bounded prior inspection: maximal repeated-byte boundaries, nearby labels/consumers and instruction-intersection checks. No specific format is established; they remain generic data with boundary/uncertainty notes. Broad unclassified asset banks remain L005, and unknown intervals have explicit source boundary notes.
- Six three-byte safe combinations plus a three-byte $FF sentinel are established. The sixth record's natural game use remains unresolved. Reuse the prior comparator evidence; do not repeat the unsuccessful pending-title inputs.
- Compressed text mechanics are established: bank-one length table, bit reader, three alphabet prefix ranges, word delimiter and font translation. Exact string meanings and all text consumers are outside current classification scope. Scene text and graphics scratch is reused, so unnamed remaining RAM bytes retain numeric identities.

Source anchors:
- SelectScene0aWithBitSkip: source/game.asm:31814
- DispatchObjectType: source/game.asm:2209
- ProbeMapAtScreenPoint: source/game.asm:19387
- LoadSpawnListDescriptor: source/game.asm:22535
- LocateCompressedString: source/game.asm:33234
- DecodeCompressedWord: source/game.asm:33417
- LoadSceneDescriptor: source/game.asm:28941
