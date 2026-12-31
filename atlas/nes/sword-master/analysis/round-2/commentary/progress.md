# Round 2 commentary handoff

Current-source readability is complete for verified pass-002. The [review](review.json) covers all 602 intervals with 1,534 unit records, 17,907 instructions spanning 37,347 bytes, 224,812 other classified bytes and one explained unknown. No source ranges deferred. Whole-ROM classification remains incomplete. Final editorial audit passed.

Both map and state changed. Preserved the [complete prior tree](../analysis/round-1/commentary/) before preparation. The [local transfer](carry.py) checked all 585 retained regions, their views, image and layout, and compared both generated listings. Reused sound review work with updated source locations. R1-01 through R1-06 add 15 instruction bytes and three operand remnants in 16 regions. R1-07 remains open. See [limits](uncertainties.md).

Checked long stretches and data consumers in the [reading copy](reading-after.asm). Updated matching historical copies where applicable. Representative source checks include the following.

* [Volume envelope](source/game.asm#L4266) steps through duration pairs, skips zero lengths and applies aligned backward loops. Duty and pitch use the same control convention.
* [Panel displays](source/game.asm#L7684) distinguish intended VRAM fields from calls that now enter a movement helper. [Panel boundary](source/game.asm#L8284) separates the raw byte from the copied immediate.
* [DispatchObject](source/game.asm#L17151) splits by sign and transfers the caller’s stack to the handler. [Default handler](source/game.asm#L10540) follows a NOP that all 122 default words bypass. [Raised strike](source/game.asm#L15697) retains its own spare exit but branches to the first scan’s return.
* [Background fade](source/game.asm#L20616) scales the selector and fills four job records. [Sprite palette](source/game.asm#L21129) copies two groups to the upper shadow. [ResolvePose](source/game.asm#L23980) extracts the origin and count before reflection and OAM wrap handling.

Pre-audit [verification](pass-002-verification.json) rebuilt the complete original byte-identically. Refreshed and checked the reading copy at that checkpoint. The transfer script assumes these two frozen trees and would overwrite later commentary edits.

## Final editorial acceptance

The [redirect check](../analysis/redirect/r2-panel/review.md) left both frozen inputs unchanged. The [audit](audit.json) passed all 602 intervals and 1,534 unit records. The [final rebuild](pass-002-editorial-verification.json) was byte-identical and the [refreshed reading copy](reading-after.asm) was checked. Preserve this source independently of carry.py, which predates editorial acceptance.

Traced branch sources for detached returns and corrected thirteen exit labels with inventory ownership and source references. Existing evidence line numbers remain stable. [SkipDisabledSplit](source/game.asm#L21743) belongs to the zero-mode test following configuration data. [SkipAttackDecision](source/game.asm#L10628), [EndBodyContactScan](source/game.asm#L15797) and [FinishNormalPose](source/game.asm#L24173) now identify the actual callers. The camera update and biased dispatcher genuinely share an exit.

[Loss handling](source/game.asm#L21207) checks clear first. [Continue](source/game.asm#L21419) starts on the left. Right chooses zero and Start confirms after direction input, matching the artificial defeat test. Timeout retains the choice. [Retry](source/game.asm#L21345) clears the loss flag and charges a limited credit. Game Over leaves loss set and returns to the opening. No new map claims. R1-07 remains unresolved.
