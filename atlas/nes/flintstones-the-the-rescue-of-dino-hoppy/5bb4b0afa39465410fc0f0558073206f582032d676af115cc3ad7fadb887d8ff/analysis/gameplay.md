# Gameplay findings — round 1

Title observed locally: The Flintstones: The Rescue of Dino & Hoppy, 1991 Taito, Nintendo licensing. Likely US version; no hash database identification claimed. `r001/title.png`, `r001/intro.png`.

[GameFAQs cheats](https://gamefaqs.gamespot.com/nes/587283-the-flintstones-the-rescue-of-dino-and-hoppy/cheats): Japanese-only debug/super-debug title sequences exist, requiring the flashing start prompt. Region mismatch means unconfirmed here; do not assume they work. Normal startup at frame 90 lacked prompt, start then was ineffective; frame 181 shows prompt.

[GameFAQs walkthrough](https://gamefaqs.gamespot.com/nes/587283-the-flintstones-the-rescue-of-dino-and-hoppy/faqs/49363) search indicates world map, basketball minigame and village progression. Route/mechanics require local confirmation.

[Ethereal Games Action Replay listing](https://etherealgames.com/nes/t/flintstones-rescue-dino-hoppy/preformatted-cht-file-action-replay-all-regions/): suggests energy at $0308=3, lives $0305=2, coins $030b=$ff. These are hypotheses for this version, not yet patched or confirmed. No ROM or extracted assets downloaded.

[53lu collected cheats](https://gamegenie.53lu.com/cheats/nes/flintstones-rescue-dino-hoppy.html) suggests level selector $0303, invincibility $03af, stage enemy/boss health $03d6/$03d7, charge $0312. Local decoder confirms many stage-specific comparisons on $0303 (including $0a,$11,$12,$13); this supports investigating stage initialization, not blind arbitrary RAM. $0301 is a mode with startup init/transition logic and active gameplay value5; `r001/stage-decode.json`. Region/cheat validity still requires observed scenes.

Natural route confirmed: boot idle200 frames, Start2/release60 => intro; Start2/release180 => stage 0 gameplay with Fred, energy/lives HUD. `game1.snapshot.json`/`game2.snapshot.json` retain these states. Stage identity $0303=0 consistent with rendered starting village. No patches yet.
