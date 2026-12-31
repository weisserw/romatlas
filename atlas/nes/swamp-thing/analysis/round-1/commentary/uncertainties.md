# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Fixed pair and unresolved boundaries

Use [the pass complement](../analysis/d1/unknown.json) for half-open physical ranges. With upper banks 14 and 15 fixed, AwardReturns at CPU $e4f2 contains five words. Its last word is $e4fb, so RTS enters the unclassified $60 at file $1e50c (CPU $e4fc). The out-of-range award path explicitly selects this index. Check this as a no-op fallback, independently of whether any pickup selects it naturally. Compare adjacent $60 runs against other isolated return values and handler exit conventions. Distinguish an extra executable return from alignment or a gap after a data record. The four copies at $1e53b follow a returning sound helper. The other unresolved $60 bytes here separate completed routines as well. A separate reference or consistent boundary model would help. No reachability inference from the stored minus-one values.

## Pair three dispatch leads

With slots [6,7,14,15], EffectHandlers at file $c6af contains $8557 for IDs ten and eleven. StartHeldEffect loads $8564 into Y:A then ReplaceEffectHandler writes this PC into the RAM slot used by CallEffect. File $c574 is a single $60 exactly there. Check this as an independently registered no-op callback with a normal JSR stack, even if no playback is observed. Similarly ModulationTargets at $e2df has $a2e3 at index four and $a2e6 at index one. File $e2f3..$e2f6 can select Y=4 and fall through BIT absorbing LDY #2. Both paths then use the same duty-cycle loop with Y as the divider. Check the two explicit vector contracts and preserve the alternate overlapping execution even if one path needs byte emission.

## Switchable selectors and remaining gaps

The eight event blocks now emit named targets and distinguish direct entry depth from the later selector bias. Compare the known event entry PCs with adjacent parallel arrays, including candidates not produced by those events. For example, pair two [SwaySelector](source/game.asm#L15411) spans four increments before its tail, with a further five at file $9a13. Compare the position base $9e17 and the timing base $9e2b (CPU) and any alternate uses. A direct consecutive four-byte layout there accommodates five records. The candidate increments would require a different interpretation, potentially unused entry stubs with invalid record numbers. Test the other prefixes independently, including the high group that adds sixteen and the steering path that adds thirteen. A missing natural selector alone does not reject a supported routine.

At file $1a2c in pair zero the values 1 and 2 follow a transition return and precede [AnchorDestinations](source/game.asm#L4284). The position arrays starting at CPU $9a1e use a series of three-byte and four-byte spacings. Compare their actual index paths via AnchorDestination against earlier aliases before extending any claimed array. Contrast the four small values following the alternate scene stop at CPU $9921. Recheck isolated returns after parallel helpers separately from those between scene data, including the one next to FormFloors. No proposed map change is included here.

Exact identities of many enemies, some transient flags and pattern themes remain uncertain. Names such as guard, emitter or walker describe behavior. Shared scratch and mode-local variables have aliases, and some groups overlap. In particular the nominal victory delay lookup can reach following instructions. The source keeps that access instead of expanding the table by assumption. The area descriptor tails and the switched resource banks retain coarse boundaries from the [pass review](../analysis/d1/notes.md). There is no claim that all entries are selected naturally.
