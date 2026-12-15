# Handoff: round 1, disassembly

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

- **Scope:** one full disassembly pass from an empty workspace.
- **Checkpoint:** pass-001-r2 (maps/pass-001-r2.json, generated/pass-001-r2), byte-identical. analysis/state.json equals maps/current.json.
- **Verification:** map.validate ok; 13209 observed PRG opcodes, all on static instruction starts, mostly from RAM-patched scenarios; `python3 analysis/tools/crosscheck.py`.
- **Findings:** layout, formats and the CHR-resident 6502 overlays are in analysis/investigation.md; game facts in analysis/gameplay.md.

## Open questions
- L-1: is 13:$BFDF a BRK target or filler? Mapped as Code at 0.6.
- L-3: 17 unreferenced runs, 272 bytes, none observed. The live code after them has known callers (investigation.md I-7).
- L-6 (settled): 8:$B02D jumps into data, but its object only takes states 0 and 1 (I-6).
- L-4: Roadpig (4-4) never fought. L-5: one unexplained freeze in 3-4.

## Deferred
- Commentary: 1842 data regions have role notes, most code regions have generated labels only.
- Vehicles, quest 2/3 stages, the bosses closing parts x-1 and the all-members-lost game over: not played; no unmapped bytes depend on them.
- Overlay code as source: needs toolkit support (T-3).

## Corrections 2026-12-15
- "17 routines without a caller" was wrong: seven had executed bodies. They are now split.
- Boss defeats were described as observed in the hit handlers. Only the AI Comp (3-4) defeat path was traced; the others are inferred.
- Smaller fixes to gameplay.md, leads.json and scenarios.json are dated in place.
