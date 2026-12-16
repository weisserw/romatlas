# Commentary progress

## Round 4 · pass-004

Both frozen inputs changed. Preserved [pass-003 commentary](../analysis/round-3/commentary/) before preparing this baseline. The generated listing changed only at file $00D75–76. [Migration](../analysis/r4/migrate.py) checked all 310 boundaries, carried 309 unchanged classifications with matching evidence and views, and checked coverage, locations and bank contexts for all 838 reviewed units. All 675 code unit names resolve in source. No raw numeric direct memory or branch targets surfaced. Current-source readability is complete. Final editorial audit remains pending.

[PatchCarrySetReturn](source/game.asm#L2040) bypasses the append cursor store. No known path takes this exit. Clarified why hidden rows consume stack space while repeating the same PPU destination. Named the clipped row countdown and visible height branch. [One byte remains ambiguous](uncertainties.md).

[Verification](../analysis/r4/commentary-verification.json) matched all 131088 bytes. Source SHA-256 ed161747bdf661a73762ffa908b9784f921768d02e5bc0f34358e4a61eab5329. [Reading copy](reading-after.asm) refreshed.

## Round 4 · final editorial acceptance

[Editorial review](editorial-audit.md) complete on pass-004. Clarified frame indices, drawing order and the unresolved boundary. [Audit](audit.json) passed for 310 regions and 838 units. Fresh rebuild matched all 131088 bytes and refreshed the [reading copy](reading-after.asm). No editorial backlog, new leads or toolkit issues. Classification remains incomplete at 131087 of 131088 bytes, displayed as 100.00% after rounding. [File $03A51](uncertainties.md) remains Unknown.
