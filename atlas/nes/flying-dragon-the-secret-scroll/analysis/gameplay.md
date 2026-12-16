# Gameplay research — round 1

Local title capture identifies **Flying Dragon: The Secret Scroll**, English Culture Brain/Nintendo of America, copyright 1988. USA/NTSC likely; exact revision unverified. Local evidence: round-001/menu.png.

Manual: https://www.gamingalexandria.com/highquality/NES/Flying%20Dragon%20-%20The%20Secret%20Scroll/Flying%20Dragon%20-%20The%20Secret%20Scroll%20-%20Manual.pdf (page 8). Start opens mode menu; Select cycles Beginner/Professional/Password; Start selects. Password letters change with Up/Down and A/B advance. Page 19 says Select drinks magic water in matches; Start pauses. Menu mechanics remain to be tested.

https://gamefaqs.gamespot.com/nes/587285-flying-dragon-the-secret-scroll/cheats lists BAAA = World Tournament, HFBT = second World Tournament, AASO = Elimination Mode. These are sourced hypotheses, not classification evidence; test late-mode passwords after preserving natural startup snapshot. No ROM/assets downloaded.

Initial Start held during introduction appeared to skip to title by frame 319; release recorded. Intro ran from reset through 229 frames beforehand. Calls bounded to 30 seconds; detailed RPC responses retain actual frame counts.

Confirmed local recipes: six-frame Select/neutral pulses reliably move menu selection. `menu-snapshot.json` plus neutral6, Select6/neutral6 reaches Professional; another Select6/neutral6, Start6/neutral6 reaches Password. Password A is tile value $4A; up increments. Natural BAAA (up6, then four A6/neutral6 confirmations) accepted and displayed World Tournament. Manual name for AASO differs from walkthrough (training class), so keep its precise mode unverified.

Walkthrough https://gamefaqs.gamespot.com/nes/587285-flying-dragon-the-secret-scroll/faqs/9255 supplies health RAM $29 and distinguishes journey/combat. Local initialization sets $29/$2A=$40; patching $2A=0 during combat caused enemy defeat. Local decoded NMI decrements $A3/$A4 countdown; zeroing these skipped bracket waiting and exposed combat. Both are artificial-state routes, not natural victories. Later opponent at stage14 was visually visited; ending was not.

Redirect confirmation (local, artificial-state shortcuts): inherited password state034Dbit0=1 causes phase4 to choose combat; stage4/route4/node18 plus034D=2 and fullphase4 initializer reaches side-scrolling journey phase5. Completing its16-step intro via0493=15 entered activeC0=4; neutral12/right+A12/left+B12 exercised platform movement/actions, objectX56->64->48. See redirect/r1-20261211-contracts/journey-active/step-2.png and scenarios.

Source-supported late route: phase0D fixedF38B uses75/76;75=30/76=0 advanced stage14->15. Phase23stage19 branch enters terminalphase8. Default gate produces graph50 bad-ending narrative about fake Mao;96>=4 plus031B=3F produces graph51 alternate narrative WELL DONE RYUHI / YOUR MISSION IS. Both visually captured with exact recipes in scenarios.json; neither is natural completion or full credits proof. No new external guide claims used.

Round2 local artificial follow-up: active journey +72actualframes; good terminal +68actualframes reaches YOUR MISSION IS ACCOMPLISHED. Fullphase4stage7/034D4 andstage13/034D8 initializers, intro0493=15, each84actualframes, reach distinct side-scrolling scenes withC0=4 and action updates. Recipes in scenarios.json and round-002/later-area-results.json. No new external facts, natural-route or full-credits claim.
