## Round 2 disassembly · pass-002 · complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user explicitly authorized generic Data of unknown meaning for the exact remaining range despite structural ambiguity. Restored pass-001 with map.load and verified the entire physical complement as offset/length `[[126918,1]]` (one byte, within the ten-byte limit). This is [126918,126919), [0x1EFC6,0x1EFC7), PRG bank 15 at CPU $EFB6 under [12,13,14,15]. Only this byte was added through map.annotate as unlabeled Manual Data, ID 619, confidence 0.5 to express uncertainty. The [r1-efb6 review](../redirect/r1/review.md) stands. The schedules end before $60 and known calls enter at $EFB7. A standalone literal and an RTS entry remain possible. No new research, observed use or reachability claim. The [lead](../leads.json) remains blocked on structural evidence.

Of 619 regions, 618 cover 262159 evidence-backed bytes (21562 code and 240597 non-code). One authorized Manual byte brings mapped non-code to 240598. Physical complement now `[]`. Map provenance covers 8617 Observed code bytes and 12945 Static code bytes. [Execution evidence](../redirect/r1/handoff.md) remains 5254 starts covering 10899 bytes including artificial scenarios. Editorial review is separate.

| Physical bank | Code | Non-code including Manual | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0, 2, 4, 6, 8, 10 each | 0 | 8192 | 8192 | 0 |
| PRG 1, 3, 5, 7, 9, 11 each | 6 | 8186 | 8192 | 0 |
| PRG 12 | 1173 | 7019 | 8192 | 0 |
| PRG 13 | 6939 | 1253 | 8192 | 0 |
| PRG 14 | 6074 | 2118 | 8192 | 0 |
| PRG 15 | 7340 | 852 | 8192 | 0 |
| CHR 0–15 each | 0 | 8192 | 8192 | 0 |

Internal map.validate passed. After map.save and map.export, the state, current map and [pass-002 map](../../maps/pass-002.json) share SHA-256 `39f476e27d55910e373f2a3be14f08f049345a023746c0daf87225e87bcafbb1`. The only changes from pass-001 are region 619 and the expected next_id increment. Portable validation passed and [verification](../pass-002-verification.json) confirms byte-identical [assembly](../../generated/pass-002/game.asm) against the unchanged input. [Toolkit report](../toolkit-issues.md) — no toolkit issues found. Next phase is commentary.
