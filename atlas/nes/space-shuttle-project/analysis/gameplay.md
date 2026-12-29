# Gameplay research

At initialization no research had been performed. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Space Shuttle Project

Title art identifies the Nintendo of America licensed Absolute Entertainment game, copyright 1991. English NTSC debugger runs, precise revision unverified. The [NES manual](https://www.digitpress.com/library/manuals/nes/Space%20Shuttle%20Project.pdf#page=4) describes Start, directional selection and A acceptance in security, mission continuation codes, and [six mission objectives](https://www.digitpress.com/library/manuals/nes/Space%20Shuttle%20Project.pdf#page=5). [Guidance controls](https://www.digitpress.com/library/manuals/nes/Space%20Shuttle%20Project.pdf#page=7) suggest Right for launch thrust and left/right for repeating lights. Treat those control effects as unconfirmed. No external data used to classify bytes.

[Scenario checklist](scenarios.json) documents local tests. Security rotates candidate digits and ship. Time A to match $AE..B2 to $29..2D, or use the local title shortcut. The DCD4 masks, $809C polling and $8109 success gate predict Up Right Down Left Down Right Up then Start. This set $0D to $20 and Select advanced from security into Mission 1 in [extra.log](d1/extra.log). A Select test during active phases should dispatch via $C52F but that continuation hasn't been confirmed. The password generator at $A8B0 adjusts decimal digits according to name sum and ship. The Welcome Home screen was confirmed with edits. No externally supplied password needed.

Confirmed natural boarding after the mission briefing. Controller movement changes astronaut X. The countdown, engine start, satellite release and recovery, rescue, Freedom construction, reentry, approach, newspaper failure and final congratulatory scene were sampled via separate edited entries. No complete mission win or distinct credits roll demonstrated. The manual identifies mission 2/4/6 construction phases. Code at 0D:$9618 shares one construction path for those stages, preserving different initial patterns at A871. No distinct boss encounter evident.

### Public title and year

The title screen matches Space Shuttle Project. [US cartridge listing](https://www.arcade-history.com/game/55575/space-shuttle-project-model-nes-6a-usa), [MobyGames](https://www.mobygames.com/game/34303/space-shuttle-project/releases/) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587636-space-shuttle-project/credit) support a 1991 US NES release. Month listings differ. The public description uses the year and the space station construction mechanic.
