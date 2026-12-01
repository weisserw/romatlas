# Round 1 disassembly handoff (pass-001)

Status: pass complete; ROM incomplete (classification 100%, but static/generic claims unreviewed; commentary/editorial gates open).

- Checkpoint: pass-001 — maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json: ok, byte_identical true (map sha256 6e67cf56...). Baseline also created (maps/baseline.json, generated/baseline, verified).
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Totals: Code 34261 (Observed 21474 / Static 12787), Data 94949, Padding 1878, Image (CHR) 131072, header 16. Per-bank table: analysis/progress.md.

## Findings
- Cyberball (Jaleco/Tengen 1991), MMC3 mode 0. $E3AF(A=n) maps PRG 2n/2n+1 at $8000/$A000; 14/15 fixed. Vectors NMI $F3BF, RESET $E000, IRQ $F5AE (lone RTI).
- Banks 0-4: uncompressed nametable/attribute screens (data). Banks 6-9: PCM speech; player at bank6/8 $8006 + 4-word sample table at $8000. Banks 10-15: code + tables; bank12 has a script interpreter (jmp ($00AD)); bank13 likely music data.
- Labels set: Reset, NMI, IRQ, SelectPrgPair, SetPrgBanksFromA, Mmc3WriteReg, ReadJoypads, PcmPlaySample_b6/_b8, INesHeader, CpuVectors, ChrRom. All other regions unlabeled (commentary needed).
- Method + evidence: analysis/investigation.md; scripts analysis/tools/round1/ (paths inside point to the deleted scratch /root/ra_scratch — adjust before reuse; buildmap.py regenerates the map from observed roots + pickled code sets, which were not retained: rerun seeds/orphan steps).

## Review targets for commentary/redirect
- Static code (12787 B): seed traversal + orphan routines; assumes JSR fall-through returns. Check especially orphan whole-gap acceptances (bank12 $8C9B 1093 B, $8245, fixed $ED2F/$EEB3/$EF37/$E5BB) and islands $BC6D (bank11), $A07F (bank13).
- Generic Data in code banks: decided by non-code score + direct references; roles mostly unresolved (L3). Small referenced tables ($ADC1, $AF4F, $BB92, $88A0, $C626, $F37C, $D138-$D173 row-offset words).
- Banks 0-4 classified as data by pattern only (no read capture; TK-002).

## Leads produced
L1 clock/quarter RAM contract (halftime/game-end shortcut); L2 script interpreter tables; L3 generic data roles; L4 static-code reachability. (analysis/leads.json)

## Scenarios
Visited: boot/title, main menu, options, 1P rookie kickoff/offense/plays, 2-duel advanced team select + defense play select. Deferred: halftime, team-funds shop, game end/ending (need L1), 2-TEAM, attract demo. See analysis/scenarios.json. Snapshot: analysis/snapshots/duel_start.snap (same-build, 5 MB).

## Toolkit
2 findings: TK-001 confirmed bug (NES emulator.input ignores button/pressed; use buttons arrays), TK-002 missing feature (trace very slow). analysis/toolkit-issues.md.

## Disk/scratch
Scratch /root/ra_scratch removed; server/daemon stopped. ~2.0 GB free. Workspace 13 MB + generated dirs.
