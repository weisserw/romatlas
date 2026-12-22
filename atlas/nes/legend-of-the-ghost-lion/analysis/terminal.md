# Ghost Lion — terminal incomplete at pass-004

ROM classification: 100.00% (262155 / 262160 bytes classified; 5 bytes unknown).

Rounding masks the residual. [Bank totals](r4/totals.md) count 31,612 code and 230,543 data bytes across 945 evidence-bearing ranges including the header and CHR. Of 8,867 observed code bytes, 2,347 were seen only in modified scenarios. [Progression](scenarios.json) includes a patched route through the final loop. Separate credits remain unconfirmed.

|Physical file offsets, inclusive hex|Candidate|Competing explanation|
|---|---|---|
|03FFA–03FFB|LDY #$1F before interrupted setup|Two literals between the terminated mask and reset remnant|
|0ADA1|RTS ending a lost helper|Spare byte after the last area-change terminator|
|1C1AE|Independent RTS|Spacer between the test exit and selected no-op|
|1F71C|RTI stub|Residual byte between NMI enable and frame wait|

The [rejection review](redirect/r4/handoff.md) and [primary comparisons](redirect/r3/handoff.md) distinguish these complete instruction candidates from eight [isolated bytes](r3/handoff.md) whose inclusion in instructions requires crossing established boundaries. No productive unresolved test remains. Reopen if independent placement, data or control-flow evidence distinguishes the alternatives.

## Handoff record

* [Pass 1](r1/handoff.md) established the baseline classification. [Redirect 1](redirect/r1/claims.md) produced R1-01 through R1-09. [Pass 2](r2/review.md) verified them with a corrected coordinate boundary, leaving 13 bytes.
* [Redirect 2](redirect/r2/handoff.md) produced R2-01. Pass 3 verified eight static data bytes. [Redirect 3](redirect/r3/handoff.md) produced R3-01. [Pass 4](r4/handoff.md) verified area-change and scene sprite consumers. All eleven [leads](leads.json) verified. Redirect 4 produced none.
* Store and map validators passed. Current state, current map and pass-004 share SHA256 104601316f21183dd8b23ebb36540ff77054afa377ea6505a95212d248f8b416. Both [checkpoint](pass-004-verification.json) and [commentary](../commentary/verification.json) rebuilt byte-identically. The [editorial audit](../commentary/editorial-audit.md) covered 949 regions including four explained unknowns and 1,537 units. [Reading copy](../commentary/reading-after.asm) current. [Uncertainties](../commentary/uncertainties.md) include fragment origins and natural use.
* [Progress](progress.md) records coordinator review. Earlier pending statements describe their checkpoints. Source line references in historical notes refer to the corresponding preserved round. Some supporting scripts, logs and lead records are local only. No toolkit issues found. No archive or publication performed.
