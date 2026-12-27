# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001

Reviewed all 1,098 physical regions, including 19,385 instructions (41,963 bytes), 112 non-code regions and both overlapping controller entries. The 827 routine and continuation entries plus data structures occupy 1,619 inventory slices after splitting at provenance boundaries. Checked unit ranges and label locations against game.asm. No unreviewed source or unknown ranges remain. Editorial acceptance is pending.

The fixed bank now describes stage traversal, the NMI split, game objects and contact, palette and audio services. The switched pairs cover encounter waves, scene command returns, audio commands, displaced fragments, movement and individual actor behaviors. Examples include RunEncounterLoop, ScatterStageHeader, TestRideOrDamage, SlidePeriod and DispatchSceneCommand. Data and constants distinguish bank selectors from physical indices. Branch labels include compare registers and distinguish repeated passes by effect. Local authoring material under analysis/c* was for initial preparation only. Do not replay it over maintained source or review.

Fresh commentary.py verify returned byte_identical=true, ROM SHA-256 2813f4b909ce49472f8474931bea5ce809be422044d1bc2c30886fc5703b45bf, source SHA-256 0051c3179c64c3be7d373904598593f4ddcce09501734af2690e302525a88a67. Refreshed reading-after.asm with commentary.py read. See uncertainties.md for semantic limits. No new structural correction proposed.

## Round 1 • final editorial acceptance after redirect 001

[Editorial review](editorial-audit.md) complete. Corrected the fade terminators and possible fill, clarified charge visibility and actor motion, and replaced duplicate routine openings. Checked all 939 distinct named units against their updated source locations. No review gaps remain. The final [audit](audit.json) passed with 1,098 regions and 1,619 inventory slices reviewed, byte-identical verification and a refreshed reading-after.asm. Current game.asm SHA-256 is 3ce4a4acd05d3dbaa38cce8728f53f635a6e74a251f9c59c324ce6e7d3ba322e. The ROM SHA-256 is unchanged.
