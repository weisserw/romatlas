# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## R1 questions for redirect

All line numbers refer to source/game.asm at SHA-256 7efaba8b. UxROM selectors are 16 KiB. For selector b the effective slots are 2b, 2b+1, 14, 15.

- ServiceSceneScroll at line 22401 selects 2 and calls $8039 (file [32841,32853)). It restores PreviousBank, updates scrolling and calls $9C37 (possible file [72775,72781), [89159,89165), [105543,105549)). Check stage selection at entry and bank preservation through intervening calls. Inspect the short bodies against the next boundaries, then use static roots with those contexts if established.
- SelectActorHandlerWorld4 at line 6992 and its copies mask the type to five bits. Compare vector pairs beginning at $BB18 with the descriptor reader at $BB42 before assigning an extent. Follow callback returns through WalkActiveActors and compare across world banks. ReadActorListWorld4 at 6658 consumes three-byte entries by camera threshold. Check page, packed column, type and stopping conditions separately from the other eight-byte event list.
- DispatchStoryState at 5019 uses a page-crossing pointer list at $90FF. Inspect state assignments, transitions and repeated targets alongside RunVideoCommands at 6074. The latter consumes address high/flags, low and count with either literal bytes or a repeated value. Check each reachable stream to its terminator before proposing boundaries.
- DispatchCompanion at 13304 reads words at $C50B. Check the state writers and handlers near $C2A4 against the return contract. Companion, pickup and special actor names are tentative game roles. Collision and draw mechanics provide the stronger evidence.
- The voice envelope, stream and stack fields are inferred from reads and writes. Command and instrument boundaries in AudioData are still incomplete. Overlapping BIT skips around bank two $A138 and $A3B0 need separate execution views, as recorded in analysis/investigation.md. Do not convert the gaps to code on these names alone.
