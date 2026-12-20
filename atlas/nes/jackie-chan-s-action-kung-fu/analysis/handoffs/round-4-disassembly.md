## Round 4 — pass-004 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes two user-authorized exceptions to structural proof. Independent evidence still supports 262158 bytes, with two structurally unresolved. Of 221854 other bytes, 221852 have structural evidence. All 40306 code bytes remain unchanged. Observed annotations still cover 10099 bytes including assisted runs. No research, gameplay or new reachability claims.

The physical complement of pass-003 was exactly `[[95202,1],[108834,1]]` in decimal offset and length, within the ten-byte cap. Only these two one-byte ranges were assigned unlabeled generic Data via map.annotate with Manual provenance and confidence 0.0. Their meaning and code-versus-data role remain unknown. All 1144 prior regions survived unchanged.

* R1-F, region 1145, [0x173E2, 0x173E3), PRG 11, $B3D2 [?,11,14,15]. Known paths bypass the byte and lack a saved byte for a separate pull.
* R1-E, region 1146, [0x1A922, 0x1A923), PRG 13, $A912 [8,13,14,15]. The shared return leaves a separate exit and a spare byte plausible.

The [prior review](../redirect/r3-exits/review.md) and [lead outcomes](../leads.json) stand. Both structural questions remain blocked absent distinguishing evidence. Neither exception proves data or execution.

[Application](../r4/apply.py) and [validation log](../r4/verification.log) cover map.load, map.validate before and after annotation, map.save and map.export. Internal state, current export and [pass-004](../../maps/pass-004.json) agree on SHA-256 82bcfe9745de5ff92e009bd5dea960daa69d17dbc3acf447641146ab518001cf. Checkpoint map validation passed and [rebuild](../pass-004-verification.json) matched unchanged input SHA-256 fc9a9d84147840282842105777a15a9be540c6343098b3a92700320c2ad6c791. [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Free disk 23 GiB and scratch 4 KiB. Commentary refresh pending.

| Physical bank | Code | Other incl. exceptions | Manual subset | Map unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 00 | 0 | 8192 | 0 | 0 |
| PRG 01 | 0 | 8192 | 0 | 0 |
| PRG 02 | 1685 | 6507 | 0 | 0 |
| PRG 03 | 0 | 8192 | 0 | 0 |
| PRG 04 | 0 | 8192 | 0 | 0 |
| PRG 05 | 626 | 7566 | 0 | 0 |
| PRG 06 | 2365 | 5827 | 0 | 0 |
| PRG 07 | 1342 | 6850 | 0 | 0 |
| PRG 08 | 2203 | 5989 | 0 | 0 |
| PRG 09 | 7734 | 458 | 0 | 0 |
| PRG 10 | 208 | 7984 | 0 | 0 |
| PRG 11 | 2727 | 5465 | 1 | 0 |
| PRG 12 | 0 | 8192 | 0 | 0 |
| PRG 13 | 6121 | 2071 | 1 | 0 |
| PRG 14 | 7686 | 506 | 0 | 0 |
| PRG 15 | 7609 | 583 | 0 | 0 |
| CHR 00–15 each | 0 | 8192 | 0 | 0 |
