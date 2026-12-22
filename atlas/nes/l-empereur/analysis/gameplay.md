# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 — L'Empereur, English NES

Title and US license screen in d1/n5.png, NES-QV-USA [manual transcription](https://www.world-of-nintendo.com/manuals/nes/lempereur.shtml), exact revision unresolved. The manual suggests Start to skip, directions to choose, A to confirm, B for cancel or data, left for yes, right for no, four campaigns and 46 cities. These informed the route in scenarios.json. Confirmed Start during title, direction changes, A/B and left, the scenario list, demo and war prompts, European map, foreign and army commands, resource view and ending the command turn. Right as No and watching a full demo remain untested. Starting in 1806 gives Emperor commands immediately. No password needed. Full campaign objective is unification. The 46-record check at bank 1 $9D73 provides a local clue to an ending route. On success it stores 3 at $6FEB. Local testing bypassed that condition through the interpreted stack, reaching an animated sunrise, without completing a campaign. No evidence of distinct platform-style bosses or bonus stages. See d1/route.jsonl, scenarios.json, investigation.md.

## US release identification

[GameFAQs release details](https://gamefaqs.gamespot.com/nes/587411-lempereur/data) and [NesCartDB](https://nescartdb.com/profile/view/1053/lempereur) agree on L'Empereur, Koei, US NES release in 1991. The [US manual](https://www.world-of-nintendo.com/manuals/nes/lempereur.shtml) describes the command hierarchy and access to foreign policy as First Consul or Emperor. The 1806 scenario's Foreign menu supports the latter role locally. The release date refers to the US edition, without a claim about the exact ROM revision.
