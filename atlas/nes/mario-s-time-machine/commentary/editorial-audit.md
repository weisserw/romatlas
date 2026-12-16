# Pass-003 editorial review

The five changed source headings match the Manual Data intervals at lines 6842, 7871, 7903, 11902 and 14326 of [game.asm](source/game.asm). I checked their physical includes and adjacent control flow. The actor and motion transfers bypass the isolated bytes. The museum setup and audio wrapper already return. The rebound jump precedes a separate actor routine. In each case the comment preserves uncertainty about possible entry. The [decision](../analysis/manual-fallback.md) records why these bytes appear as Data.

The diff against the reviewed pass-002 listing changes only those headings. All prior names, instruction operands, resource descriptions and line references remain in place. The inventory check located 731 units, including 642 code units spanning 32,099 bytes and 89 data units. Their extents partition the 138 evidence-backed regions. The five generic ranges have reviewed boundary notes at region level. Assigning them named structures would suggest a role we cannot establish.

The listing covers 143 physical intervals with 14,165 instructions. The scan found no numeric direct operands. No stale references or pending editorial issues surfaced. See [limitations](uncertainties.md) for unresolved meanings and edited gameplay conditions, and the [strict audit](audit.json) for the rebuild and source digest.
