# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 commentary handoff

Prepared once from matching state and current map (SHA-256 98a3b44cbf6589eb5dea796ac68d5c9fd69ffc60944cf1ff4560d7c5b9546c14). Completed current-source review for all 849 classified regions, including 27,602 code bytes and 103,459 data bytes, and documented every unknown singleton without changing classification. No pending readability ranges. Final editorial audit remains pending.

[Buildable source](source/game.asm) and [reading copy](reading-after.asm) cover all eight 16 KiB pages. [Review](review.json) preserves the 876-entry scaffold with source locations, 676 distinct code units and 232 named data units, split into 1,220 records at region boundaries. The listing names instruction targets, RAM, register and ROM references, scratch aliases, key constants and object fields. All direct code destinations resolve to named labels or explicit slot/uncertain target symbols. Inline dispatch tables now use handler words. Examples include PlayLandHat and the two-type nesting matrix, the two helper paths, SceneDispatch using the stacked JSR return word, AudioLoadSong, the two credit timelines and the resident transfer queue. Notes under notes/ are local first-pass working material only. Later rounds should carry from source/ and review.json, never replay the draft.

The initial annotation rebuild and a second [verification](verification.json) after scratch alias corrections were byte-identical. Final game.asm SHA-256 806a0356d60c1ab093628f665ff250f314fc2ded122cb9d0a95916b067c44eec. Reading copy refreshed. Map and frozen hashes checked unchanged. No toolkit issues found ([report](../analysis/toolkit-issues.md)). [Redirect questions and unresolved meanings](uncertainties.md) group all 27 offsets by preceding boundary. No new classification or natural execution claims.

## Round 2 — pass-002 commentary handoff

Current map and state match both frozen baselines (98a3b44c). Carried all 849 classified regions and 27 explained unknowns. Checked contiguous coverage, reviewed status, summaries, source references and named units across 876 regions and 1,220 unit records. No pending readability ranges. Source line numbers preserved. Updated [source](source/game.asm) and [review](review.json) for AwardBuffers, the observed short-drop overread and separate scoring, the forced play and menu slots, and the secondary schedule. [Unresolved meanings](uncertainties.md) include the copied $60 and natural credits entry.

Fresh [verification](verification.json) was byte-identical, source SHA-256 9ea286e47aa54ee0847f2be6dc2aad60d52d143e518ed78216742c4d9cf0853e. Refreshed [reading copy](reading-after.asm). No map or execution coverage changes. Final editorial audit pending.

## Final editorial acceptance · pass-002

[Editorial review](editorial-audit.md) complete. [Audit](audit.json) passed 876 regions and 1,220 records, byte-identical rebuild and reading refresh. Final source SHA-256 8a0a54b92126f50d7a9bfe653f62963a152854aa3ffe6bc06bb887fa915f792b. Classification remains incomplete at 27 bytes unknown. No toolkit issues found.
