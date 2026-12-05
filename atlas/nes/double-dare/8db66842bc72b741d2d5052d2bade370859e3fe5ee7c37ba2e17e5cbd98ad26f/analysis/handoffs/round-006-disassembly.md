# Round006 disassembly — pass complete, ROM incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

R005-L20 accepted Static Code [229293,229296), bank6FF9D slots24..27. Two unknown gained; one priorFFData corrected via explicit split, suffix [229296,229328) retained. Whole8-byte stored veneer bank6FF98/bank7FFA8 and independent bank0 JMP8B45 continuations support exact role/bounds; six invariant bytes and only self-entry operand relocationdelta10hex. A preserved, X0, no stack; no old-bank fallthrough/natural reachability claim. Independent evidence: [review](../round-006/independent-review.json), [fresh decode](../round-006/fresh-decodes.json), [RPC](../round-006/rpc-results.json). Other old regions preserved; exact role changes only229293..229296.

Fresh checkpoint **pass-006-disassembly-verified** rebuilt byte-identically; [verification](../pass-006-disassembly-verified-verification.json). State/current/checkpoint SHA **12b743557789c247390e4b21090ca02a5f2475b245f86e26e069bc7081bdfbb5**. [Metrics/per8KiB/hashes](../round-006/metrics.json). Input unchanged; previous readable source7028bfba11553ab7ec64e69f5520325d0894d4293e0fe8f2b19fad26e6ede1b8 preserved.

Exact residual8 in2fragments: [12469,12475)00C7D6D78080 bank0B0A5; [238504,238506)1819 bank7A398. [Primary](../redirect/r005-template-20261204/local-primary.json) and [localized competing-role review](../redirect/r005-template-20261204/residual-review.md) reused/assessed; short patterns and terminal neighboring jumps do not distinguish Data from unentered instruction fragments. Unknown retained. Broad gameplay/credits/prizes evidence reused; no useful residual-specific replay identified. No terminal exhaustion assertion.

Next **separate full current-source commentary then redirect**; final editorial pending. No live handle or blocker. Existing confirmedNES-001 only, no new toolkit issue; [report](../toolkit-issues.md). No toolkit edits, audit, archive, cleanup or publication.
