# Pass-002 interpretation limits

[Independent checks](../analysis/investigation.md) resolved C1 and both boundaries in the main AxROM window [0,1,2,3]. GroundInputWords is a four-word form dispatch. Its use follows from static reads and control flow. Individual selectors need no execution claim.

The [title pair](source/game.asm#L1435) at physical $0B59–5A and [dream pair](source/game.asm#L1768) at $0DD2–D3 are generic data. Both follow unconditional exits. The frame vectors and street requests enter beyond them. Palette and frame values also occur elsewhere, and [reference checks](../analysis/redirect/r1/report.md) found no consumer. Revisit if a concrete read or separate entry emerges.

Other actor identities, temporary field uses, stream subformats and audio parameters remain approximate where documented locally.
