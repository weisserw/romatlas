# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace. No checkpoint or prior leads. Baseline pending.

## Round 1 disassembly — pass-001 verified

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Structural pass complete. Header 16 data, PRG0 6565 code + 1627 non-code, PRG1 4073 code + 4119 non-code, CHR0 8192 image. Zero unknown in every bank. Internal state has 50 Static regions with evidence, 10638 code + 5676 Data + 86 Text + 8192 Image. Editorial review pending. No incoming leads. NROM vectors and three dispatch tables support connected code, with independent contracts for four isolated helpers. See [investigation](investigation.md) for evidence and unresolved callers. No residual classification leads.

[Scenarios](scenarios.json) exercised both modes, normal combat, patched win/bonus, ice and electric arenas, and Game Over. [Sampled instruction coverage](pass-001-fetches.json) reached 1490 distinct natural opcode starts spanning 2926 bytes, 1720 starts spanning 3406 bytes including artificial states. No new code outside static candidates. No aggregate drops. Per-sample gains are in report order. Unobserved paths remain static.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Saved analysis/state.json, maps/current.json, maps/pass-001.json and generated/pass-001/game.asm. Next phase is commentary on full current source. [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

## Round 1 — commentary active

Input pass-001, verified map 89cc93ec5ff108b5acf145f44a99a2d154cd4b28346ff91153652f26e62cd2aa. No leads consumed or produced in disassembly. Full source pending.

## Round 1 commentary — pass-001 ready for redirect

[Handoff](../commentary/progress.md) covers all 50 entries and 394 units across the 16-byte header, 8192 bytes in each PRG bank and 8192 CHR bytes. No unreviewed ranges, unknown bytes or structural leads. Current map and state unchanged. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Unproven callers, individual selector use, table overlaps with potential poses and uniform runs are documented in [uncertainties](../commentary/uncertainties.md). No new execution claims. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 — redirect active

Input pass-001 and verified commentary 1f9502b970fdf03d77fff9678c9bc01b685948ba304f7bfc8e8efa3dea3a0907. No pending lead IDs. Check structural conflicts and the roster shortcut.

## Round 1 redirect — pass-001 handoff

[Attempt r1-roster](redirect/r1-roster/result.md) added ordinary two-pad controls and clock/actor watches to the static shortcut finding. Round 33 reached, normal arena, 25-second clock. Checked control targets, pose-seven scripts and shifted results portraits. No conflicts or added/updated lead IDs, zero proposed or newly accepted bytes. Header 16, PRG0 8192, PRG1 8192, CHR0 8192 classified, empty unknown complement. [Prior verification](../commentary/verification.json) unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Return to coordinator for final editorial audit and verification.

## Round 1 — terminal handoff, whole ROM complete

ROM classification: 100.00% (24592 / 24592 bytes classified; 0 bytes unknown).

Input and output checkpoint [pass-001](pass-001-verification.json) unchanged. Both the internal store and current portable map validated again. The frozen copies match. All 10638 code and 13954 non-code bytes have evidence. The [control check](redirect/r1-roster/check.py) still resolves 1105 direct targets against 5255 instruction starts. Execution coverage remains sampled. [Redirect](redirect/r1-roster/result.md) resolved the roster shortcut and portrait bounds. No [lead IDs](leads.json) consumed, created or outstanding.

[Final editorial findings](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) cover all 50 regions and 394 units. Verified contiguous review ranges, current source references, refreshed [reading copy](../commentary/reading-after.asm) and byte-identical rebuild for source SHA-256 4183864637873288d8b0cdf6186c7da70b73af1682db1522a1837284e063d6a8. [Semantic limits](../commentary/uncertainties.md) remain. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain the redirect plan and result alongside default documents. No additional scratch Markdown found. No archive, publication or cleanup performed.
