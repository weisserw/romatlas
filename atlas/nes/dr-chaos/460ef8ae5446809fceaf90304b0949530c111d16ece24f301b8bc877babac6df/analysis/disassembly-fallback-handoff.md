# Explicit manual fallback — disassembly phase handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user explicitly authorized a batch exception for the verified residual (stop if more than 10 bytes), using generic Data of unknown meaning with Manual provenance. Before mutation, the unique physical complement was exactly [121601,121602), one byte $60 at fixed CPU $DAF1, physical 8 KiB bank 14. No research was reopened. The prior isolated RTS stub versus literal $60 ambiguity remains unresolved; this manual choice is neither Observed nor Static proof and does not establish execution, natural reachability, or semantic meaning. Prior rejection reasoning remains at redirect/r02-daf1-role-review/rejection-review.md.

Supported map.annotate added one Data/Manual region; all 941 prior internal regions are preserved exactly. map.validate passed, analysis/state.json was saved, maps/current.json exported, and server analysis.unknown returned zero ranges. Counts: Code 33084, Data 74702, Image 22416, Text 886; total 131088. Header has 16 classified/0 unknown bytes; each of PRG8K-00 through PRG8K-15 has 8192 classified/0 unknown bytes. Counts and preservation audit: disassembly-fallback/counts.json; RPC evidence: disassembly-fallback/rpc-retry.json.

Fresh actual fallback checkpoint: maps/disassembly-manual-fallback-20261205-complete.json; generated/disassembly-manual-fallback-20261205-complete; analysis/disassembly-manual-fallback-20261205-complete-verification.json. Rebuild ok=true, byte_identical=true. Map/state/checkpoint SHA256 77c4a486178f146d3e212a3e8a6a6fc5929834e39bf3b70fd1c9dbbbb02c5da3. ROM SHA256 remains 460ef8ae5446809fceaf90304b0949530c111d16ece24f301b8bc877babac6df.

A first request used lowercase enum variants and was rejected without mutation (rpc.json); retry used supported NES Data/Manual variants. The initial checkpoint disassembly-manual-fallback-20261205 inadvertently captured the unchanged pre-fallback map after that rejection; it remains preserved as history and is not the final checkpoint. This is a request correction, no toolkit issue.

Current commentary and prior editorial acceptance remain preserved, but their one-byte Unknown description and map baseline now require the next separate commentary phase. No commentary was changed in this phase. All older handoffs remain immutable historical records; this handoff supersedes their classification counts only. No final editorial acceptance of the new state is claimed.

No toolkit issues found; analysis/toolkit-issues.md. No toolkit edits, research, gameplay replay, downloads, archival/deletion or publication. Input, source, evidence and assets remain local. Configured binary was used; no live server/helper existed, so a bounded subprocess was opened and closed. 28 GiB free at phase start; no exploratory scratch output created. Next: separate current-source commentary reconciliation, then the coordinator's requested final steps.
