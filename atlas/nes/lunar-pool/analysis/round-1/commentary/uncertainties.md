# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 observations and redirect questions

- [CollisionCallFragment](source/game.asm#L6459), physical $32E8–$32EA. The isolated JSR duplicates the response immediately before the pair iterator. Both normal calls select the destination slot and complementary projection offsets first. A direct jump bypasses the duplicate, and no independent entry was found. Its static interpretation depends on that exact neighboring contract. Reachability remains open. Check the pair-loop branch targets and recorded starts for an alternate predecessor before making a stronger claim.
- [SoundPrograms](source/game.asm#L1392), PRG $C5C0–$CA20. All sixteen positive requests point to counted voice headers. Names describe playback sites. The role of the three skipped bytes at [SkipSoundTriple](source/game.asm#L823) and the last dispatch entries at [CursorDuration](source/game.asm#L840) is uncertain. A bounded walk from the header stream pointers can check which control codes are actually referenced. Treat a loop as a revisit. Do not decode arbitrary bytes as live commands.
- [RackTail](source/game.asm#L8609), physical $5102–$520F. The selector domain ends before these extra groups and zeros. No normal rack role has been established.
- [SelectNametableBase](source/game.asm#L1539) uses RAM $01 as a mask. A one-bit mask is plausible for a caller of this helper but absent from the shown entry contract. The source preserves the RAM access.
- [PlanComputerShot](source/game.asm#L4248) filters obstructions and accumulates shot penalties. The exact intended difficulty progression is uncertain.

Two concrete optional behavior checks for redirect use the saved routes in [scenarios](../analysis/scenarios.json). These are static inferences, without a runtime claim. On the options screen set friction $02 to $3A, choose round 1–16, release controls then press A for one frame. Check for $EB47 and the request before NMI consumes it. B alone should silence playback. See [CheckSoundTest](source/game.asm#L5287). From the ordinary active-board route, set the warm reset counter $5F to $3A and press Select for up to two frames, checking the branch from [FinishPhysics](source/game.asm#L6481) to [NextRound](source/game.asm#L6609) and $0187. Restore the clean state between checks. The menu and board have different input paths. Both tests are artificial shortcuts and neither establishes a natural reset history.
