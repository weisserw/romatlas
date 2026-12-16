# Round001 disassembly handoff

Incomplete; one substantive pass complete. Next: full current-source commentary, then redirect. No terminal-exhaustion claim.

ROM classification: 53.61% (140531 / 262160 bytes classified; 121629 bytes unknown).

Kinds/counts {'Data': 2287, 'Image': 131072, 'Code': 7172}; 3462 evidence-bearing regions. Exact per-bank code/data/unknown and hashes: [summary](../round-001/summary-final.json); [progress](../progress.md). Unknown complement saved. Header16, all CHR131072, PRG code and generic uniform data classified. CHR asset semantics not recovered.

Checkpoint maps/round-001-disassembly.json; generated/round-001-disassembly; analysis/round-001-disassembly-verification.json confirms ok/byte_identical true. Input SHA583d207b3c0c51dbabb5f5243c80d873f9de599a7a1632d9f1fd8c17042e1968 unchanged. Map SHA27bd7cdef7ca16698d11b40d200ce609451a23bd24aa694108fce8303de42b7e; internal state SHA27bd7cdef7ca16698d11b40d200ce609451a23bd24aa694108fce8303de42b7e. Initial baseline separately verified.

2855 accepted physical opcode starts (1384 natural, 2395 artificial, overlapping sets); classification and editorial review separate. Static code may be unexecuted. Evidence/recipes in round-001, gameplay.md/scenarios.json. Title Gargoyle's QuestII confirmed. Natural menu/password/narrative; accepted artificial Gibea-source village and final-readiness-source castle. Movement/exit alternatives exercised, no combat/boss/ending. RAM0034=200 resets168; one-field position shortcut failed. Need authoritative actor/door transition contract. Interrupted long intro remains resumable from intro-progress snapshot; don't rerun already invalid inputs.

Consumed leads: none. Produced: R1-ACTOR-TRANSITION (blocked contract), R1-PASSWORD-CONNECTED (ready), R1-DATA-BANKS (ready). Correct password consumer decode physical1FB83..1FC3F fixed bank15, buffer0590..059E, cursor0..14 and A/B submit. Entry Start ignored; A succeeds. Earlier wrong-reset/wrong-CPU decoder probes preserved but superseded and not annotation evidence. Follow supported connected validator/data and actor writers; don't repeat unchanged collision routes or arbitrary RAM edits.

Toolkit: NES-001 confirmed shared-protocol/NES input schema mismatch, workaround buttons array; no blocker. [Report](../toolkit-issues.md). Toolkit/configured binary unchanged. Readability audit not performed in this phase.
