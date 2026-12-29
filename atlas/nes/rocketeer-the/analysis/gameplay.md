# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 · The Rocketeer

The 1991 Disney/Bandai English NES release is consistent with the local title, English captions and [hangar menu](pass1/m3.png). NTSC debugger, exact retail revision unconfirmed. [NES manual, controller page](https://www.gamingalexandria.com/highquality/NES/Rocketeer%2C%20The/Rocketeer%2C%20The%20-%20Manual.pdf#page=6) suggests pausing with Start and tapping A twice with fuel for flight. [GameFAQs NES passwords](https://gamefaqs.gamespot.com/nes/587580-the-rocketeer/cheats) suggests 169-963-491 enables Start + Select stage skip or adding A for supplies. Password itself untested. SNES shortcuts do not apply.

Local tests in [scenarios](scenarios.json) found the opening credits initially unskippable by occasional Start, then Start to begin, Right then Start to enter the chapter code screen, Up to operate the first digit. Select alone did not select Continue. Right, A and B exercised movement, jump and attack inputs. Fuel flight was not independently verified. Aircraft attack after area 2, suburban, tower, forest and burning airship environments confirmed through stage script edits. Final stage 20 completion can be simulated via the completion flag and music idle test to advance to falling villain, rescue and epilogue. These artificial routes are faster for analysis than password entry. Claims about this image use local experiments, not the guide alone.

## Redirect 1 and public description

[Flight testing](redirect/r1-boundaries/review.md) supersedes the initial uncertainty. With fuel set to $A0 in the emulator, both a timed second A press and Up with A during ascent triggered flight. Down with A cancelled it. The [NES instructions](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/The-Rocketeer-Game-Manual.pdf#page=4) describe steering with the control pad. The US NES year and English title agree across [The Legend of NES](https://www.thelegendofnes.com/licensed-games/r-licensed-games) and the [GameFAQs NES listing](https://gamefaqs.gamespot.com/nes/587580-the-rocketeer/cheats).

## Round 2 · NES listing check

The US listing at [The Legend of NES](https://www.thelegendofnes.com/licensed-games/r-licensed-games) and the [NES release record at MobyGames](https://www.mobygames.com/game/31555/the-rocketeer/releases/) confirm The Rocketeer and 1991. The retained description uses the fuel-assisted jump tested in round 1.
