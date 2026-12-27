# Handoff: round 4, disassembly (pass-004)

Status: finished. Scope was one annotation authorized by the user. No gameplay, discovery or redirect research was done.

| Count | Bytes |
| --- | --- |
| Evidence-backed | 262159 of 262160 |
| Generic data by user-authorized fallback | 1 |
| Unknown | 0 |

## Checkpoint

- maps/pass-004.json = maps/current.json = analysis/state.json, SHA-256 46b00dd458d477900cb70f7768408eb593d7ec2e0c42daaf6cc14292db77bf55.
- generated/pass-004/game.asm, SHA-256 d21f49b8196c2e69437a4f7a21e26faa5eb29a05a5c6d24a34d2d13cfab33cef. Its only difference from pass-003 is the comment `; Data; Manual; physical 115429..115430` and a blank line above the existing `.incbin`.
- ROM SHA-256 unchanged: e98ea1d48330bdc6f57c6f5ff15fd34d38f25c125397eb3eab28fed34742ae5d.

## Verification

- Before the edit, the complement of the regions was exactly [[115429,1]] in both the map and the state. After it, the complement is empty.
- `map.validate`, CLI `map validate` and CLI `store validate`: ok.
- Checkpoint rebuild: byte identical (analysis/pass-004-verification.json).
- Compared with pass-003, only the added region and next_id (2157 to 2158) differ.
- Hashes of all earlier files outside scratch/ were compared right after the checkpoint: only maps/current.json and analysis/state.json had changed.

## Fallback record

- **Range:** file offset 115429, length 1 (0x1C2E5, bank 7 CPU $C2D5, value $60).
- **Region:** id 2157, Data, Manual, confidence 0.0, no label, no views. The API rejects an empty string as a label but accepts null.
- **Authorization:** the user allowed generic data for [[115429,1]] only, as a batch exception to structural proof.
- **Still open:** leftover RTS or stray data byte. Nothing refers to it. See analysis/redirect/r1-a1/unknown-byte-review.md and analysis/redirect/r3-a1/unknown-byte-review-r3.md.

## For commentary

1. Key the commentary to maps/pass-004.json. All 2100 earlier regions are unchanged, so their names, comments and review records carry over.
2. Add the new region to the review records. Its label is null, and from reading the tools two places need a change: `databody` in tools/commentary/build.py tests `'RLE' in lab`, which fails on a null label, and tools/commentary/review.py picks the UNK name only for kind Unknown, which this region no longer has. A neutral display name must not suggest a role or contain an address.
3. In the source, describe the byte as data of unknown meaning, classified by user-authorized fallback. Do not call it a proven table, padding or dead code.
4. Update statements that call the byte unknown or unclassified, and keep the three counts above separate.
5. Rebuild, verify byte identity and update archive-options.json. This phase did not touch commentary/, tools/commentary/ or archive-options.json.
