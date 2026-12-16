# Redirect attempt r03-a (round 3)

Input checkpoint: commentary-004 (map = pass-003, sha256 e8a953dc...); 100.00% classified, 0 unknown.
Unknown complement: empty. Research only; no map/state/source/ROM/toolkit changes. r01-a and r02-a untouched.

| Artifact | Purpose | Result |
|---|---|---|
| b5_spots_walk.py/.out | static walk of bank 5 $8869-$898B against consumer contracts | ScoreDigitColumns 15 B; Hit28SpotsLevel0 2 rec + $FFFF; Hit28SpotsOther 64 rec + $FFFF at $898A; 2 unreferenced records ($8878, $8886); map boundary at $8989 splits record 63 (L-028) |
| scripts/bank6_load_attrib.py, bank6_load_attrib.json/.out | natural title fade + level-0 load, ROM read bank attribution | $FBA7/$FBAC ($81E2/$81EA), $FDD8 ($BE93), $C1CA/$C1D0 ($8798) read bank 6 (L-029) |
| scripts/probe_event.py | one-frame trace event format probe | Read events carry cpu_address/context, no PC |
| stale_evidence.py/.out | map Data regions with "consumer not established" evidence vs commented labels | 29 regions (L-030) |
| scripts/god_run.py, l3_boss*.out/_cov.json, l1_traverse*, l2_traverse* | artificial god-mode routes (L-025 contract) | L3 boss visited; 1644 Static opcode offsets fetched, 0 non-code (L-031) |
| union_cov.py, new_coverage_r03a.json | union of r03-a Static coverage | 1644 offsets / 41 regions |
| cov_vs_map.py | copy of r02-a coverage classifier | |
| update_records.py, leads.before.json, scenarios.before.json | record updates | |
