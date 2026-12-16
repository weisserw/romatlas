# Gameplay research — round 001

Title framebuffer confirms Friday the 13th NES. Region/revision unspecified beyond immutable image identity in workspace.json.

Manual: https://www.world-of-nintendo.com/manuals/nes/friday_the_13th.shtml — map, side view and cabin interiors; Start opens map/counselor selection; cabin navigation and item mechanics provide distinct systems. Tested routes recorded in scenarios.json.

Research hypotheses: https://gfac6502.github.io/friday-the-13th/ram-map.html (unverified version; confirmed locally only where explicitly stated). Main-game RAM $500 identifies trail (0 lake loop, 1–3 caves, 4 boating, 5 outer loop, 6 cave loop, 7–14 forests). $503 children, $504 counselors, $505 player health, $506 weapon, $507 counselor, $508 time of day; $51C Jason health; $522 knockouts; $591 cabin; $592/$593 encounter state. Prefer source-supported transition initialization over changing trail alone. $360/$370 player position. These are experiment hypotheses, not classification evidence.

https://gfac6502.github.io/friday-the-13th/rom-map.html supplies candidate consumer locations for names ($8AEB), weapon damage ($DF2D), zone info ($9806/$9885), and patrol ($B62F). Addresses appear CPU aliases; verify bytes and consumers before annotation.

https://tasvideos.org/6001S — strategy notes say Jason losing all health ends a day. https://gamefaqs.gamespot.com/nes/563418-friday-the-13th/faqs/75279/single-page-view — three days and final Jason victory. Ending/day shortcuts will test local consumers; no natural reachability inferred from patches.
