## Round 2 · disassembly pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the user's explicit exception for six bytes. Independent structural evidence covers 262154 bytes in the original 748 regions, comprising 25860 code bytes and 236294 non-code bytes. The six additional bytes bring mapped non-code to 236300 bytes in total. All 754 regions carry evidence or an explicit decision record. Editorial acceptance is separate.

The user waived structural proof only for the following physical file [offset,length] pairs, including the header. The loaded map and both pass-001 and current files had exactly this complement before annotation, below the ten-byte limit.

`[[86507,1],[89896,1],[90227,1],[110393,1],[114704,1],[120513,1]]`

[Prior review](../coordinator-review.md) left five possible RTS instructions and one possible CLI ambiguous. The row and script dispatches and adjacent exits did not establish separate return entries. Startup jumps to $C001, bypassing $C000. None of those observations resolved code versus data. The [annotation script](annotate.py) used map.annotate for IDs 749–754 in the listed order, each unlabeled generic Data with Manual provenance and zero confidence. Meaning and reachability remain unknown. No new static or execution evidence was inferred.

| Physical offset | PRG bank | CPU alias | Effective 8 KiB slots |
|---|---:|---|---|
| $151EB | 10 | $91DB | 10/11/14/15 |
| $15F28 | 10 | $9F18 | 10/11/14/15 |
| $16073 | 11 | $A063 | 10/11/14/15 |
| $1AF39 | 13 | $AF29 | 12/13/14/15 |
| $1C010 | 14 | $C000 | fixed 14/15 |
| $1D6C1 | 14 | $D6B1 | fixed 14/15 |

[Pass-001](../pass-001-verification.json) was preserved. All prior regions compared equal. The internal map passed validation before editing, after editing and after save/reload. The [export](../../maps/current.json) matches [pass-002](../../maps/pass-002.json) and the saved store with SHA-256 `9edb25386a61b4af3af07c5077dbaaa2e6477a25b96a42df04be027c8914c485`. The checkpoint validated the map and [verified](../pass-002-verification.json) a byte-identical [rebuild](../../generated/pass-002/game.asm) against the unchanged input.

No [ready leads](../leads.json) consumed or produced. No research, gameplay or patches repeated. [Prior execution](../scenarios.json) remains 2720 distinct ROM instruction starts spanning 5669 bytes, including 5230 bytes fetched naturally. Next step is current-source commentary and verification. [Toolkit report](../toolkit-issues.md) records no toolkit issues found.

| Physical area | Code | Evidence-backed non-code | Manual Data | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 01 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 02 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 03 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 04 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 05 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 06 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 07 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 08 | 0 | 8192 | 0 | 8192 | 0 |
| PRG 09 | 54 | 8138 | 0 | 8192 | 0 |
| PRG 10 | 2622 | 5568 | 2 | 8192 | 0 |
| PRG 11 | 1355 | 6836 | 1 | 8192 | 0 |
| PRG 12 | 4136 | 4056 | 0 | 8192 | 0 |
| PRG 13 | 6107 | 2084 | 1 | 8192 | 0 |
| PRG 14 | 7565 | 625 | 2 | 8192 | 0 |
| PRG 15 | 3805 | 4387 | 0 | 8192 | 0 |
| CHR 00 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 | 8192 | 0 |
| Total | 25860 | 236294 | 6 | 262160 | 0 |
