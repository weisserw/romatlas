# Round 3 manual fallback

The user authorized a batch exception to the structural evidence requirement for exactly the residual bytes below, subject to a ten-byte limit. [Pass-002](../maps/pass-002.json), the [state backup](pass-002-state-backup.json) and the incoming current map were byte-identical, SHA-256 `80571c808cd35fd8d847393e99f8b165544dd6e35151d9e5b9dcc4f975535e61`. Marking the union of all non-Unknown regions over the full 524,304-byte physical image left exactly eight one-byte gaps. All matched the authorized list and [r2a ledger](redirect/r2a/ledger.json). No other region changed.

Physical offsets include the header. Bank and window identify the prior comparison context only. Each entry has length 1. See [r2a review](redirect/r2a/report.md) for the original comparisons.

| ID | Offset | Hex | PRG bank | CPU | Prior ambiguity |
|---|---:|---|---:|---|---|
| 1789 | 106590 | $1A05E | 13 | $804E | After final panel word, before first handler. No supported hook or one-byte field. |
| 1790 | 112889 | $1B8F9 | 13 | $98E9 | Branch and panel word select neighboring returns independently. |
| 1791 | 113752 | $1BC58 | 13 | $9C48 | Indirect tail jump through $FF6A needs no local return. |
| 1792 | 246962 | $3C4B2 | 30 | $C4A2 | Adjacent service return and next routine have distinct entries. |
| 1793 | 250608 | $3D2F0 | 30 | $D2E0 | Local transfers select the previous return and callers enter the next routine. |
| 1794 | 258995 | $3F3B3 | 31 | $F3A3 | Tail jump to $EC3A returns directly. |
| 1795 | 260792 | $3FAB8 | 31 | $FAA8 | Same tail jump, separate entry at $FAA9. |
| 1796 | 261314 | $3FCC2 | 31 | $FCB2 | Tail jump to $FCB4 and separate branch to $FCB3. |

Each $60 could represent a standalone RTS, a redundant return or a spacer. Prior entry, vector, stack and comparison checks fail to distinguish these roles. Meaning remains unknown. Each map.annotate entry uses generic Data with Manual provenance, zero confidence, no label and no execution view. This records the user's exception without claiming structural evidence, execution, reachability or disuse. No new research or gameplay. A discriminating entry contract or matching fetch would warrant review.

[Pass-003](../maps/pass-003.json) has 524,296 evidence-backed bytes and eight manual fallback bytes, with zero unmapped bytes. Internal validation, portable validation and [byte-identical verification](pass-003-verification.json) passed. Rebuild fidelity cannot resolve the eight roles.
