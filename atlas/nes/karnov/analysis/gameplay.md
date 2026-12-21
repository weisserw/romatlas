# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 | Karnov (US NES)
Frame 150 title ©1987 Data East USA. PRG CRC32 A37B0EE3 matches [US January 1988 cartridge](https://nescartdb.com/profile/view/672/karnov) per coordinator. Revision beyond that match unconfirmed.
[Level cheat](https://www.consoledatabase.com/cheats/nes/karnov/) predicts nine stages, hold Right+A+B+Select and tap P2 A to increment before Start. D169 checks $87 and P2 edge bit 0, caps $43 at 8. Confirmed via RAM shortcut, not the full chord. [Controls](https://syltefar.com/game?id=1712) suggest horizontal item selection, Select to use, including pause. Untested. Right and A+B exercised together for movement/jump/fire. P2 A+B self-destruct and continue advice untested. Local DE6B uses Up/Down and Start for game over menu. DF0F displays Congratulations and The End. See scenarios.json. NES RPC accepts a full buttons array. Initial singular button probe was ineffective, superseded by fresh emulator.start.

## Public title and release check

[US release listing](https://gamefaqs.gamespot.com/nes/587379-karnov/data) corroborates the January 1988 release of Karnov. The title screen shows the earlier copyright year. The [NES walkthrough](https://gamefaqs.gamespot.com/nes/587379-karnov/faqs/29032) and [item guide](https://strategywiki.org/wiki/Karnov/Items_and_Power-ups) describe the action platformer's ladder mechanic. Climbing down recovers the ladder according to the guide. This detail is externally sourced and was not separately tested in D1.
