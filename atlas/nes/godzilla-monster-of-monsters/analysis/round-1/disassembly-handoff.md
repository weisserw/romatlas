# Round 1 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Checkpoint pass-001, byte identical. Game: Godzilla: Monster of Monsters! (US NES, Compile/Toho, October 1989 per Wikipedia), MMC1, 128K PRG + 128K CHR.

## Start here
- Map: analysis/state.json (internal), maps/current.json. Judgement calls and open questions: analysis/investigation.md. Controls, passwords, RAM map: analysis/gameplay.md. Milestones and patch recipes: analysis/scenarios.json.
- Bank layout: bank 7 fixed at $C000, context.prg_banks=[2b,2b+1,14,15]. Cross-bank calls use A=(index<<3)|bank through $C0CF/$C90D into the jmp table at $8004.

## Commentary priorities
1. The service dispatcher and NMI/main loop in bank 7, then the level/duel loops (7:D8FF, 7:EBB2).
2. Object handlers behind the RTS tables in banks 1-4; note each table stores target-1.
3. Label stale bank tails as duplicates; do not spend effort commenting them twice.

## Tools
- `python3 analysis/tools/annotate.py apply` REBUILDS AND REPLACES the whole map, including labels/comments. Do not run it after commentary edits.
- `python3 analysis/tools/batch2.py natural` must run first: it recreates the menu/board snapshots in analysis/scratch (removed at handoff) that the other segments and batch1.py need. Each segment takes several minutes; delete analysis/scratch afterwards.
- `python3 analysis/tools/d6502.py BANK START END` disassembles a range (hex addresses).

## Unresolved
Level-exit and planet-change transitions not demonstrated; 7:DCEB staff roll setup unknown; foreign 65C02 residue is recorded as data by judgement.
