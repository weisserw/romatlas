# Commentary uncertainties

## Round 1

All ranges use physical file offsets including the iNES header. Line numbers refer to [source/game.asm](source/game.asm).

| Inclusive offsets | Source line | Question for redirect |
|---|---:|---|
| $01399 | 2433 | Page zero $9389 follows the monitor jump. Check for an independent return contract or an incoming edge before treating $60 as RTS. |
| $01A11 | 3511 | Page zero $9A01 follows a jump to transaction cleanup. Compare other exits and any return-address manipulation. |
| $1830A–$1830B | 7991 | Page six $82FA would store A in Travel. Check for an entry carrying a direction mask or a parallel reset path. The preceding return prevents fallthrough. |
| $1CC43 | 12027 | Fixed $CC33 lies behind a jump to upward motion. Check for an independent early exit into this byte. |
| $1FD90–$1FD91 | 18247 | Fixed $FD80 has two incoming jumps but the actual prefix does not provide the expected setup. Compare writes and patch conventions in MonitorSetup and TestMonitorEntry before inferring a patched immediate. |

The monitor assumes writable upper storage. Static deductions about its message protocol do not establish operation on UxROM. The stripe check at fixed $E77A has one owner and two valid observed instruction views. LatchStripe+3 enters its operand as an immediate load.

Gauge names use triggering events and positions, as the exact mechanical labels for all four strips remain uncertain. Rival layer bits, alternate entries, unused price or time fields and the random variant records have local descriptions without asserting a unique gameplay purpose. Mixed graphics and script blocks include sparse or uniform tails. Parallel access patterns support the named bases, while precise packing away from those consumers remains uncertain. No additional gameplay tests were run. [Previous scenarios](../analysis/scenarios.json) distinguish ordinary inputs from patched states.
