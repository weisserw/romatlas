# Investigated limitations

The accepted pass-002 corrections resolve the former platform-table Code overdecode and plant-X RTI interpretation. PlatformIntervalTable contains five groups of four Y/minimum-X/exclusive-maximum-X triples; PlantTargetXCoordinates contains five columns. Physical ranges [3659,3719) and [8731,8736), effective PRG slots [0,1,0,1]. See analysis/disassembly-round-002.md for independent boundary and consumer evidence.

ChooseEnemyTarget branches back to its flag-setting return path only when player X is nonzero. A zero X could fall through into the coordinate bytes. Natural reachability of that condition remains unresolved; there is no supported interrupt-entry interpretation. The source preserves the actual BNE and documents this behavior uncertainty.

Prior bounded investigations remain valid elsewhere: actor names are working interpretations, scratch aliases describe common uses, generic tables retain boundary/consumer notes. Audio cue identities, exact note encoding, individual sprite identities and full natural reachability remain unresolved meanings, with no deferred readability ranges.
