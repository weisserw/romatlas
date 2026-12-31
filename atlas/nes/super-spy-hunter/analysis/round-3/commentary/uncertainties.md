# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-002 redirect

The four isolated $60 bytes remain unresolved. See [reading copy](reading-after.asm) at 5789, 7783, 9073 and 25096. File offsets are decimal with header.

* 29180 after QueueMetadataPair in bank 3. The second half transfers to CacheCollisionRow, so no sequential return is needed. Compare the two paths of QueueTilePair and the stack contract of the cache writer for evidence of an additional shared exit.
* 36641 after TickSixthRoad in bank 4. The final animation call is a tail jump. Compare the event and pattern sequencing of sibling road ticks for a common convention of a separate trailing return, including any entry via a callback list.
* 38907 after ApplyBend in bank 4. The final steering call also replaces a return. Check whether any short-circuit path, inline data read or companion full-scale operation owns the byte before FullBend.
* 99454 in bank 12 follows FourthRoadEmissionDone, itself a return targeted by both preceding tests. Check whether the adjacent encounter or emission entries have index-selected alternatives that require a second distinct return.

The direct edge and simple word checks in [pass-002](../analysis/round2/method.md) did not assign these bytes. None of the four has a demonstrated retrieval as data. The presence of $60 inside a known table elsewhere does not establish a data role here. A worthwhile comparison is whether the three tail-jump cases consistently append an unreachable return as part of otherwise bounded routines. Evaluate static structure separately from actual use.

The [earlier questions](../analysis/round-2/commentary/uncertainties.md) concerning corner words, strips, profiles, $ca21 and $d542 now have supported source boundaries. Complete saved captures now cover all seven uploaded images. Indirect RAM paths beyond the illustrated control flow, exact sample and phrase boundaries, the purpose of several effects, actual selector coverage and use of intact copied helpers remain uncertain. The PRG07 copy of the packet code requires a different assumed lower bank than pause. No runtime pair is inferred from the match.

## Redirect-002 outcome

[Comparison and rejection review](../analysis/redirect/r2/review.md) addressed these four questions. Comparable independent returns have entry evidence missing here. The bounded selector checks cannot exclude arbitrary computed entries. No supported next test remains. All four bytes stay unknown.
