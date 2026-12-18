# Round 1 commentary handoff

Input and output structural checkpoint [pass-001a](../../maps/pass-001a.json), SHA-256 e30203b732deef7f028db0504e942177433941566676bd4bd544b49e12015734. Frozen map and state match both current files. No lead IDs consumed or produced. No toolkit issues found.

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

[Current source](../../commentary/source/game.asm), [roles](../../commentary/source/roles.inc), [review](../../commentary/review.json), [verification](../../commentary/verification.json), [reading copy](../../commentary/reading-after.asm). Current readability complete across header, PRG00–15 and CHR00–15, all 1,299 scaffold entries and 1,710 unit pieces. All 17,396 instructions covered. The configured verifier rebuilt byte-identically after editing. Final editorial audit remains pending. Evidence includes effective scene contexts from pass 001a, actor tables and inline return manipulation, MMC3 control writes, motion and camera math, audio descriptors and controller tests. The nine vectors called DrawingCommands in the map actually dispatch collision sweeps in code. No classification change.

[Questions and uncertainty](../../commentary/uncertainties.md) include isolated returns at file 0x0ACA2, 0x0AF18, 0x18605, 0x1D8A9 and 0x1F98A (game.asm lines 6415, 6808, 17605, 22291, 27208). Compare split and biased references with known idle entries at lines 2130, 14295 and 14945. Pair-four self-retries at lines 12542 and 12794 are a separate bounded behavioral check. Some encounter meanings, flag combinations and internal resource subdivisions remain tentative. No deferred classified-source ranges.
