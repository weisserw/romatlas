# Gameplay research

At initialization only — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Super Team Games

[US instruction booklet, pp. 5–7](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Super-Team-Games-Game-Manual.pdf#page=5) indicates Select and Start for mode/event selection, D-pad and A/B for registration, Start for pausing, and Power Pad start positions. English title and menus show ©1988 Nintendo, Side B, one or two players, two teams or tournament. Consistent with US NES, exact revision unresolved. Local [frames](frames1/) and [routes](scenarios.json) confirm Start can accept blank registration, Select cycles events, and Start toggles pause. Flag choices are Super Obstacle Course, Obstacle Courses A/B and Skateboard Race. No password established. No separate boss indicated. Team tournament bracket remains untested. The game can drive racers itself using demo logic, entered naturally by the title timeout path at $DA21 in static analysis. Artificial demo activation, trophy, score, replay and return to event selection confirmed independently. Real footwork and earned win remain unverified.

### US release identification

The English title and Side B screen agree with the US catalog entry for Super Team Games. [GameFAQs](https://gamefaqs.gamespot.com/nes/587672-super-team-games/data) and [Arcade History](https://www.arcade-history.com/game/55627/super-team-games-model-nes-un-usa) list the US NES release in November 1988. [MobyGames](https://www.mobygames.com/game/18418/super-team-games/) describes Power Pad running, jumping and Water Cross. This public description of play does not establish actual peripheral input in the debugger.

### Redirect r1

[Bracket route](redirect/r1/review.md) supersedes the untested status above. Three Select presses at title reached tournament and default registration seeded six entrants. Artificial results and a bracket shortcut led to a trophy and Replay/End. End returned to title. Both separate obstacle flags reached active demo-controlled play. [Checklist](scenarios.json) retains original deferrals and new outcomes. Human play and earned results remain unverified.

### Subsequent progression

The [first redirect](redirect/r1/review.md) supersedes the earlier tournament deferral. Artificial finish masks and bracket edits produced the championship, trophy and End transition. Both additional obstacle courses reached demo play. An earned tournament win with the mat remains unverified.
