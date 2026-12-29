# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Silver Surfer

US NES identification consistent with title/copyright and English text. Mapper 4, iNES, NTSC debugger. Exact revision unconfirmed. [Controller diagram](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Silver-Surfer-Game-Manual.pdf#page=3) and [manual](https://www.digitpress.com/library/manuals/nes/Silver%20Surfer.pdf#page=3) suggest A fires, B moves orbs, Select uses smart bombs or changes player count at start. Select toggled the player count locally. D-pad changed world choice and movement. Action combinations and enemy encounter are visible but orb-specific effect unverified. [Password guide](https://retromaggedon.com/index.php/silver-surfer-nes-cheats/) suggested Up on both ports, confirmed by d1/password.png. [Cheat list](https://www.consoledatabase.com/cheats/nes/silversurfer/) suggests GDXK4F to skip levels, untested since direct section selection worked.

Local route evidence in scenarios.json and d1/. Start at title, Start during opening dialogue, direction then A on world selection. Each of five portraits has three sections. $9310 checks $061A low five bits then selects section 15 in world 5 (zero-based Magik Domain). $DA17 handles sections 2,5,8,11,14 as world finishes, 17 as final. World names at PRG 0 $983B onward. Normal play sampled Firelord and Reptyl, artificial Magik Domain section 17, boss and device sequence. Ending completion flag simulated independently of boss, no natural ending or boss defeat established.

The [US release record](https://gamefaqs.gamespot.com/nes/587618-silver-surfer/data) lists Silver Surfer for NES in 1990. The [game overview](https://strategywiki.org/wiki/Silver_Surfer) describes side and overhead shooting. The [manual's orb instructions](https://www.digitpress.com/library/manuals/nes/Silver%20Surfer.pdf#page=5) support the description of adjustable fire in the public profile.
