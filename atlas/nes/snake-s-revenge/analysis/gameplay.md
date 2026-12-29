# Gameplay research: Snake's Revenge

- Title: Snake's Revenge (published English title; confirmed locally on the title screen: "Ultra Games / Snake's Revenge / (c) Konami 1990").
- Platform and region: NES, North America, April 1990, Ultra Games. PAL release followed (sources say 1991 or 1992). This ROM shows the Ultra title screen; exact revision not established.
- Genre: top-down stealth action-adventure with side-view platform stages.

## Sources
- https://en.wikipedia.org/wiki/Snake%27s_Revenge (release, plot, controls, rank, ending)
- https://almarsguides.com/retro/walkthroughs/nes/games/SnakesRevenge/ActionReplay/ (RAM codes: $6F rank, $06C0 pistol ammo, $70 health, $55 room, $4A player state; all agree with the ROM's own use of these addresses)
- StrategyWiki, CheatCC, video-games-museum and Fandom refused automated access; not used. No password list was obtained.

## Play model (web = source above, ROM = seen here)
- A fires or uses the weapon, B knife/punch, Select opens WEAPON / EQUIPMENT / TRCVR, Start pauses (web, ROM).
- Rank up to six stars raises maximum life; raised by rescuing hostages and by questioning officers with truth gas (web; life table and truth-gas message in ROM).
- Transceiver contacts John, Nick, Jennifer (web); radio pages shown locally.
- Side-view stages include water; oxygen needed under water (web; water stage shown locally, oxygen not exercised).
- Continue is by password over the helicopter radio (ROM).
- Areas by RAM $54 (names are ours, from the pictures): 0 jungle, 1 base, 2 cargo ship, 3 base/town, 4 train, 5 bridge, 6 docks, 7-9 fortress, 10 Metal Gear hangar.
- Ending: World Peace Day text, John Turner MIA, staff roll, "Presented by Konami" (ROM).

## Local routes
- Natural: five Start presses from the title, then alternate A/Start through the briefing; play begins in area 0 room 1. Automated by enter_game() in analysis/tools/scenes.py.
- Warp (artificial): in play, $35=0 and $36=0, then $40=0 (2 = side view), $54=area, $55=room, last $34=1 (side view: $34=$25).
- Rooms past an area's real count draw garbage; such screens are not evidence of real rooms.
- Metal Gear destroyed: load area 10 room 0, set $9C=0, $34=$32. The sequence runs by itself into the ending. $34=$31 runs into game over instead.
- Ending only: $19=0, $9C=0, $18=17.
- Cable car (states $1E-$20, area 7 rooms $19-$1B, between two elevators): stand at the right end of the roof when it travels right. Recipe: analysis/disassembly-r2/play2.py. Round 1 called this a train-roof fight; it has no boss.
- Train gangway (states $18-$1A, area 4 rooms 4, 8, 12): walk over it with the swaying cars. Round 1 called this a special fight.
