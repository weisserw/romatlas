# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## pass-001

Krusty's Fun House (NES, Acclaim copyright 1992, MMC3, NTSC debugger, exact region/revision unresolved). [Related SNES manual](https://www.digitpress.com/library/manuals/snes/krusty%27s%20super%20fun%20house.pdf#page=10) suggested Start, horizontal cursor, vertical letter editing and section passwords. Different platform, no NES control mapping inferred from SNES-specific buttons. Local confirmation overrides it. Title, copyright, upward letter change, Start submit and the three password outcomes are captured in [scenarios](scenarios.json). Input uses complete buttons arrays. Original exploratory scripts natural.py, two.py, three.py used ignored single-button fields, so replay their **neutral** timings as recorded in scenarios instead.

The instructions screen (p1/xhub.png) describes guiding rats over blocks into traps. Play confirms horizontal motion, jump with Right+A, pause via Start and hall/door progression via RAM shortcuts. Down+B and B were tried without establishing specific interactions. Unedited route from power-on through title (898 neutral frames), Start 4, neutral 50, Start 5, neutral 130 reaches curtain, Start 5 then neutral 145 reaches entry screen. Default HI--KIDS then Start and 155 neutral gets instructions. Start 6 and neutral 140 reaches main hall. Natural first door alignment remained unresolved. SLUGFEST and MENDOZA- in RAM $694 before submission gave $331=2 and 4. $319 OR $10 and $31E door number in hall delegate to the loader. Section five room 14, section three room 1 and congratulations tested via scenarios. FLAVE--- toggles $31C bit 7 in comparison code, effect untested. No separate boss established.

## NES release check

[Nintendo Life](https://www.nintendolife.com/games/nes/krustys_fun_house) lists Krusty's Fun House for the North American NES in 1992. [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/krustys-fun-house.aspx) describes moving blocks and pipe pieces to route rats into traps. The in-game instructions independently support the block and trap puzzle. This release metadata does not establish the revision of the local image.
