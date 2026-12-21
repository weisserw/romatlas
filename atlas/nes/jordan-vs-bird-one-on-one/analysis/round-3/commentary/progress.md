# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 handoff on pass-002

Current-source readability complete for the header and all 16 PRG banks. No classified ranges deferred. Structural classification remains 131085 of 131088 bytes, with 35117 code and 95968 noncode. See [remaining physical questions](uncertainties.md) for the three unknown bytes and uncertain field interpretations. Editorial audit pending.

Both frozen identities changed from pass-001. Preserved the entire [prior tree](../analysis/round-2/commentary/) before preparation. The two generated assembly versions differ only at the three newly classified intervals. Matched the physical partition, unchanged evidence and execution views, checked the prior verified source and ROM identities, then carried valid review with updated line references. [Local migration helper](../analysis/c2.py) is specific to this checkpoint and would overwrite later edits. All 1124 scaffold entries and 1235 fragments covering 594 distinct named units reviewed. Checked code coverage, source references, labels, numeric direct operands and long stretches between comments.

FacingValues now records two word values. SkippedContactReturn and SkippedStrategyReturn preserve the redundant exits without implying execution. Clarified both pursuit paths, pad input, the gravity step shared across bounce and jump updates, player field selection during dunks, and the blend lookup overlap. No new structural proposal.

Fresh commentary.py verify passed byte-identical after edits and at handoff. Final [verification](verification.json) records game.asm SHA-256 bcaf486b2b31790413eb058f758bd05d6d53fb89bdf13205f77b9722170455b7. Refreshed [reading copy](reading-after.asm) SHA-256 95c65e329ae8b83d81759f2c5daa9093604c01f3343c0f656c3396f73092606d. Baseline, phase1-state, current map and analysis state SHA-256 b799ee488864511f9470acb2afdef9067346d8e76bae95996254c1b08686e3f8. No toolkit issues found. See [report](../analysis/toolkit-issues.md).

## Final editorial handoff on pass-002

[Editorial acceptance](editorial-audit.md) passed after redirect r2. Updated caller, rim test, pursuit, sequence and copied table notes. [Audit](audit.json) reviewed 1124 entries and 1243 unit records, verified byte-identical and refreshed reading-after.asm SHA-256 bb0cece06d76100e3d62b7de3560f139d71d23b612eb6be1522ad89faf37624f. No editorial deferrals. Classification incomplete at $1E64A–4B and $1E908. No toolkit issues found.
