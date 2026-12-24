# Round 1 disassembly handoff

**Status:** finished. **Checkpoint:** `maps/pass-003.json`, `generated/pass-003`; same map as `analysis/state.json` and `maps/current.json`.
**Verification:** rebuild byte-identical (`analysis/pass-003-verification.json`); `map.validate` ok.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Scope: the whole ROM of Little Samson (MMC3, 256 KiB PRG, 128 KiB CHR). Unknown is 0 in every bank; per-bank counts are in `analysis/progress.md`.

## Findings
- 100% means every byte has a code/data/image decision. It does not mean every byte's purpose is known, or that all code was seen running.
- 77,172 code, 184,988 data and 131,072 CHR bytes. 12,761 opcode starts were observed executing; all agree with the static trace.
- Banks 11 and 12 and several bank tails are generic data of unknown origin. Banks 16 and 25 hold byte-identical copies of parts of banks 24 and 22.
- Decisions, their basis and their limits: `analysis/investigation.md`. Labels: `analysis/tools/names.json`. Game facts and passwords: `analysis/gameplay.md`.

## Gameplay
Recipes and results: `analysis/scenarios.json`.
- Controller input only: title, menus, password entry, sound test, character switch menu.
- Artificial entry (PC/RAM set by debugger): stages $00-$15, boss rooms $16-$22, both endings.
- Not done: playing any stage through to its exit, or beating a boss, with controller input only. Defeat sequences of bosses $18, $19, $1A, $1C, $1E and $21 did not complete under the shortcut.

## Leads
None came in and none are left open.

## Unresolved
- Entry points of the routines with no known caller, and the purpose of the residue in banks 5, 8 and 10-15.
- Bounds of jump tables without an explicit count.
- US release month (sources disagree; 1992 is firm).

## Deferred
- Commentary and naming review: belongs to the commentary phase.
- Natural stage and boss clears, and the 32 CHR pages not seen fetched: these would strengthen evidence but are not expected to change a classification.

## Toolkit
`analysis/toolkit-issues.md`: 2 confirmed bugs (TK-001, TK-002), 1 missing feature (TK-003), none blocking.
