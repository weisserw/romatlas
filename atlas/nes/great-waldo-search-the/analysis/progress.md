# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized workspace (SHA-256 in workspace.json), no checkpoint or ready leads. Baseline pending. Output, verification and findings pending.

### Round 1 disassembly complete, pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Internal map](state.json) has 259 Static annotations. 12,800 Code and 249,360 non-code bytes (177,152 Image, 55,873 Data, 15,295 Padding, 1,040 Text). Header 16/0 classified/unknown, each PRG bank 0–15 has 8192/0, each CHR page 0–31 has 4096/0. [Physical bank counts](r1-counts.txt). [Investigation](investigation.md) documents vector and graph checks, MMC1 contracts, data evidence, and reachability limits. No incoming leads. [Scenarios](scenarios.json) include ordinary play through the first search, RAM-assisted later realms, final search, bonus, pause, timeout, victory and credits. Trace samples were checked for conflicting starts.

Validated, saved state, exported [current](../maps/current.json) and verified [pass-001](pass-001-verification.json) byte-identical against input. [Baseline](baseline-verification.json) also byte-identical. Map SHA-256 55b07c5cb75aeb22aa0f3b99fc8e7e12d8ea1a46bad3d30988c4705c84c871d7. No toolkit issues found. [Report](toolkit-issues.md). Next phase is independent commentary and editorial review. Structural classification does not establish source readability, natural reachability or complete fidelity of gameplay.

## Round 1 · commentary active

Input pass-001, verified map SHA-256 55b07c5cb75aeb22aa0f3b99fc8e7e12d8ea1a46bad3d30988c4705c84c871d7. Coordinator confirmed contiguous evidence-bearing regions and reported percentage before commentary. Full current-source review pending.

### Round 1 commentary handoff, pass-001

[Commentary progress](../commentary/progress.md) records all 259 regions and 340 units reviewed across the complete image, no deferred source and no structural changes. [Fresh byte-identical verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm), [uncertainties](../commentary/uncertainties.md). Existing [scenarios](scenarios.json) informed screen names. No new emulation. No toolkit issues found. [Report](toolkit-issues.md). Redirect and final acceptance remain separate.

## Round 1 · redirect active

Input pass-001 and verified commentary (game.asm SHA-256 75cf3d6a058fb9aa2db5cf689db151ae41ac52569067af1f6d30c4d7e8ed4557). No incoming ready IDs. Review remaining structural questions before final acceptance.

### Round 1 redirect handoff, pass-001

[Checks and counterexamples](redirect/r1-pass001/handoff.md) · [leads](leads.json). ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown). 12,800 Code, 249,360 non-code. No structural conflicts or ready leads, no proposed or newly accepted bytes. Static checks resolve the command table extent, orb palette subrange and Super Challenge result wording. Existing progression evidence includes later areas and credits. No toolkit issues found. [Report](toolkit-issues.md). Coordinator editorial audit pending.

## Round 1 · final acceptance in progress

No further disassembly cycle indicated. The internal and portable validators passed again. Frozen commentary inputs, state and checkpoint map are identical. The following counts retain the physical breakdown with the handoff. All ranges are inclusive hexadecimal file offsets. Non-code includes the header, image, text, padding and generic data.

| Storage | Range | Code | Non-code | Unknown |
|---|---|---:|---:|---:|
| Header 0 | 00000–0000F | 0 | 16 | 0 |
| PRG 0 | 00010–0200F | 0 | 8192 | 0 |
| PRG 1 | 02010–0400F | 113 | 8079 | 0 |
| PRG 2 | 04010–0600F | 0 | 8192 | 0 |
| PRG 3 | 06010–0800F | 113 | 8079 | 0 |
| PRG 4 | 08010–0A00F | 0 | 8192 | 0 |
| PRG 5 | 0A010–0C00F | 113 | 8079 | 0 |
| PRG 6 | 0C010–0E00F | 0 | 8192 | 0 |
| PRG 7 | 0E010–1000F | 113 | 8079 | 0 |
| PRG 8 | 10010–1200F | 18 | 8174 | 0 |
| PRG 9 | 12010–1400F | 3242 | 4950 | 0 |
| PRG 10 | 14010–1600F | 0 | 8192 | 0 |
| PRG 11 | 16010–1800F | 113 | 8079 | 0 |
| PRG 12 | 18010–1A00F | 0 | 8192 | 0 |
| PRG 13 | 1A010–1C00F | 113 | 8079 | 0 |
| PRG 14 | 1C010–1E00F | 8192 | 0 | 0 |
| PRG 15 | 1E010–2000F | 670 | 7522 | 0 |
| CHR 0 | 20010–2100F | 0 | 4096 | 0 |
| CHR 1 | 21010–2200F | 0 | 4096 | 0 |
| CHR 2 | 22010–2300F | 0 | 4096 | 0 |
| CHR 3 | 23010–2400F | 0 | 4096 | 0 |
| CHR 4 | 24010–2500F | 0 | 4096 | 0 |
| CHR 5 | 25010–2600F | 0 | 4096 | 0 |
| CHR 6 | 26010–2700F | 0 | 4096 | 0 |
| CHR 7 | 27010–2800F | 0 | 4096 | 0 |
| CHR 8 | 28010–2900F | 0 | 4096 | 0 |
| CHR 9 | 29010–2A00F | 0 | 4096 | 0 |
| CHR 10 | 2A010–2B00F | 0 | 4096 | 0 |
| CHR 11 | 2B010–2C00F | 0 | 4096 | 0 |
| CHR 12 | 2C010–2D00F | 0 | 4096 | 0 |
| CHR 13 | 2D010–2E00F | 0 | 4096 | 0 |
| CHR 14 | 2E010–2F00F | 0 | 4096 | 0 |
| CHR 15 | 2F010–3000F | 0 | 4096 | 0 |
| CHR 16 | 30010–3100F | 0 | 4096 | 0 |
| CHR 17 | 31010–3200F | 0 | 4096 | 0 |
| CHR 18 | 32010–3300F | 0 | 4096 | 0 |
| CHR 19 | 33010–3400F | 0 | 4096 | 0 |
| CHR 20 | 34010–3500F | 0 | 4096 | 0 |
| CHR 21 | 35010–3600F | 0 | 4096 | 0 |
| CHR 22 | 36010–3700F | 0 | 4096 | 0 |
| CHR 23 | 37010–3800F | 0 | 4096 | 0 |
| CHR 24 | 38010–3900F | 0 | 4096 | 0 |
| CHR 25 | 39010–3A00F | 0 | 4096 | 0 |
| CHR 26 | 3A010–3B00F | 0 | 4096 | 0 |
| CHR 27 | 3B010–3C00F | 0 | 4096 | 0 |
| CHR 28 | 3C010–3D00F | 0 | 4096 | 0 |
| CHR 29 | 3D010–3E00F | 0 | 4096 | 0 |
| CHR 30 | 3E010–3F00F | 0 | 4096 | 0 |
| CHR 31 | 3F010–4000F | 0 | 4096 | 0 |

### Round 1 final editorial acceptance, pass-001

[Findings](../commentary/editorial-audit.md) · [review](../commentary/review.json) · [audit](../commentary/audit.json) · [reading copy](../commentary/reading-after.asm). Final commentary audit passed, all 259 regions and 342 units reviewed. Fresh rebuild matches the original 262,160 bytes. Redirect findings were incorporated without map edits. No toolkit issues found. [Report](toolkit-issues.md).

## Terminal handoff · round 1 · pass-001

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Whole-ROM structural classification and current-source editorial acceptance complete. The [internal store](state.json), [portable map](../maps/current.json), frozen commentary inputs and [checkpoint](../maps/pass-001.json) agree. Both validators passed. The [redirect checks](redirect/r1-pass001/handoff.md) reproduced exactly, with no conflicting starts, no outstanding [leads](leads.json) and no residual intervals. Execution samples cover 3,310 of 6,046 instruction starts including assisted states. [Scenarios](scenarios.json) and [uncertainties](../commentary/uncertainties.md) distinguish those visits from ordinary play and static inference.

Coordinator checked the [audit](../commentary/audit.json) against the input and current source hashes, all 259 region boundaries, 342 contained units, gap-free code review spans and exact reading-copy expansion. [Final editorial findings](../commentary/editorial-audit.md) supersede the earlier source line numbers in the immutable redirect record. [Archive options](../archive-options.json) retain its plan and handoff. All 12 Markdown paths accounted for under the toolkit selection contract, no scratch documents to omit. No archive, cleanup or publication performed. No toolkit issues found. [Report](toolkit-issues.md).
