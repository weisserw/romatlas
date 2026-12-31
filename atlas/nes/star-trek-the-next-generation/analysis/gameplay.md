# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 · Star Trek The Next Generation, NES

The coordinator matched PRG CRC E575687C to [NES-NX-USA, September 1993](https://nescartdb.com/profile/view/544/star-trek-the-next-generation). Local legal and title screens, names and controls agree. No more specific revision assumed.

The [NES manual transcription](https://www.world-of-nintendo.com/manuals/nes/star_trek_next_generation.shtml) and [manual scan](https://www.digitpress.com/library/manuals/nes/Star%20Trek%20-%20The%20Next%20Generation.pdf#page=4) suggested A to confirm, B to advance briefing, Select to toggle navigation or exit crew screens, directions and A to choose crew and functions. Passwords restore rank. Further intended mechanics include impulse steering, orbit, sensor scans, beam targeting and chip polarity changes. Mission difficulty rises with rank.

[Scenarios](scenarios.json) record the successful natural title, bridge, helm and tactical route, O'Brien's orbit gate, and Riker's mission update. The page 6 compare loop at $BEEE reads seven padded names at $BF8E and compares to RAM $80 after converting spaces to zero and letters to 1–26. First five entries LORE, SELA, SAREK, SOONG and VASH correspond to rank indices. OVERRIDE and WHOOSH have distinct handlers, untested. Writing VASH to the editor and pressing A yielded rank 4, Klingon briefing and the engineering grid on a subsequent branch. A Captain success via RAM edits showed VASH again and B returned to briefing. $9E74 compares rank with 4 and bypasses promotion at that value. No separate boss or campaign finale established. No manual claim used as ROM classification evidence.

## Redirect 1 • artificial Captain encounter

[Route](redirect/r1-boundaries/route.py) and [results](redirect/r1-boundaries/review.md) supersede the deferred encounter and orbit questions. Scenario one is enabled for rank four. Course scene plus selected row and Right, A travel to secondary sector, then back to sector zero. Grid success sets movement mode 3. A held with overlapping transporter sprites charges the lock. Virus beam down needs enemy range high zero and damage at least 100. The final explosion leads to Earth saved, Captain VASH and another mission. No separate credits route found. Special mission mode also permits A+B+Select to trigger destruction. All confirmed with RAM assistance only.

## NES release check for the public description

[GameFAQs](https://gamefaqs.gamespot.com/nes/587649-star-trek-the-next-generation) confirms the English title Star Trek: The Next Generation and Picard's holodeck training premise. [NESCartDB](https://nescartdb.com/profile/view/544/star-trek-the-next-generation) lists NES-NX-USA in September 1993 with PRG CRC E575687C. The existing description agrees with the release and the locally exercised bridge stations.
