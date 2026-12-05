# Commentary uncertainties

- Indexed dispatch at `InlineIndexedDispatch` consumes the caller return and uses caller-dependent inline word tables. Round2 classified tables now have caller-specific domains and exact boundaries. Pointer values alone did not establish target code; structural entry contracts and decoded control flow provide that evidence.
- `InlineFarCall` uses a single saved-bank byte. Restoration is exact for the reviewed call shape; the supported ten callee closures were separately checked for absence of nested calls. Arbitrary nesting remains unsupported; RAM-writer preconditions and saved-bank paths are documented in analysis/redirect/r01-dispatch-contracts.
- Banks0–3 contain inspected tile/sprite/layout records. Graphics encoding and generic boundaries are explained; individual layout schemas and game associations remain unresolved. Generic data retains its accepted classification.
- Bank4 object controllers are named by mechanically established type bytes rather than an unverified visual enemy identity. Projectile state fields and partial helper continuations retain ordinary tentative descriptions.
- The final-boss flag selects a completion transfer, but later retained artificial completion experiments observed credits and The end. Natural lethal defeat and the full natural corridor route remain unverified; source explanation does not claim natural reachability.
- IRQ targets CPU RAM $0700. No ROM upload origin is inferred from that target or RAM execution.

These limitations are local/source-explained uncertainties, not skipped source review. No code readability ranges remain pending; remaining-ranges.json is empty.

- Object idle pause code compares A after a zero random result even though the type was loaded into X. Child creation also pulls a saved selection without writing it back before pointer rebuilding. These are encoded mechanics, not corrected intentions or toolkit defects; source preserves them exactly.
- Terrain class two is a conditional one-way support surface; class four enables altered movement and is probably the water/medium flag. The mechanical rules are established, while the broad game name remains tentative.

## User-directed one-byte fallback, 2026-12-05

Physical [121601,121602), fixed CPU $DAF1, PRG8K bank 14, contains $60. The current map classifies it as generic Data with Manual provenance under the user's explicit exception. Meaning remains unknown: prior local checks did not distinguish an isolated RTS stub from a literal. This administrative classification does not establish execution or semantic meaning. Earlier Unknown descriptions are historical; prior rejection evidence remains preserved at analysis/redirect/r02-daf1-role-review/rejection-review.md.
