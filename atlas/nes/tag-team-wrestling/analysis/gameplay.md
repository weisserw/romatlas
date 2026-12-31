# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Tag Team Wrestling

US-facing NES build inferred from Data East USA, Nintendo of America and title/team strings, NTSC debugger. Revision unknown. [NES manual, How to Play](https://www.digitpress.com/library/manuals/nes/Tag%20Team%20Wrestling.pdf#page=4) suggests B for tagging in the corner and recovering from pins, A for help and 25 wins for Super Champion. Button effects in those particular situations unverified. Local observations in [scenarios](scenarios.json) confirm Select toggles versus, Start begins play, and directions plus A/B lead to changing action states including an active hold. $ACFC also compares a button sequence with $AD3E, effect worth reading during commentary. No password required for the tested routes.

Local ranking code $B35B tests 3, 8, 15, 25 and 35+, with decimal units/tens $83/$84 converted by $F028. Artificial results show WORLD CHAMPION at 25, SUPER CHAMPION at 35 then another match at 36. $F1FD rolls two digits back to 01. No separate credits or boss scene identified in the state dispatch. Loss leads to GAME OVER. These tests establish displayed rounds, not natural wins.

## Round 1 redirect

Unpatched solo shortcut confirmed from local [scroll input](../commentary/source/game.asm#L2454) and [outside initialization](../commentary/source/game.asm#L2843). During title scroll use Up Right Down Left Down Right Up Left A B, then release and tap A once per desired round, up to 99 by code. [Round 35 tested](redirect/r01-vectors/outside.log). The optional selection starts outside the ring. [B tag](redirect/r01-vectors/transfer.log) tested with artificial coordinates, then active side bit toggled and reserve moved. See [routes](scenarios.json).

## Release identification

[GameFAQs US release entry](https://gamefaqs.gamespot.com/nes/587677-tag-team-wrestling/data) and [NesCartDB US cartridge record](https://nescartdb.com/profile/view/456/tag-team-wrestling) agree on Tag Team Wrestling, Data East, 1986. The [NES manual transcription](https://www.world-of-nintendo.com/manuals/nes/tag_team_wrestling.shtml) describes calling for help during a hold and tagging at the corner. The local B tag test above used patched coordinates. The public description makes no revision or exact trophy-threshold claim.
