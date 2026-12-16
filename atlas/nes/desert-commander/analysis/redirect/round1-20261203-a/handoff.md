# Round 1 redirect handoff

Ready combined leads **R1-X01..X06**, in analysis/leads.json. Next: independent disassembly, then full current-source commentary. No accepted classification, source or ROM changes.

Actual checkpoint maps/pass-001-handoff.json SHA256 8883835c39b044f2df6b9b156732b3785b1cc9ad91b183ce0c1a61569329bbe4; state/current identical. Actual 72.10%, 189005 classified (8447 code/180558 non-code), 73155 unknown. Source SHA256 6a8f2506557bca34472a6097106fe160a8a0e5f4102536a25333a3bc125230b4. Fresh [verification](verification.json) is byte-identical; [checkpoint](checkpoint.json).

Use **[proposal-manifest.json](proposal-manifest.json) only** as authoritative proposal and graph whitelist. It proposes 73144 unknown bytes: 24306 Code/48838 Data; 11 bytes in six ranges deliberately unproposed. [Validation](proposal-validation.json) finds no map-kind conflicts, candidate conflicts or overlapping instruction boundaries; all selected graph queues closed. Independent review must validate structural sufficiency and exact contexts.

Older graphs/proposal-index versions are superseded. F7F5 inline consumption was corrected at three callsites and supported handlers followed. See manifest corrections and [results](results.md); never annotate from superseded fallthrough decoding. Static role/bounds and actual execution remain separate.

Batch: 28 bank-1 handlers, all 37 tactical targets, all three combat/initialization entries, shared continuations, bank-0 ending/terrain messages, scenario selection, fixed helpers, audio/voice/envelope storage, bounded 1024-byte expanded screen containers, generic graphics/scenario/table payloads and individually documented residual helpers/arrays. MMC1 selectors are 16 KiB inputs; physical 8 KiB contexts are explicit, upper banks 14/15, lower banks null when unresolved.

Combat animation and victory terminal are now visited **artificially**: [combat](combat-direct-3.png), [victory](ending-late-5.png). Exact [combat entry](combat-direct-entry.json), [ending entry](ending-entry-contract.json), scripts, snapshots and sampled fetch contexts retained. Ending gate $98D9 (physical 88297, banks 10/11/14/15), patches $045B=80, $0479=09, $0098=0A, $009B=00, calls banked 00 into the ending. HP +6 established; $0500 terminal hypothesis rejected. Natural victory unclaimed. scenarios.json preserves five earlier battle visits and failed ending history.

[Exact unknown ledger](unknown-ledger-final.json) records current accepted unknowns and proposed/retained subranges. [Residual review](residual-review.md) explains the 11 ambiguous bytes. Independent avenues were investigated here; C03 remains a semantic question with diminished structural prospects. This ready handoff is **not terminal exhaustion**. No toolkit edit, cleanup, deletion, archive, publication or goal status change; approximately 30 GiB free.
