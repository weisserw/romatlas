# Final handoff: workflow finished, 3 bytes classified by user-authorized fallback

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 unknown). Two separate parts:
- Backed by evidence: 131085 bytes.
- User-authorized fallback, not proven classification: 3 bytes.

## Fallback record
- Range: file offset 115292, length 3, decimal pairs [[115292,3]] (bank 7 $C24C-$C24E). This was the exact unknown complement of pass-003.
- Entry: region 1106, generic Data, meaning unknown, Manual provenance, confidence 0.3, no label.
- Prior ambiguity: the bytes decode as "jmp $5800" and exactly fill the gap between NewGame and NameEntryInit. Leftover code is more likely than data, but unproven. No reader or caller is known. Review: analysis/redirect/round-1-redirect-01/results.md.
- Authorization: the user explicitly allowed a batch exception to structural proof for these residual bytes only.
- The question stays structurally open. To reopen it: evidence from outside this ROM, or a reader or caller of $C24C.

## State
- Checkpoint: pass-004, map sha256 732b9ca9d8ecd356767e4cb0fe75faeac7bf87f1578b9cb620386c4c9350a11d. Map valid, rebuild byte-identical, input ROM unchanged.
- Commentary: baseline pass-004, 1106 / 1106 entries and 282 code units reviewed. The strict editorial audit passes and the source rebuild is byte-identical. What was reread in which round: commentary/editorial-audit.md. Open meanings: commentary/uncertainties.md.
- Gameplay: every milestone in analysis/scenarios.json is visited, many through RAM patches.
- No redirect was run in round 3: the user excluded further research and no new lead exists.
- The handoff for pass-003 is kept as analysis/handoffs/round-2-final.md.

## Before sharing anything
488 region comments in maps/current.json and analysis/state.json quote short ROM texts (480 question openings, 8 prize texts). commentary/baseline.json and commentary/phase1-state.json are copies with the same quotes. The archive script copies the map and state files as they are. maps/pass-004-portable.json is the same map without those comments; it validates and rebuilds byte-identical. The owner should decide about this before publishing an archive.
