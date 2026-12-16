# Game familiarization (round 1)

Identity: Fun House, NES, Hi Tech Expressions, 1991, strongly confirmed by local title capture analysis/r01/begin.png and displayed copyright. Exact revision unverified.

Manual transcription: https://www.world-of-nintendo.com/manuals/nes/fun_house.shtml . A moves forward, left/right rotate, B throws tomatoes, Start begins; clear targets then collect key, 72 rooms; warp cubes skip ahead. External descriptions remain hypotheses until tested. Local corrected Start input reached floor 1 room 1 introduction (analysis/r01/actual-room.png).

Walkthrough: https://gamefaqs.gamespot.com/nes/587290-fun-house/faqs/51003 (Terotrous, 2007). 12 floors with six rooms each; reported warp route 1-6→4-5, 6-5→8-5, 9-5→12-1. These later routes untested. No direct built-in room selector established. Room-init RAM contract is the concrete next shortcut investigation.

Important API discovery: NES emulator.input requires buttons array, not shared protocol's button/pressed pair. Actual supported input route in analysis/r01/corrected.py; prior scripts issued ignored keys and therefore prove attract/startup execution only.

Round2 evidence reuse: redirect recovered RAM03D5 room selector1..72 and supported CAC3 initializer continuation. Artificial visits to9/25/49/72 exercised movement/shoot/turn; final-room completion flags/timer exposed congratulations, cheerleader and full credits. See analysis/scenarios.json and analysis/redirect/r01-20261212-a/ending-recipe.json/result.md. These supersede the prior deferred shortcut question; no natural later-room reachability or exhaustive named-mechanic claim. Saved accepted contextual fetches reused without unchanged replay during round2 classification.
