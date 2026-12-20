# Round 1 handoff — incomplete
ROM classification: 99.99% (262129 / 262160 bytes classified; 31 bytes unknown).
Use analysis/state.json, maps/current.json and generated/pass-001b, verified in [pass-001b](pass-001b-verification.json). Prior pass-001 predates the RAM copy template annotation. IronSword NTSC AxROM. See [progress](progress.md) for exact offsets, [investigation](investigation.md) for sources and [scenarios](scenarios.json) for normal Start, eight patched passwords, final boss, victory and credits. No prior leads. One [missing feature](toolkit-issues.md) for RAM upload views, no blocker. No toolkit changes.

Commentary should review all classified source including overlapping skip idioms, bank service contracts, data explanations and disconnected handlers. Redirect should test isolated exits, $B145 palette boundary and repeated $FFE3 tails per investigation. No natural reachability claim from artificial scenarios.
