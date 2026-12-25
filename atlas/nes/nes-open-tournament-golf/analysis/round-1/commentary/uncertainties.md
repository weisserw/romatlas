# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 structural questions for redirect

C1-A extends P1-A. Fixed D227 and D267 use triples with a zero or FF sentinel respectively and skip the complete list even after a match. Page 11 at 9490 and page 12 at 8A56 instead compare inclusive ranges with a third result byte through zero. Inspect callers 11:90AE and 12:A09A for valid domains, exact endpoints and resumes. Test handlers separately.
C1-B. Fixed D8A2 retrieves a pointer from the outer caller. Inspect D80A palette sources for 32 byte extents and F881 for five byte window records. Verify returns and overlap before promoting. In particular D7DB can run through wrapper calls with different stack layouts.

C1-A source anchors in [game.asm](source/game.asm) are lines 16115 and 16176 for fixed dispatch and 6538 and 7668 for range matching. C1-B uses lines 17053, 16920 and 18371. CPU addresses above are interpreted in decimal page numbers with hexadecimal CPU offsets. Lower page p corresponds to slots 2p and 2p+1 with 30 and 31 fixed.

Page names describe prominent uses only. Several pages mix tasks. Work bytes and some indexed RAM locations serve different purposes in different views. Temporary names describe common consumers. The controller chord's purpose, special hole awards, exact secondary score type, audio effect identities and some shot fields remain tentative. A ROM operand identifies a CPU base but does not settle that object's full extent. Display dimensions in argument comments describe the record under the nominal page mapping. The draw script write at fixed D018 may affect mapping. No writable ROM assumption follows.

Generic data retains pass 001 inspection of reference paths, step sequences, packed tuples and repeated display records. In particular, page ten's ordered arrays do not settle the embedded handler interval. Streams sometimes cross inventory boundaries. Continuation slices are part of the preceding stream. Repeated short display fragments separated by unknowns retain distinct names without implying independent callability.
