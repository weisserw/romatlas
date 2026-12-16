# r1-a1 runtime captures (redirect round 1)

Server: `python3 run.py serve` via relay tools/rpcd.py (socket /tmp/romatlas_7d47_r1a1.sock); configured binary
/root/romatlas/target/release/romatlas. ROM backing unchanged. All post-patch evidence is ARTIFICIAL (context
`artificial: true`), i.e. observed execution in a patched scenario, not natural reachability.

Method (tools/runner.py, tools/cap.py): per scenario trace.clear; trace.configure kinds=[Read], space=rom,
range=[0x28010,0x3C010) (8K banks 20-29), capacity 0, JSONL stream per 60-frame chunk reduced to
(offset, cpu_address, prg_banks, count) and deleted; instruction coverage/contexts dumped after the scenario.
Inputs: `segs_a` = A for 4 frames every 60; `segs_random` = seeded (seed 1) mix of A taps, direction holds, B.

| scenario | start | patches | frames | files |
|---|---|---|---|---|
| end_win | snap_end_pre.json, Down x3, A (Pass) | owners $BF/$C1/$C3=$80 | 1300 | captures/reads_end_win.json, cov_end_win.json |
| siege | snap_siege1.json | army $0593=60 $0599=20 $059F=6, $058D=4 | 1500 | reads_siege.json, cov_siege.json |
| field | snap_fb1.json | army as above, $B8=$03 $0558=40 $056B=5 | 1200 | reads_field.json, cov_field.json |
| end_lose | snap_end_pre + owners $BF=$C4 $C1=$C1 $C3=$C5 $B5=$C3 $B8=$07 | | 400 | reads/cov_end_lose |
| end_saxon | snap_end_pre + owners of 11/13/15=$C3 | | 400 | reads/cov_end_saxon |
| tourn | round1 snap_menu1, Up Up A | none | 1200 | reads/cov_tourn |
| raid | round1 snap_raid_start | none | 900 | reads/cov_raid |

(Directory: traces/redirect-r1a1/captures/. Snapshots: traces/redirect-r1a1/snap_*.json, same-build.)
A first end_win run was interrupted: analysis.contexts paging never returns next_offset=null (TI-004);
the aggregate was dumped manually afterwards (cov_end_win.json).

## Results (tools/evalcap.py, output evalcap.out)
- ROM data reads in banks 20-29 not explained by instruction operands: all fall in classified data, in
  r1-a1 proposals (shape sets 1,2,3,6,8,9,17; music; scenes 0-6,10,11) or in L-013 generic candidates
  (frame-table tails, bank 11/13/14 consumer tables, bank 14 $A07D-$A0B3, $A480, $9449).
  Single reads of classified-code bytes and $96F4/$9687 are RTS/branch dummy reads.
- Instruction fetches in unknown bytes: only bank 14 $9648-$966D and $9674-$9686 (siege; scene-2 script
  natives), exactly the statically derived natives of L-010.
- Ending variants: observed (artificial) fetches of all three Ending branches in bank 12 ($9A48-$9AB5).
