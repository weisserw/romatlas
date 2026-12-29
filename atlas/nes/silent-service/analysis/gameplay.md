# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Silent Service on NES

Title and copyright captures identify the Ultra Games release (1989), MicroProse Software 1986 and 1987, programmed by Rare Ltd. / Rare Coin-It Inc. NTSC debugger, English North American licensing screen. No independent revision determination.

The [NES instruction manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Silent-Service-Game-Manual.pdf) describes three scenario types, toggled difficulty factors, four skill levels, a tower for changing stations, and A at a friendly base to end patrol. It also describes a radar contact offering combat, torpedoes and deck gun, time scaling, damage, player-two emergency controls, and patrol resumption limited by active pursuit or torpedoes. Those advanced interactions remain hypotheses. No password needed for the scenarios tested.

Local confirmation in [scenarios.json](scenarios.json) and [captures](captures-001/) includes Start from animated title, A at cursor row, Select from Pacific to tower, separate gauges and binoculars, and A at starting base to get the score. The Hall of Fame returns to title. This is a mission simulator with selectable scenarios and a score terminal. No distinct linear bosses or narrative ending identified. The patrol experiment used RAM cursor edits, not a natural selection claim. Ordinary difficulty Continue is accessible by holding Down for 49 frames then A. Controller polling at $DFB3 puts current P1 in $47, new edges in $48, P2 in $49/$4A. $4B/$4C are cursor coordinates, with row adjustment $52. $F087 scans three-byte menu row records. Click coordinates matter even with a visible arrow over a row.

## Release and later tests

The [US manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Silent-Service-Game-Manual.pdf) and [US release listing](https://gamefaqs.gamespot.com/nes/587616-silent-service/data) support the title Silent Service and the 1989 US NES release of this submarine simulator. The manual describes the deck gun and periscope torpedo attacks. Later [artificial practice tests](redirect/r1-index/results.md) distinguished the gun and bow launches. They did not establish hits.
