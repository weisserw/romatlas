# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 • Strider (NES, English, title ©1989 Capcom USA)

Local title and transfer screen identify this version. Consulted https://gamefaqs.gamespot.com/nes/587658-strider/cheats and https://gamefaqs.gamespot.com/nes/587658-strider/faqs/79392/cracking-the-code for menu, area and event hypotheses. Red Dragon follows Australia by transfer according to the guide. Password characters encode level, abilities and file progress. External codes and region compatibility unverified. In this image Start selects the highlighted title entry, A accepts transfer prompts after text completes, directional movement and A/B jump/slash during play, Start pauses. Opening conversation leads to Kazakh. Internal $04B8 destination index enters $8110 in PRG16 #1 and sets $CB. Index 6 is the apparent final facility (stage-specific $F959 sets $04DF bit 7), 10 shows pyramids. Direct credits route and limitations in scenarios.json. No asset downloads.

Pass 1 correction and detail — Down alone left the title cursor on Game Start at frame 437. Select then moved it to Password. See the scripted entry runs in scenarios.json. This verifies menu access only.

Redirect r1-stubs. Stage 6 matched the final actor branch from stage directory $82B8 in [6,7,30,31], entry $39 to $9C9B, file $DCAB. $0559 is current player world row. Setting both camera row and world row to seven sustained actor movement and mirrored contact logic under [28,29,30,31]. [Artificial encounter](redirect/r1-stubs/boss.log) and [frame](redirect/r1-stubs/stage.png) retained the previous background. Recipe in scenarios.json. No new external claims.

## Release identification

The PRG CRC32 02EE3706, 256 KiB size, MMC1 board and title agree with the [US Strider cartridge](https://nescartdb.com/profile/view/1305/strider), released in 1989. [Nintendo Life](https://www.nintendolife.com/games/nes/strider) describes the action platforming and [the manual](https://www.digitpress.com/library/manuals/nes/Strider.pdf#page=4) describes returning disks to the Blue Dragon for analysis. Disk analysis is a documented gameplay feature. No separate execution credit is claimed for it.
