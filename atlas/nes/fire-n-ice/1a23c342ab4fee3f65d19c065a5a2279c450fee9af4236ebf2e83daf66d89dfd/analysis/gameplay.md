# Fire 'N Ice — familiarization
Local identification: literal Fire 'N Ice staff heading and ending text in PRG around physical 0x13400; mapper 4, 128 KiB PRG/128 KiB CHR. Region/revision not independently established.

Sources consulted 2026-12-10:
- Manual https://www.thegameisafootarcade.com/wp-content/uploads/2017/02/Fire-N-Ice-Game-Manual.pdf — Start cancels cinema displays. Select a world with direction+A; choose round left/right+A, B cancels. Menu includes beginning, continue MagicWord, cont. story, quit and edit mode. Edit mode constructs puzzle maps. These instructions are hypotheses pending local tests.
- https://gamefaqs.gamespot.com/nes/587277-firen-ice/faqs/10617 and https://gamefaqs.gamespot.com/nes/587277-firen-ice/cheats — hold Select and press B ten times at title to enable extra rounds 101–150 and sound test. Another search result claims sixteen presses; prefer ten and verify screen result. No ROM/assets downloaded.

Current tested route: reset → 180 forward frames in 30-frame slices: TECMO logo then cinema animation. Start press/release experiment underway. Runtime fetches demonstrate execution only for actually accepted instruction events. No later-stage or ending visit claimed yet.

Next practical experiments: skip cinema, beginning→world selection→representative rounds; identify menu/round RAM from snapshots; use supported transition with round value patch to visit later worlds and final round. Save clean snapshots and exact patches first. Test edit mode and hidden-round menu if easily reached.

Correction: initial scripts used shared protocol button/pressed fields which NES silently ignores; these are no-input cinema observations, not failed Start routes. Real arrays Start tested in menu4 and reached title. Start during fade was too early in world5; options6 shows stable PUSH START BUTTON after 90 frames. Next hold Start ten frames from stable screen.

Additional practical RAM hypotheses from https://etherealgames.com/nes/f/firen-ice/preformatted-cht-file-action-replay-game-genie-us/ : level modifier $00B4; per-world completion bit pairs $0400–$0413, FF/C3 (last world FF/43 leaves final stage). Need local confirmation before stage claim. This enables bounded later-world/final-stage experiments without long puzzles; ROM patches/Game Genie not used.

## Round1 redirect verified progression
Hidden title route now confirmed against this ROM: first hold Select alone2frames to latch E2=80, then ten B rising edges while continuing Select (B2frames/releaseB2frames). Earlier simultaneous Select+B ten times ended at E2=89: the first edge latched80 and onlynine increments remained. E2=8A triggers cinema5 and extra selector mode13/B4=100; Start initializes ROUND11-1. Natural inputs and screenshots in analysis/redirect/round1-attempt01/. No debugger edits in unlock route.
Mode13Start directly consumesB4 (unlike ordinary world selector which recomputes it); patch149 at clean extra-select screen verified ROUND15-10 and representative A/right/B.
Clear contract is sequenced: quotaAB0 initially selects animation18 and sets statebit10, overwriting an early9B0. Only a later9B0 whilebit10 is alreadyset causesstatebit0 and completion. Applying this atfinal10-10 leads to actual monster battle(mode4C,quota1), which is distinct from that puzzle. The same sequenced gate in battle reaches defeated-monster dialogue cinema27, then finalpage7 celebration. All clear shortcuts artificial; source-backed recipes/snapshots/scenarios preserve exact edits. Finalextra149 gate reaches FINAL ROUND CLEAR/cinema3. Credits terminal loop is being checked separately; no fullgamecompatibility claim.

Terminal check complete: main ending page7 reached by forward cinematic progression; after28 source-aware RAM0500/0501 waitcounter shortcuts, page7Complete=FF and actual CPU8196/8199 frame-commit infinite loop fetched. credits-final.png is final queen portrait. Timer edits make this artificial accelerated ending, not a natural full victory. Precise28writes/29historyrows incredits-fast-history.json; no further wait needed.
