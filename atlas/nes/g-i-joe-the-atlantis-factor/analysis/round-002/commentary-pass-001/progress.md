# Commentary progress

Round001 current-source readability complete, input checkpoint `pass-001`. All973 scaffold entries and127 meaningful contiguous code units reviewed; zero pending classified-source editorial work. Final editorial audit remains pending for final acceptance.

Scope:736 Code fragments15058bytes;56 Data regions3243bytes (header,vectors,54uniform runs);CHR262144bytes;180 unknown intervals112787bytes. Code was inspected in full and manually described in analysis/round-001/commentary-units.tsv, then applied to the independent source. Source explains object descriptors, six-byte collision records, map selection/progression bit queries, action/player movement/attack/camera, HUD/PPU queues, variable sprite/audio streams, reset/NMI/IRQ and mapping contracts. Unknown meanings are explicit; no classification was fabricated.

Added1179 coherent code/control labels, refined491 destination names,180 RAM/field aliases, hardware/MMC3 symbols, reviewed descriptor/record constants and18 independent subentry contracts. Scratch/geometry/pointer aliases explicitly describe nonexclusive local roles. Bank-resolved references preserve physical identities and recorded four-slot contexts. Numeric call targets remain when context or structural coverage cannot justify a symbol.

Output review checked all127 notes against instructions, multi-entry contracts, exact scope/boundaries, shared scratch roles and branch/call symbol resolution. A helper initially inserted a Reset contract into RequestRenderReset; verification caught the malformed label, it was corrected and the final source passed. This was a local editing error, not a toolkit issue. All inventory source locations were recomputed afterward.

Fresh final verification: whole file byte-identical; input SHA25685933c94bec475d676d93ffbbe0e0097f645c63af9bd11bc5ace15ac0d5150e1; game.asm SHA256a70286bf2e4638a5f2799a72e6062b66586129a8dd159ae9f47048981ec46445. reading-after.asm refreshed after this final source. Evidence: verification.json, review.json and analysis/round-001/commentary-scope-review.json. Source and assets remain local; frozen before/baseline retained.

Unresolved research is in uncertainties.md and the compact handoff. The strongest new clarified contract is PPU-source$18B7 ->$300bytes RAM$0300..$05FF ->RAM execution; immutable CHR origin remains unproved. No pending readability ranges. No toolkit issues found. No toolkit edits, downloads, publication, archive or cleanup.
