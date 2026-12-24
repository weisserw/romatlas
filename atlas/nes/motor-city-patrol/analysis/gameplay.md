# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Motor City Patrol

Matchbox licensing and 1990 Source title confirmed locally. NES English under NTSC, exact revision unconfirmed. [The Admiral's NES guide](https://gamefaqs.gamespot.com/nes/587473-motor-city-patrol/faqs/52642) suggests B acceleration, A fire, Down braking, Select precinct map and a five-warning dismissal. [Scenarios](scenarios.json) confirm steering with B plus left, Select map and Start pause. Use left+B for 23 frames after the street snapshot, then B for 200 to clear the station. Straight B tended to stick against it. No reliable shot or siren confirmation. No password or boss route established.

The local $9FAD increment path rolls day $6D after seven and precinct $6E after five. Set both before $C379 to run the report and initialize play. Parks night and Waterfront daytime patrols confirmed, along with a wanted bulletin, upgrades, warning dismissal and completion bonus via artificial routes. The completion screen directs the player to precinct one. No evidence of a separate credits sequence there.

Redirect 1 artificial [routes](redirect/r1-movement/results.md) confirm Up+A+B toggles flashing and consumes one round. The first secret warp requires a nonzero shot timer with center cell in X 6–9, Y 72–77, then a button after the message. The final pickup displays 2000 points and warning clearance. Both deferred precincts initialized through $C379.

## US release identification

[Motor City Patrol on MobyGames](https://www.mobygames.com/game/15055/motor-city-patrol/releases/) lists the US NES release in 1992. [Arcade History](https://www.arcade-history.com/?id=55384&n=motor-city-patrol-model-nes-5m-usa&page=detail) corroborates that year and describes speed traps. The earlier source copyright date on screen does not date the US release. The local district and day/night routes support the patrol description in archive-options.json.
