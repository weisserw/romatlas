# Gameplay familiarization — round 1

Visual title confirms **Dr. Jekyll and Mr. Hyde**, English NES edition; iNES mapper1, likely USA, revision not independently identified. TOHO Cinevice-Soft and Advance Communication startup splashes. Local captures in round1/ are primary evidence.

Sources consulted 2026-12-05 (instructions are hypotheses until runtime confirmed):
- https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Dr.-Jekyll-and-Mr.-Hyde-Game-Manual.pdf — A jumps; B cane as Jekyll; Up+B psycho wave as Hyde. Jekyll stress transformation and Hyde recovery are distinct systems.
- https://www.vgfacts.com/game/drjekyllandmrhyde/trivia-19068/ — controller2 B at title, controller1 Up/B/Right/Left/Down/Right/Left/A/B/Right/Select/B/Down/Start enables controller2 A stage skip / B form switch. ROM table exactly matches encoded input sequence at physical A020-A02D, consumer A1D5..A1EF checks fourteen entries and writes RAM04A5=1. This flag was patched directly, avoiding lengthy reset replay; artificial states explicitly recorded.
- https://gamefaqs.gamespot.com/nes/563406-dr-jekyll-and-mr-hyde/faqs/35070 — six stages; US repeats some environments; final Hyde stage has a boss and an alternate ending. Not all routes tested.

Reproducible normal startup: reset, trace first50 frames (180-frame request timed out at50, inspect actual state); disable trace and advance240, press/release Start1 frame during splash (did not start); idle to frame913 title; press Start2 frames/release; lengthy intro through frame~1500 reaches park gameplay. Startup delay helper C6AE spins on counters02B0/02B1 against A8, making main-loop input timing slow. Two-frame debug pulses often miss handler; thirty-frame holds work. Never identify a successful stage by patched RAM alone: compare initialized RAM1A/1B and framebuffer.

Supported debug path: title consumer writes04A5; main C843 checks04A5, port2 edge byte22 against maskFFD8 (A), calls stage transition CBC9; bitFFD9 (B) invokes CB0A/E5EB form change. Stage advance EEAC increments1A; initialized stage copy1B. Snapshot plus exact edits and budgets are retained in round1/rpc.jsonl, progression.py and target-stages.py. Target filename numbers in first progression attempts are experiment labels, not proven stage IDs; actual RAM1A/1B and screenshots take precedence.

## Redirect round1 follow-up

Corrected NES input uses complete buttons arrays. From initialized stage6, port2A30/release and bounded source-understood delay-return skips reached wedding and final83D7 delay/jump terminal scene (frames2180/2480). Primary route and selected states: redirect/round1-20261205-a/runtime-buttons.py, ending-final.py and respective logs/frames/snapshots. Artificial route only.

Saved alternate stageA7=6 with saved world/scroll patches and debugB initialized final-stage Hyde (1A6/1B16,alternate1). Persistentphase12 does not imply an uninitialized scene. Left/up/B controls exercised; live world/scroll0160 patch moved to0143 after60frames. Final-stage screenshots and initialized snapshot retained. Boss not identified/spawned; missing encounter-script progression relation/identity, not a demonstrated unreachable boss. See hyde-position.jsonl, hyde6-position.ppm and scenarios.json. No further arbitrary RAM sweep proposed.
