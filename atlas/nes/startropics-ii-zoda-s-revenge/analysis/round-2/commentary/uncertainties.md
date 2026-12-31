# Remaining questions after pass 002

## R1-RTS

[The boundary](reading-after.asm#L15640) in physical PRG bank 25 has one unclassified byte, file $33527 including the header, CPU $B517 in [30,25,unknown,31]. The preceding branches and the store path converge on $B516. All return before the extra $60. Nine independent indexed bases start at $B518 and are spaced by 24 bytes. The resulting extent reaches the scalar tests at $B5F0 exactly. Neither extending the code from the left nor moving those arrays back one byte follows from these constraints.

The [artificial defeat trace](../analysis/redirect/r2/aligned.roots) took the countdown store route and returned at $B516. This settles that path only. The [redirect review](../analysis/redirect/r1/README.md) and [independent pass](../analysis/investigation.md#pass-002-review) found no separate fetch, branch or pointer contract for $B517. Neither the opcode's legality nor an apparent spare byte between objects distinguishes a duplicate return from a spacer. The other paired returns have independent entries. Reopen for a concrete additional entry contract or independent constraint on the preceding object's layout. No new structural proposal from commentary.

## Meaning and scope

The earlier [questions](../analysis/round-1/commentary/uncertainties.md) about dispatch boundaries now have [table and control-flow evidence](../analysis/redirect/r1/README.md). The listing retains zero and $FFFF holes. Table extent does not guarantee every selector occurs. Some handler effects are named from their mechanical behavior, including projected motion, hero response, special surfaces and animation modes. The [second redirect](../analysis/redirect/r2/README.md#progression-review-and-stopping-decision) identifies the staff roll and THE END in an artificial run with a shortened loop and reduced waits. Normal progression and the unvisited pages remain unverified. The defeated type five actor has no confirmed boss identity.

The PRG payloads in banks 0–22 mix directories and encoded resources. Scene, room, actor, graphics and audio consumers explain recurring formats, but the full set of individual records and per-screen CHR use remains uncertain. Generic spans retain the earlier bounded inspection of references, repeated layouts, code candidates and neighboring boundaries. The short panel fragment in bank 26 still lacks a specific consumer. See [cartridge-control issue](../analysis/toolkit-issues.md) for the limits of save and battle observations. Artificial scenario entries do not establish normal gameplay reachability.
