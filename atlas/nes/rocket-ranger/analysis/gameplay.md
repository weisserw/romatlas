# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Rocket Ranger

English-language Kemco/Seika screen ©1990 (r1/menu.png), title logo (r1/title.png), Leutonians in bank 0, consistent with USA. Exact revision unknown. https://www.world-of-nintendo.com/manuals/nes/rocket_ranger.shtml (NES-2R-USA transcription) suggests Start at title, D-pad and A for base menu, assigning agents on world map, transferring Lunarium, choosing destinations, guarding with directions and punching with A plus direction, aiming at moon guards with A. Collect five parts and enough Lunarium to launch from Rocket Lab. No password used. Do not assume other platform takeoff mechanics. Fixed $C5C7 checks $02A8 >= 5 then $0206 >= 200. Test from pre-selection snapshot. Local results in scenarios.json.

### Confirmed locally

See [scenario checklist](scenarios.json). Starting on frame 1095 with Start, then A through the chapter, reached the home menu. D-pad wraps, A enters. The Atlantic marker permits an early zeppelin encounter. Right transferred a unit into the pack. Chapter 2, lunar guards, final alien and embrace ending were reached artificially. Map destination overrides also produced cloud and night flight, boxing and a temple. No direct password, natural completion or full agent campaign verified.

### Round 1 redirect

[Active boss and defeat route](redirect/r1-gaps/review.md) from the saved home state. The earlier movement trial was inside the voice. After another 146 frames from boss, direction and A produced active combat. $02F1=$81 during combat and fresh A through results led to the loss article, occupation artwork and palette animation. Artificial only.

## US release identification

[NesCartDB](https://nescartdb.com/profile/view/207/rocket-ranger) and [GameFAQs](https://gamefaqs.gamespot.com/nes/563454-rocket-ranger/data) both list Rocket Ranger for the US NES in June 1990. The [US manual](https://www.world-of-nintendo.com/manuals/nes/rocket_ranger.shtml) connects War Room agents and action sequences to collecting rocket parts at five labs. The release year comes from the catalogues, independently of the story date. See [scenarios](scenarios.json) for local combat, map and launch tests. Later scenes reached with shortcuts do not demonstrate a full ordinary playthrough.
