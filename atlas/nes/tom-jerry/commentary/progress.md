# Commentary progress

## Round 2 · pass-002 · current-source review complete

Preserved [round 1](../analysis/round-1/commentary/progress.md) before
preparing the new baseline. The generated assembly changed only by nine
Manual Data markers. All prior map entries, views, physical ranges, layout
and ROM bytes matched. Carried forward 1,050 region reviews and rechecked
the nine singletons against their adjoining paths and the [prior investigation](uncertainties.md).
All 1,059 regions and 1,940 units in [review.json](review.json) have review
credit. No deferred ranges or new leads. Final editorial audit remains pending.

Checks in the [reading copy](reading-after.asm)

* CheckNoiseBedIntro and CheckNoiseEffectIntro at 2473 and 2704 branch
  past the possible overlapping skips to observed pitch loads. The alternate
  alignment disrupts stack balance or hardware writes. The two skips and
  seven possible returns are marked Manual Data with no execution claim.
* CommitLeftColumn at 17966 selects tiles alone or tiles and attributes
  from the scroll position. Both paths return before line 17992. SendColumnTiles
  at 7412 streams 30 tiles, then mirrors 26. Moved the mirror note after
  the last primary write at 7478.
* Group1Entry3FrameBounds at 10349 supplies signed rows to ProjectActorBounds
  at 20218. Facing differences exchange and negate the horizontal extents
  before camera subtraction and clipping. StepRasterLine at 15704 advances
  the minor coordinate on borrow and signals the final major step via carry.

[Verification](verification.json) rebuilt all 262,160 bytes identically.
Refreshed the reading copy from game.asm at SHA-256
ee29d336b75d09c01ed80199499728260bcc99eacd5eef5a74128a7537308597.

## Round 2 final editorial acceptance

The [strict audit](audit.json) passed all 1,059 regions and 1,940 units.
The [fresh rebuild](verification.json) matched the input byte for byte.
The expanded source matches the refreshed reading copy. All nine changed
entries point to the correct single-byte directives. Their notes preserve
the unresolved structural alternatives. No naming gaps remained in the
address suffix check.

The coordinator followed ReadActionToken at 12104 through both frame
lengths and the biased return table, DecodeSpawnPosition at 15142 through
the packed remainders and facing override, and FollowRelativeLine through
the delay, batch, error and termination paths around 15704. ClipActorTop
at 20322 explains the page borrow and the two clipping limits.
