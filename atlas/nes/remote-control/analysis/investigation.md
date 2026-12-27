# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly

No incoming leads. [Static and execution audit](pass1-notes.md), [scenario results](scenarios.json), [per-bank counts](progress.md), [pass-001 verification](pass-001-verification.json). Structural and observed coverage remain separate. Map validated and byte-identical. Data 243835, code 18324 including 5074 sampled observed bytes. PRG 15 alone retains a gap. Redirect should review $1F6C0 as a possible optional text hook or padding, considering the negative call and escape table checks. [Input issue NES-01](toolkit-issues.md) resolved locally with explicit button arrays.

## Redirect r01-text

[Rejection review](redirect/r01-text/review.md), [static results](redirect/r01-text/results.txt) and [computer-only ending](redirect/r01-text/replay.log). One blocked lead text-return-f6b0. Both paired interfaces and all parser slots accounted for. $1F6C0 has no independent fifth role or surviving non-code pattern.

## Round 2 disassembly · pass-002

[Manual exception](pass2-notes.md) at physical [128704, 128705) closes the only map gap under explicit user authorization. The structural ambiguity remains. No change to blocked lead text-return-f6b0. [Per-bank counts](progress.md) change only in PRG 15, now 6714 code and 1478 mapped data including one exception, zero gaps. [Verification](pass-002-verification.json) passed.
