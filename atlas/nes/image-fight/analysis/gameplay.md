# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Image Fight, round 1

Title and Irem America licensing screen support US NES, revision uncertain. [Axion9's NES guide](https://gamefaqs.gamespot.com/nes/587350-image-fight/faqs/15980) suggested A+B and Start followed by Select. Local controller-one-only attempts after 300 neutral frames (A+B 4, A+B+Start 4, release 50 or A+B+Start 20, release 25) showed the introductory projector text. Holding all three for 120 frames reached first stage startup. Presses before cursor appeared (90 idle then combination 3 and release 90, or 190 idle then AB 3, AB Start 3 and release 65) missed menu entry.

Bank 13 $A04E ANDs held bits $17 and $19 from BOTH ports and requires both high bits. Validated menu with 300 idle, P2 AB and P1 AB Start 8, release both 28. Select 3 then release 5 moved $0331 from 0 to 1. $A089 wraps at 9. Start confirms. Movement and firing visible with directional and B inputs, A accelerates projector text via $842B. Player records at $0330/$0340, active stage $12. Normal stage 1 and artificial starts across the rest showed scrolling, enemies and projectile handling. See scenarios.json for exact routes. $A2CB progression table routes stage index 7 to ending and 8 through a separate return to 5. Full credits and second loop not tested.

### Public description check

[NesCartDB](https://nescartdb.com/profile/view/426/image-fight) and [Arcade History](https://www.arcade-history.com/game/55222/image-fight-model-nes-f9-usa) identify Image Fight as a 1990 US NES release. [Classic Games](https://classic-games.net/nes/image-fight-nes/) and [1CC Log](https://1cclog.blogspot.com/2022/10/image-fight-nes.html) describe five graded training stages and a penalty stage for poor performance. The local nine-stage menu and separate return from index 8 to 5 fit this description. No claim of a naturally observed failure threshold.

### Redirect 1

The artificial [boss continuation](redirect/r1-bank/results.md) reaches SPECIAL GAME START and returns to stage index 0 with loop flag 1. The earlier uncertainty about the first return is resolved. No natural clear or credits claim.
