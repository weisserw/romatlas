# Gameplay research

The headerless CRC32 B14EA4D2 matches the [USA cartridge listing](https://gamehacking.org/game/29917) for Iron Tank: The Invasion of Normandy. [MobyGames](https://www.mobygames.com/game/8409/iron-tank-the-invasion-of-normandy/releases/) and [The Legend of NES](https://www.thelegendofnes.com/licensed-games/i-licensed-games) agree on a 1988 US release. The English manual describes combining ammunition upgrades, including rapid fire and armor piercing. This is a manual-based gameplay description. The equipment route below verifies the menu only.

## Pass 001 • Iron Tank

[Title](title.png) shows SNK Electronics Corp., 1988, licensed by Nintendo of America. Likely US NES version, revision undetermined. [NES password list](https://etherealgames.com/nes/i/iron-tank/passwords/) and [independent list](https://www.consoledatabase.com/cheats/nes/irontank/) supplied test routes. [English manual](https://www.digitpress.com/library/manuals/nes/Iron%20Tank%20-%20The%20Invasion%20of%20Normandy.pdf) suggested Select for the equipment screen. Only local results count as execution evidence.

[Scenario ledger](scenarios.json) uses complete port 1 button arrays, replacing prior input each segment. Start enters the briefing, then a scripted landing, then active tank play. Select opens equipment and map during play. Up+A+B drives and engages enemies. At title Select toggles Game Start / Pass Word and Start accepts. $FE50 prepares the digit UI, $FEDF writes a digit and $FEF7 submits seven. Instead of entering all digits we prepared the first six and selected the last with A. 3234773, 1428297, 6276064 and 0077405 reached distinct scenes. Names from the lists are approximate. 4953481 failed and 0077405 is still playable, despite being listed as End. Editing the scroll index without event state failed to reach a boss. Setting the title choice at $18 to 12 decimal before Start selected the surrender and credits scripts. No natural completion claimed.

## Redirect follow-up

The [password and encounter review](redirect/r1-iron/notes.md) supersedes the failed 4953481 route. Assisted entry of 4353481 reached a defended facility. The specific site name remains uncertain. Additional runs reached a rescue via 2002586 and a blockade via 7069664. A subsequent page edit allowed the game to stream in a six-object fortified encounter. See [scenario records](scenarios.json) for the tested inputs and limitations.
