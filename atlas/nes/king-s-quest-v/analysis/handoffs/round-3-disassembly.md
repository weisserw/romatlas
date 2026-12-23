# Round 3 disassembly handoff

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Checkpoint: pass-004, byte-identical. No offset, length, kind, label or view changed from pass-003. Only provenance and evidence text changed, as listed here (also in `analysis/disassembly/r3/changes.json`).

## Static to Observed (27 regions, 686 bytes)
Offsets are physical. "Runs" are replays without edits: boot (power on, 500 frames), and look, travel, walk, inv (inventory) from g0.snap.

| Offset | Bytes | Label | Runs | Source |
|---|---|---|---|---|
| 0x3d | 18 | sub_00_A02D | look, travel, walk, inv, boot | L13 |
| 0x10ae | 83 | sub_00_B09E | travel | L13 |
| 0x1101 | 94 | sub_00_B0F1 | travel | L13 |
| 0x3c413 | 91 | sub_30_C403 | look, travel, walk, inv, boot | new |
| 0x3c9ba | 12 | sub_30_C9AA | travel | L13 |
| 0x3d225 | 41 | sub_30_D215 | look, walk | new |
| 0x3d9f1 | 4 | sub_30_D9E1 | look | L13 |
| 0x3da1a | 4 | sub_30_DA0A | look | L13 |
| 0x3da6c | 4 | sub_30_DA5C | look | L13 |
| 0x3db10 | 43 | sub_30_DB00 | look | L13 |
| 0x3dbb0 | 6 | sub_30_DBA0 | look | L13 |
| 0x3dbee | 4 | sub_30_DBDE | walk | new |
| 0x3dbf8 | 4 | sub_30_DBE8 | travel | L13 |
| 0x3dc04 | 17 | sub_30_DBF4 | travel | L13 |
| 0x3de26 | 4 | sub_30_DE16 | look | L13 |
| 0x3de6c | 4 | sub_30_DE5C | travel | L13 |
| 0x3de7f | 4 | sub_30_DE6F | travel | L13 |
| 0x3df1d | 4 | sub_30_DF0D | travel | L13 |
| 0x3df21 | 4 | sub_30_DF11 | look, travel, inv | new |
| 0x3df2c | 4 | sub_30_DF1C | look, travel | new |
| 0x3e167 | 23 | sub_31_E157 | look, travel | new |
| 0x3e227 | 6 | sub_31_E217 | look | L13 |
| 0x3e22d | 6 | sub_31_E21D | look | L13 |
| 0x3e50b | 125 | sub_31_E4FB | look, boot | L13 |
| 0x3e62b | 22 | sub_31_E61B | look | L13 |
| 0x3f019 | 49 | sub_31_F009 | look, travel, boot | new |
| 0x3f05c | 6 | sub_31_F04C | look, travel | new |

- sub_30_DBF4: the first instruction ($DBF4) was seen only in the round 1 coverage, which mixes natural and edited-state runs. Do not say that its natural execution is shown.
- Every other region in this table was fetched in full without edits.

## Evidence text only
- Messages, 0x138DC, 30354 bytes: now 1106 records; the one at $665B (physical 0x1896B) runs two bytes into $6669. Correct starts: `analysis/disassembly/r3/message-starts.json`. The older `analysis/redirect/r1-a1/messages.json` is wrong at $6669, $6678 and $666B.
- Fetch counts in these code regions, which stay Static:

| Offset | Bytes | Label | Fetched / total |
|---|---|---|---|
| 0x861 | 722 | sub_00_A851 | 338/372 |
| 0xb42 | 777 | sub_00_AB32 | 282/382 |
| 0xe4d | 513 | sub_00_AE3D | 238/266 |
| 0x115f | 510 | sub_00_B14F | 240/253 |
| 0x3c6d2 | 37 | sub_30_C6C2 | 9/18 |
| 0x3da1e | 11 | sub_30_DA0E | 4/5 |
| 0x3ddce | 16 | sub_30_DDBE | 4/6 |
| 0x3df38 | 7 | sub_30_DF28 | 2/3 |
| 0x3e5c9 | 84 | sub_31_E5B9 | 35/43 |
| 0x3ecf2 | 249 | sub_31_ECE2 | 50/110 |
| 0x3f0a6 | 31 | sub_31_F096 | 10/18 |
| 0x3f674 | 251 | sub_31_F664 | 114/126 |

## For commentary
- The corrections in round-2-redirect.md still apply; none has been checked here except items 1 (starts and overlap) and 2 (count).
- $665B: the equal word at PRG 0xE146 is a bytecode address, not a use of the message. "No reference found" stands.
- RoomHandlers words: response flag bit $10 set means message offset, clear means bytecode address. This holds in all 93 rooms.

## Open
No ready lead. L6 (19 routines without a caller) is deferred. No new toolkit issue.
