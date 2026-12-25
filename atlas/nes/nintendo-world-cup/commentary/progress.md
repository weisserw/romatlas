# Pass 002 commentary handoff

The [pass 001 commentary](../analysis/round-1/commentary/progress.md) remains intact. Both comparison inputs changed. Prepared a new baseline with SHA-256 b8c93d8ddf31112fb5083d5aabd3b829f731bf3fd7d429a32a35e48ab1333b79 matching the current map and state. Reused reviewed names and summaries by physical offset, recomputed branch and table dependencies in the current views and attached source locations to the new scaffold. The former standalone TAY is now an alternate entry inside the [two-byte skip](source/game.asm#L23442).

Reviewed all 1,253 regions including the full 12,684-byte delta. The [inventory](review.json) covers 1,042 routine units spanning all 42,752 code bytes and 154 named data structures. Non-code regions total 219,408 bytes, including header and CHR. Generic records have boundary or consumer notes. No pending source ranges. No structural changes. Final editorial acceptance is pending.

Examples include the [roster tile queue](source/game.asm#L1854), [weighted plan tail](source/game.asm#L13400), [action triples](source/game.asm#L17052), [ball effect handlers](source/game.asm#L19543) and [field stream dispatch](source/game.asm#L23912). Corrected misleading prior labels on signed arithmetic, placement axes, session signature installation and stream handlers. Expanded earlier terse explanations, distinguished repeated branch paths and scoped aliases for reused working bytes. [Unresolved meanings](uncertainties.md) remain separate from structural coverage.

[Verification](verification.json) passed byte-identically after editing. ROM SHA-256 d6fb9df984d89f4c9c41064f8fa0ce3f0dbb53a9961ceaba274129eb121e53a6, game.asm SHA-256 79698fefab92db32ee37344fea0a9cedec43ac45a0854eeb180bed0de7b81b48. Refreshed [reading copy](reading-after.asm) and checked physical coverage and unit locations with [check2.py](../analysis/check2.py). The pass-specific edit2.py helper rewrites source and inventory and should not be replayed over later edits. No toolkit issues found.

## Pass 002 final acceptance

[Editorial review](editorial-audit.md) complete. Added the row offset unit from R2, corrected sprite visibility and shared destination names and expanded routine explanations. No pending ranges. [Final audit](audit.json) passed for 1,253 regions and 1,738 unit records, including fresh byte-identical verification and reading refresh. The final source hash in the audit supersedes the handoff hash above.
