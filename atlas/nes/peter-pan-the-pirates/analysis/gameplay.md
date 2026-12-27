# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1, Fox's Peter Pan and the Pirates

NES English title, THQ / Equilibrium credit sequence, matching US manual, exact revision unconfirmed. [Manual pp 4–5](https://www.digitpress.com/library/manuals/nes/Peter%20Pan%20%26%20The%20Pirates.pdf#page=4) suggests Start through introduction, A jump, Up+A fly then steer, B sword, Start pause, A+Start music toggle, defeat pirates and confront Hook. Tested title and dialogue Start, walking, flight and attack inputs in [scenarios](scenarios.json). No password assumed. C5 menu has an alternate Select+A+B chord incrementing $63 through 8 and a timed demo, untested manually. CB0A bounds the selector and loads nine sets via PRG 12. Stages 0,3,6,8 reproduced forest, ice and two ship layouts. C302 identifies final area by $36=8 and $4C >=10. Final enemy record $0390 starts 0B 58 38. Matching coordinates produced contact and health loss. Victory was forced independently via D1C5 event $64. No assertion of naturally defeating Hook or reaching all endings.

### Cartridge identification

The PRG and CHR CRC32 values computed separately over physical [16,131088) and [131088,196624) are 84D51076 and 797D6CA4. Both match [NesCartDB's US NES-5P-USA cartridge](https://nescartdb.com/profile/view/831/foxs-peter-pan-the-pirates-the-revenge-of-captain-hook), confirming the 1991 commercial release and matching chip contents. [MobyGames](https://www.mobygames.com/game/34494/foxs-peter-pan-the-pirates-the-revenge-of-captain-hook/) also records the subtitle The Revenge of Captain Hook. The US manual describes the flight meter on page 5.
