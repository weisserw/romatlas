# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

T&C Surf Designs, Wood & Water Rage (NES US likely, LJN 1987 on title, exact revision unknown). GameFAQs https://gamefaqs.gamespot.com/nes/587722-tc-surf-designs-wood-and-water-rage/faqs/25756 suggests left+B board jump and alternating sports in combined mode. https://www.youtube.com/watch?v=QxmngfKrQUk description suggests down+A then right and up+B at the wave, reports play through Round 26 before loss. Manual https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/TC-Wood-Water-Rage-Game-Manual.pdf describes pier and life losses. Guide material is hypothesis only. Local [routes](scenarios.json) confirm Start to menu, Select twice for surf, Start then A or B character, moving street and wave play, jumping surfer, score, and RAM-assisted later rounds. Pier not separately confirmed. No password required. $8658 polls both ports, $0703 bits from high to low A B Select Start Up Down Left Right. $C7D8 debounces pause. $0700 bit zero selects sport and high bits hold zero-based round for single-sport. $5A=2 after menu reduction advances by one instead of two. $47 life, $0707 bit 1 triggers finish, $0711 tracks sequence. See investigation for limits.

## US release identification

The local title screen carries the 1987 LJN copyright. [GameFAQs](https://gamefaqs.gamespot.com/nes/587722-tc-surf-designs-wood-and-water-rage/data) lists the US name T&C Surf Designs: Wood & Water Rage and a 1988 release. [NesCartDB](https://nescartdb.com/profile/view/819/tc-surf-designs-wood-and-water-rage) corroborates the year. [MobyGames](https://www.mobygames.com/game/18421/town-country-surf-designs-wood-water-rage/) describes the option to alternate skateboarding and surfing. Both sports were played separately in the recorded tests.
