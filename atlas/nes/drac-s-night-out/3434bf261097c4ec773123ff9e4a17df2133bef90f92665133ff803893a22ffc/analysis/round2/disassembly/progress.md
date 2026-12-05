# Round 2 disassembly — active
Input pass-001-final, current map SHA2561909544704eb7d698dfac2015488dd5d70798837dbdca11ea3b95d5be791a02b; 153751 classified,108409 unknown. Exactly one disassembly pass; commentary preserved for following worker. Reviewing R1-001/002/003 combined candidates independently against immutable ROM, bank contracts, rooted graph and data bounds. Reject batch2 wrong-bank graph. No experiments replayed. Disk28GiB free; retained redirect evidence43MiB.

## Round 2 disassembly — completed single pass, ROM incomplete

ROM classification: 64.15% (168186 / 262160 bytes classified; 93974 bytes unknown).

Accepted R1-001/002/003 combined batch after independent contextual decoding and raw-ROM format/boundary checks:1994 code bytes and12423 data bytes; connected generic FF suffix boundary completion adds18 data bytes. Total gain14435,133 added regions. All969 current classified regions carry evidence; all836 prior regions preserved exactly. Unknown complement has293 spans: analysis/round2/disassembly/unknown-complement.json. Unique physical union counted; raw fallback excluded.

| Space/bank | Code | Data/image | Classified | Unknown |
|---|---:|---:|---:|---:|
| header | 0 | 16 | 16 | 0 |
| PRG 0 | 12 | 0 | 12 | 8180 |
| PRG 1 | 506 | 1462 | 1968 | 6224 |
| PRG 2 | 0 | 0 | 0 | 8192 |
| PRG 3 | 0 | 214 | 214 | 7978 |
| PRG 4 | 2407 | 0 | 2407 | 5785 |
| PRG 5 | 550 | 442 | 992 | 7200 |
| PRG 6 | 2322 | 0 | 2322 | 5870 |
| PRG 7 | 517 | 2163 | 2680 | 5512 |
| PRG 8 | 929 | 0 | 929 | 7263 |
| PRG 9 | 143 | 743 | 886 | 7306 |
| PRG 10 | 1370 | 0 | 1370 | 6822 |
| PRG 11 | 0 | 7456 | 7456 | 736 |
| PRG 12 | 1257 | 0 | 1257 | 6935 |
| PRG 13 | 536 | 4057 | 4593 | 3599 |
| PRG 14 | 6173 | 307 | 6480 | 1712 |
| PRG 15 | 2358 | 1174 | 3532 | 4660 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |

Evidence: analysis/round2/disassembly/data-review.json,inspected-decodes.json,accepted-code-contexts.json,new-regions.json,connected-tail-ranges.json; primary redirect artifacts preserved. Castle split arrays independently checked high-before-low physical order; rejected batch2 wrong-bank graph remains excluded. C905/C791 banks0/1 and C72F handlers6/7 checked; inline data barriers retained.54 metacells do not imply64; semantics of headerbyte4 and high gridflags unresolved. Static structural claims remain separate from artificial actual fetch roots; no new runtime execution or natural reachability claims.

Representative ending/both transformations and broad gameplay already documented in scenarios.json/gameplay.md; saved experiments reused without unchanged replay. Connected paths and directcall frontiers reviewed; no missing concrete continuation within accepted batch. Further actor selectors and mixed bank content require redirect consumer/entry-contract research, not speculative linear decoding. This is ordinary easy-gain stopping, not terminal exhaustion.

Fresh final checkpoint maps/pass-002-complete.json and generated/pass-002-complete; analysis/pass-002-complete-verification.json confirms ok=true,byte_identical=true; ROM SHA unchanged3434bf261097c4ec773123ff9e4a17df2133bef90f92665133ff803893a22ffc; map SHA73f66c6484b27d7d931f58772e1cfb94c739f2d638177be2b3fe4627df518703. Earlier pass-002-final checkpoint also retained before18-byte tail continuation. Internal state saved and map.validate passed. Commentary/source untouched, full current-source commentary and editorial audit remain pending.

Toolkit NES-001 unchanged; no new issues found. See analysis/toolkit-issues.md. No toolkit edits, publication, archive, cleanup or deletions. No live server.
