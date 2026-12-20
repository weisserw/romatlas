# Jack Nicklaus' Greatest 18 Holes of Major Championship Golf

## Round 3 terminal handoff · pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The [current map](../maps/current.json) and [saved state](state.json) match pass-003, SHA-256 794f68b486a6f71ed5a500db9d2ccef3651abc7d17fc2713a93070f4c9dbc8a3. Both validators passed. All 498 prior regions retain their evidence for 131082 bytes. The new total comprises 29023 Code, 102055 Data and 10 Text bytes. Observed instruction spans still cover 4016 bytes including artificial scenarios.

### User-authorized fallback

The user explicitly waived structural proof for exactly six residual bytes after the [round 2 rejection review](redirect/r2/review.md). Comparing pass-002 with the full physical image including its header gave exactly these decimal offset and length pairs. The four additions are generic Data with Manual provenance and confidence 0.0. Their meaning, actual code-versus-data role and execution remain unresolved.

| Offset | Length | Lead | Unresolved alternatives |
|---:|---:|---|---|
| 59128 | 2 | R1-load | Superseded hole load or constants |
| 63843 | 2 | R1-drift | Extra returns or a data prefix beyond the drift pointers and called return |
| 116176 | 1 | R1-menu | Spare return or data following the bank switch jump |
| 125456 | 1 | R1-club | Spare return or data following the queue jump |

The [ledger](leads.json) has no ready leads. The [investigation](investigation.md) and [source notes](../commentary/uncertainties.md) preserve the distinctions. No additional reachability claim follows from this exception.

Both the [new checkpoint](pass-003-verification.json) and [commented assembly](../commentary/verification.json) rebuilt byte-identically against ROM SHA-256 6990bd783ad278b804e469aaef913bd07b90f5037fc9e90cfbea2c101bbf4803. [Strict audit](../commentary/audit.json) passed across 502 regions and 787 unit records. The [reading copy](../commentary/reading-after.asm) is current. See [progress](progress.md) for bank totals and [commentary](../commentary/progress.md) for the editorial review.

## Historical pass-002 handoff

The following results refer to [pass-002](../maps/pass-002.json) and [round 2 commentary](round-2/commentary/progress.md). Links to current files now resolve to pass-003.

Round 2 reached a terminal incomplete classification at pass-002. The percentage rounds up.

ROM classification: 100.00% (131082 / 131088 bytes classified; 6 bytes unknown).

The [map](../maps/current.json) and [store](state.json) share SHA-256 1e3dc37aabe2ad3001e9f315c1423ec9866162e51fc03ee8654fadeebd960482. The 498 evidence-backed regions account for 29,023 code, 102,049 data and 10 text bytes. Observed instruction spans cover 4,016 bytes including artificial scenarios. [Gameplay](gameplay.md) and [scenarios](scenarios.json) distinguish controller play from patched last-hole and ending transitions. The later route through scoring produced legible charts and a replay menu after an earlier corrupted display. A natural full round remains unverified.

## Lead decisions

The [first review](redirect/r1/review.md) proposed R1-contact. Independent disassembly accepted [110781,110784) in slots 12/13/14/15 as Static. ReturnContactFlagsDuplicate reproduces an adjacent observed load and return under the scan's mask and stack contract. Both known edges bypass it. No entry claimed.

The [second review](redirect/r2/review.md) and [coordinator decision](progress.md) leave four unresolved intervals. File offsets include the header and exclude the end. Source lines refer to the final edited game.asm. Earlier investigations refer to their own checkpoints.

| Lead | File bytes | CPU start | Line | Open distinction |
|---|---|---|---|---|
| R1-load | [59128,59130) | $A6E8 | 7939 | Superseded hole load or constant pair |
| R1-drift | [63843,63845) | $B953 | 9714 | Additional return stubs or data prefix |
| R1-menu | [116176,116177) | $C5C0 | 13175 | Spare return or data following the bank switch jump |
| R1-club | [125456,125457) | $EA00 | 18212 | Spare return or data following the queue jump |

The first two use slots 6/7/14/15. The last two use fixed slots 14/15 with the lower pair unspecified. No ready lead remains. Reopen on a distinguishing state use, independent entry or layout constraint. Keep the local lead ledger and scenario evidence for resumption.

## Verification

The [commentary](../commentary/progress.md) covers all classified source and explains the [four gaps](../commentary/uncertainties.md). The [final audit](../commentary/audit.json) accepted 502 regions and 787 unit records. [Verification](../commentary/verification.json) matched the input SHA-256 6990bd783ad278b804e469aaef913bd07b90f5037fc9e90cfbea2c101bbf4803. Use [progress](progress.md) for per-bank coverage and [investigation](investigation.md) for the structural rationale. The physical gaps remain unknown regardless of rebuild fidelity.
