# Redirect attempt r02-a (round 2)

Input checkpoint: commentary-003 (map = pass-002, sha256 ef836d6b...); 100.00% classified, 0 unknown.
Unknown complement: empty (no ledger groups). Research only; no map/state/source/ROM changes.
Emulator speed note: ~13 fps untraced, ~3 fps with any tracing (1 CPU) -> traced windows kept short.

| Artifact | Purpose | Result |
|---|---|---|
| cmd64_walk.py/.out | r01-a music walk + list of $64 events | 23 song channels (songs 1-7) end with $64 loop goto |
| scripts/cmd64_natural.py, cmd64_natural.json/.out | natural level-0 music loop, 10-frame traced window | SndCmd64 $8472-$8488 all 11 instr fetched (natural) |
| scripts/natural_watch.py, natural_watch_part1.json/.out, _events.jsonl | natural level-0 RAM watch $0547-$05E4 | $0547 write-only; TileHitCounters #1-#3 decremented |
| natural_watch_part2*.json/.out | first (failed) music-loop detectors | false triggers on $63 returns; superseded by cmd64_natural |
| ram_operands.py | static abs/abs-indexed operand scan for a RAM address | no $0547 reader |
| weak_refs.py/.out | operands that could address the reduced-confidence windows | none reach them (index domains checked) |
| scripts/l5_boss_noclip.py, l5_boss_fight.py, l5_boss_defeat.py, l5_boss_deact.py (+ .out/.json, frames/l5_*) | L-025 god-mode route to the level-5 boss, defeat, ending | boss + NmiBank4Hook + ending reached (artificial) |
| scripts/l2_complete.py, l2_complete.json/.out | level-2 final section and completion | level 6 hub reached (artificial) |
| cov_vs_map.py, *_cov_vs_map.out, new_coverage_r02a.json | coverage vs pass-002 regions | 448 Static opcode offsets in 36 regions, 0 non-code fetches |
| scripts/bank6_reads.py/.json, scripts/bank6_attrib.py, bank6_attrib.json | bank of fixed-bank table reads | $989F/$9997/$BE9C/$BEC5 reads hit bank 6 |
| snapshots/snap_l5_bossroom_god.json | reusable artificial boss-room state | |
| update_records.py, leads.before.json, scenarios.before.json | record updates | |
