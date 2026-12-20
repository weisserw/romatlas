# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1
Local NTSC NES IronSword title, copyright and password interface. Likely US release (coordinator CRC lookup at https://gamehacking.org/?game=29919), exact revision uncertain. https://gamefaqs.gamespot.com/nes/587776-ironsword-wizards-and-warriors-ii/cheats/ supplies the eight area password hypotheses in play1.py and suggests a shop bonus game. Tested by supplying the password buffer to the actual decoder. Area numbers and frames in scenarios.json supersede suggested names. Start opens code entry and Start again enters normal map. Right moves cursor, A enters letter. In stages directions plus A/B move and jump through enemies and collectibles. Start held through loading paused play. No shop test. Three late codes land in area $3B. Coordinator's GameHacking lead $C8..CB confirmed via $BD39 initialization and the $BE36 zero check after moving player into trigger bounds. Confirmed elemental battle, end thank-you and credits with edits. No natural completion claim.

US NES-IR-USA PRG CRC32 2328046E matches the linked game record. US release December 1989 per https://www.vgcollect.com/item/5738 and https://nesguide.com/games/ironsword-wizards-and-warriors-2/ . Published title, platform action and Animal King treasure mechanic per https://www.mobygames.com/game/16074/ironsword-wizards-warriors-ii/ . The latter mechanic is sourced, not confirmed by password entry.
