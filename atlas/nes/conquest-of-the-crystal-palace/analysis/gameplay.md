# Gameplay familiarization — round 1

Title framebuffer at 120 frames identifies Conquest of the Crystal Palace, copyright 1990, NES US English. Exact revision not independently identified; image SHA256 in workspace.json.

Sources (retrieved 2026-11-27; external claims are hypotheses, never classification evidence):
- https://www.neoseeker.com/conquest-of-the-crystal-palace/cheats/nes/ : title-screen A+Select, B+Select, A+Select then Start supposedly enables powerup shortcuts. Holding Select with Right supposedly enables invincibility. Sound test supposedly uses A+B+Select at title. Not yet tested.
- https://etherealgames.com/nes/c/conquest-of-the-crystal-palace/preformatted-cht-file-action-replay-game-genie-us/ : RAM hypotheses: stage $002B, lives $0074, jump shoes $0079, crystal $0099, invulnerability $0768, player health $0540, dog health $0541. Stage value domain/transition contract unknown; investigate consumers before edits. Do not use ROM Game Genie edits.
- https://gamefaqs.gamespot.com/nes/587198-conquest-of-the-crystal-palace/faqs/21720 : search snippet calls stage 1 Mount Crystal; full guide fetch unavailable.

Confirmed local: reset without input and 120 frames displays title. Start press 2 frames/release, then 100 frames is under observation. Need determine crystal selection and gameplay controls, then stage transition contract, later areas/boss/ending.

Local structural shortcuts confirmed: $3F main mode5, $40 state0, $41/$42 zero and stage$2B=1..5 enter the normal per-stage initializer. Preserve initialized global state by restoring stage1-loaded snapshot. Setting crystal$99=0 and max-health globals already initialized from intro keeps health14. Startup transition400+60 frames leaves stage-name banners for later areas; additional360 frames then50 frames of right+attack, right+jump and down+A produces actual gameplay state. Stage1 mountainous terrain, stage2 columns/temple, stage3 golden cavern and stage4 golden cavern and stage5 stone palace banners locally confirmed. Source RAM addresses were hypotheses; local dispatcher/initializer decoding and output now substantiate stage usage. These are artificial-state observations, not natural routes through prior bosses.
