# Redirect round 1

Input [pass-001a](../../maps/pass-001a.json), SHA-256 e30203b732deef7f028db0504e942177433941566676bd4bd544b49e12015734, [commentary handoff](round1-commentary.md). No map changes. [Review, exact ledger, methods and evidence](../redirect/r1-returns/results.md), [leads](../leads.json), [scenarios](../scenarios.json). Three ready IDs, four blocked. No toolkit issues found in [report](../toolkit-issues.md).

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

* R1-roof-trigger proposes +1 code at file 0x0ACA2 $AC92 [4,5,14,15]. [Biased callback](../redirect/r1-returns/trigger.txt), [fetch](../redirect/r1-returns/trigger7f.json), [control](../redirect/r1-returns/trigger4f.json). Correct $AC91's description too.
* R1-motion-vectors corrects ID 74 label/evidence for nine collision sweeps. No gain in bytes.
* R1-coverage supplies [629 additional artificial starts](../redirect/r1-returns/additional.json), 1,337 bytes including $AC92, verified against all input instruction starts and bank translations. Retain natural precedence. [Methods](../redirect/r1-returns/results.md) document house loops and artificial [ending](../redirect/r1-returns/film2.png). Consider updating those comments.

If accepted, four isolated bytes 0x0AF18, 0x18605, 0x1D8A9, 0x1F98A remain. See [scoped rejections](../redirect/r1-returns/results.md#remaining-rejections) for independent comparisons and specific counterexamples. No further actionable avenue identified on present evidence. Return combined batch to disassembly, then current-source commentary and redirect.
