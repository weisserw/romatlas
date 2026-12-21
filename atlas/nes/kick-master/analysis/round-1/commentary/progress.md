# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass-001 commentary handoff

All 1,239 physical records reviewed, including 175 unresolved gaps. Review units split at the existing evidence boundaries and cover all 236,741 classified bytes. The 934 code records contain 17,438 instructions in 37,598 bytes. The source pass named 1,253 entries and continuations across PRG 1 and 7–15, then labeled branch destinations and their references. The other 199,143 classified bytes include header, generic and typed PRG data, text and CHR. Generic spans retain the role and boundary limits from analysis/map1.py and the investigation ledger. The source explains the structured tables and lists stacked handler destinations in order. CHR notes describe storage only.

Examples in source/game.asm include kick demo records at line 5725, high dispatch at 9738, ten-byte property strides at 13507, stack unwinding at 13936, spawn scaling at 19207, sprite records at 19761, sound priority at 20276, mapper retry at 22257, frame and input service at 22717 and deferred map patches at 28370. The source uses RAM aliases for local scratch roles. Object type numbers denote selectors. Remaining game meanings and structural follow-up appear in uncertainties.md. No classified ranges deferred. No map, ROM, toolkit or gameplay route changes.

Fresh commentary.py verify on the edited assembly passed byte-identically against the workspace input. [Report](verification.json) records game.asm SHA256 012d022a4e499cbe81c1192acb847c767edea57af704e81e4135b85189dc5089. commentary.py read refreshed [reading-after.asm](reading-after.asm) and the source text was checked against it. Scaffold partition, unit lengths and source references checked separately. No raw address operands outside immediates or address suffixes found. Both frozen map and state match current files, SHA256 81fc81f1abca130149d663eb828c4febf04949b70623f81ed02556e54949d5e9. Historical edit scripts under analysis are specific to this scaffold. Do not replay them over later work. Carry the actual source, review and notes by physical range. Final editorial audit remains pending.
