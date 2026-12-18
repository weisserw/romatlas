# Gameplay research

At initialization, no research had been performed. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Gumshoe (Nintendo 1986)
Local frame [title](r1/title.png), US identification by coordinator's headerless CRC32 BEB8AB01 and PRG SHA1 2fa68bba2d10cf6bd0e2be61ae29173925d42165 matching https://nesdir.github.io/BEB8AB01_USA.html. No independent revision identification. Manual transcription https://www.world-of-nintendo.com/manuals/nes/gumshoe.shtml and https://gamefaqs.gamespot.com/nes/587322-gumshoe/faqs/48164 suggest four timed autoscrolling phases, a diamond per phase plus another in phase 4, checkpoint respawns and a rescue gated by all five. Zapper triggers start, jumps and object interactions, Start pauses. These are route hypotheses. Standard debugger controllers lack Zapper input. CPU $4017 bit 4 poll at G3:$98F8 clears $C5 before title dispatch. Start 5 frames + 90 released at frame 150 left title unchanged. A direct $C5=1 edit also failed. Switching $24 to zero instead gave [ransom screen](r1/init.png) after 160 frames. Test initialized stage transitions through $DB/$E7, then inspect final state handling.

[Round 1 routes](scenarios.json) confirmed autonomous attract play and four phase indices. G3 $881F prepares attract mode through the same $883E initialization. Frame 151 after forcing $26=2 provides the phase transfer point. $24=0 changes from demo to live mode. Start edges were exercised with neutral releases. [Final sequence](r1/end.png) and [game over](r1/over.png) came from state edits. Neither demonstrates normal victory. The $17 actor setup is partial, and ordinary Zapper-based jumps, targeting, diamond collection and boss defeat remain unconfirmed.

## Round 1 redirect — encounter and rescue

[Follow-up routes](scenarios.json) used the game's own phase index 4 entrance and section $26 lead-in. [Arena](redirect/r1-883d/arena.png) and [active boss](redirect/r1-883d/fight.png) show the player and tiger. The simulated damage threshold led through slot-zero changes to the camera crossing. Separate timed shortcuts showed [five icons](redirect/r1-883d/finish.png), [the rescue](redirect/r1-883d/rescue.png) and a G3 return. The shortcuts are independent artificial scenarios, not a single uninterrupted completion. No distinct credit sequence is implied by the fourteen handlers, which schedule departure after the message. No natural Zapper or collection claim.

## US release identification

The title frame and matching US cartridge checksums above identify Gumshoe. [GameFAQs](https://gamefaqs.gamespot.com/nes/587322-gumshoe/data) and [Nintendo Life](https://www.nintendolife.com/guides/best-first-party-nes-games?page=2) agree on 1986 for the US NES release. Month listings vary, so the public description uses the year alone. The [Ultimate Game Guide](https://embraceware.com/en/apps/ultimate-game-guide/nes/gumshoe/) describes firing at Stevenson to make him jump. This describes play with the original peripheral.
