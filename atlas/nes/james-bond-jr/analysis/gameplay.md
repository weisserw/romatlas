# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 identification and controls

James Bond Jr., NES, Eurocom / THQ ©1992 on title. Coordinator matched NES-JB-USA release (November 1992) using https://nescartdb.com/profile/view/532/james-bond-jr and https://gamefaqs.gamespot.com/nes/587364-james-bond-jr/data (PRG/CHR/combined CRC32 E12BB5FB 07CD3EB3 F6898A59). No revision claim beyond that match.

[GameFAQs NES codes](https://gamefaqs.gamespot.com/nes/587364-james-bond-jr/cheats) match six-character strings at file $1875, including missions 2–4 (033481, 258600, 320370), second quest 113674, 136547, 873014, 687012 and sound test 012345, credits 888888. Do not mix in four-digit SNES entries. Start begins, Select opens password, A toggles audio per title. Cursor and digits use directional edges and Start submits ($9563–95B6). Verified both special screens via buffer edits and later missions via direct $9F edits. Second quest $03EF=1 follows $9602. Untried cheat 170167 reaches $9620 per compare path, claimed lives/time/ammo benefit unverified.

[NES manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/James-Bond-Jr-Game-Manual.pdf#page=7) indicates safe dials entered with Up on mission 2, A/B turn, factory destruction on 3 and bosses guarding scientists on 4. Mission completion also requires boss defeat. In this ROM Right with A+B produced movement and projectiles. Start during briefings skipped to field. Mission 2 guard and an artificially activated mission 4 flying actor visible. Safe/puzzle mechanics, boss defeat, quest progression and natural ending unverified. See [routes](scenarios.json).

## Final version and mission check

[Nintendo Power 43, December 1992](https://fliphtml5.com/zrdmcs/rjse/) describes matching computer grids to pictures to disarm five missiles before time expires. The NES-JB-USA chip checksums and US-specific release records above support 1992 over the earlier year listed by [Nintendo Life](https://www.nintendolife.com/games/nes/james_bond_jr). [Redirect experiments](redirect/r1/findings.md) reached puzzle and safe modes and the second quest ending transition through edits. The five objectives and puzzle solution sequence were not independently played through.
