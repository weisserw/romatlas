# Disassembly round02 — finished, incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Actual99.99961855355508%; rounded100.00% is not completion. Checkpoint **pass-002** passed validation and byte-identical rebuild. Sole unknown physical[0x1B2B0,0x1B2B1), PRG13, CPU B2A0 under[12,13,14,15], byte60. Totals Code32805, Data98282, Image131072. Gain41844:25709 Code/16135 Data. Exact unique-byte complement/per-bank counts: `round02/counts.json`.

Consumed R01-L001/L003/L004/L005 verified. Independently reviewed primary restoring mapper/call contracts, indexed RAM writes, consumed-stack dispatch, finite timer/password domains, corrected BNE palette exclusion, modular BF45 helper, audio-record extent and non-code patterns. Fresh configured-binary decode matched all11016 proposed instructions; two64-byte reset objects separately compared. Accepted36801-byte package, then5043 connected residual bytes. Per-range accepted evidence and precise views: `round02/accepted-proposals.json`, `round02/accepted-residual.json`; primary rationale `round02/review-notes.md`; fresh audit/invariants `round02/fresh-decode-audit.json`, `round02/independent-invariants.json`. Residual bytes/consumers/listings: `round02/residual-inspection.json`, `round02/residual-code-decode.json`, `round02/residual-adjacent-contracts.json`.

New residual static contracts include coordinate/collision helpers, queued PPU writers, camera-relative four-byte OAM renderer, decimal score entry, timed boss/gate initialization handlers, audio loader register restoration and CHR configuration continuation. Data includes password/menu/glyph/PPU records, indexed trajectory/pose/state lists, explicit seven timer pointers and channel masks. Exact split1E3F1..1E3F6 code versus1E3F6..1E3FA masks; IRQ vectorDFAB independently proves1DFBB RTI; E155 pointerE16B/C63C health consumer proves one-byte01 data. Generic schema claims remain generic where unresolved. No legal-decoding-only code acceptance or raw fallback classification.

Existing442 regions preserved exactly, including labels/comments/evidence/provenance/views; final823 regions. Prior source/commentary/checkpoints untouched. Current state saved/exported; current portable map exactly matches frozenpass-002. Verification `pass-002-verification.json`; final hashes `round02/final-integrity.json`. ROMSHA256 unchanged b58e7a798304ada6c01098dd790eb3a784fbb49f95eb114e1114cbc3d0161312; mapSHA2561dc1705f060e9e44a159cbad4fdcf45df61dd01d3e09601c7937aae228f8af4c. Generated source `../generated/pass-002` awaits full current-source commentary. No toolkit changes/archive/publish/deletion/cleanup.

No new gameplay run was needed: durable natural stage0 and artificial2/4/6 plus terminal完 already exercise representative systems. Existing artificial evidence is not generalized to natural reachability. Reused scenario ledger and snapshots unchanged; no execution-coverage increment claimed. Existing NES-001 only, no new issues; see `toolkit-issues.md`. Free disk788MiB before checkpoint; round02 evidence8MiB then. All tool processes closed at handoff.

Next commentary must preserve earlier complete commentary while reviewing every new routine/data fragment and explicit unknown. Next redirect R02-L001 should evaluate exact loneRTS with primary source/entry contracts; see `round02/unresolved-byte-review.md`. No full-hardware/fidelity/editorial-completion claim; no terminal exhaustion asserted here. Writer finished disassembly, no commentary or redirect started.

| Bank | Code | Data/image | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 00 | 0 | 8192 | 0 |
| PRG 01 | 32 | 8160 | 0 |
| PRG 02 | 0 | 8192 | 0 |
| PRG 03 | 32 | 8160 | 0 |
| PRG 04 | 0 | 8192 | 0 |
| PRG 05 | 32 | 8160 | 0 |
| PRG 06 | 0 | 8192 | 0 |
| PRG 07 | 32 | 8160 | 0 |
| PRG 08 | 0 | 8192 | 0 |
| PRG 09 | 32 | 8160 | 0 |
| PRG 10 | 5342 | 2850 | 0 |
| PRG 11 | 7473 | 719 | 0 |
| PRG 12 | 959 | 7233 | 0 |
| PRG 13 | 5923 | 2268 | 1 |
| PRG 14 | 6425 | 1767 | 0 |
| PRG 15 | 6523 | 1669 | 0 |
| CHR 00 | 0 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 0 |
