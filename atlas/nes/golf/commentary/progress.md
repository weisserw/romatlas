# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001

Reviewed all 169 scaffold regions and 210 units covering the header, both fixed PRG banks and CHR. No deferred ranges. The local source now names branch targets, RAM aliases, controller and PPU operations, per-player fields, shot and scoring states, hole streams and display tables. The nine BIT skips expose alternate instructions, including the status push used by ProjectPuttDisplacement. Each hole records its own par, yardage, coordinates and object count.

The first edit rebuild exposed a shared symbolic name for distinct PPU destination pairs. Separating those pairs restored identity. The final [verification](verification.json) matches the original SHA-256 6a513d241e401258add8d56795c8cea13ca7104aad7915338e74c594a2d3387e. Refreshed [reading copy](reading-after.asm) from [buildable assembly](source/game.asm). The [inventory](review.json) leaves editorial acceptance pending. See [uncertainties](uncertainties.md). No structural lead was consumed or produced.

## Final acceptance

[Editorial review](editorial-audit.md) and [audit](audit.json) passed for pass-001 with 169 regions and 210 units. The audit rebuilt the source byte-identically and refreshed reading-after.asm. Redirect confirmed both player-dependent branches. No review entries remain pending.
