# Round 1 disassembly handoff

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

Phase complete. 11,257 Code / 29,719 non-code bytes; 1,680 regions, evidence coverage 100%, 23 labels. Per-bank counts: metrics.json and ../progress.md. Structural completion is separate from full-source readability and final editorial acceptance.

Load ../state.json; current portable map ../../maps/current.json. Verified checkpoint ../../maps/pass-001.json and ../../generated/pass-001/game.asm; ../pass-001-verification.json records byte_identical=true. Map SHA-256 f8eb372f099bdb7f8fcd53473c72885e966e5cfb9c831d35aa01c7123f2162fa. ROM unchanged.

Primary evidence: static-reviewed.json, closure-reviewed.json, dispatch-reviewed.json, data-review.json, natural-contexts.json, ../scenarios.json, ../gameplay.md. Inline C301 dispatcher target lists require data barriers. Three-byte E698 lookup prevents false fallthrough KIL. BIT-skip physical code owners include alternate entry comments and rebuild exactly.

Natural gameplay covers title/start/stage1 formations/dives/shooting/movement/scoring/life loss. Artificial shortcuts reached stage2, CHALLENGING STAGE label and stage10 active combat. Count-only wave skips preserve some old enemies; no fidelity claim. Dual/capture and game-over attempted but unresolved; no ending established, stage counter wraps FF→FC. Do not force speculative RAM states or replay unchanged failures.

Next: full current-source commentary and semantic label/explanation pass; audit broad Data blocks and static handler contracts against data-review.json rather than requiring natural fetches for structural claims. Generic data schemas remain partial by design. No structural unknown leads remain. Final editorial audit/verification must precede whole-goal completion.

Toolkit: ../toolkit-issues.md has one confirmed input docs/API bug and one narrowed missing editorial feature; both nonblocking. No toolkit edits. Server stopped cleanly; no live process. All artifacts local; no archive, publication or deletion performed.
