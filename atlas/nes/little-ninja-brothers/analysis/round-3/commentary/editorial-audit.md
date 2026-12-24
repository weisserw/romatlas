# Pass-003 editorial review

The review covers all 262,160 physical bytes with the scaffold frozen at bbc0708c. Retained the valid source review and inspected changed boundaries, consumers and remaining concrete inconsistencies. [Pre-edit source and inventory](../analysis/round-3/pre-audit/) preserve the line numbers cited by redirect-003. The historical editing helpers should not be rerun over later changes.

* Checked each ObjectStride use. Attribute row and plane dimensions now govern both source and destination steps in QueueAttributeColumn. UpdateMotionPreset has an independent group size. SelectTimedSceneMessage adds the scene bias with carry set. The refill reader retains its separate bias.
* Checked remaining direct numeric indexed loads and code labels used as data bases. Named the adjusted menu, scene and battle views. Biased reads can reach preceding bytes for low indices. The data notes distinguish the known first targets from overlapping patch contents.
* DispatchSlotPhase resolves a directory of 28 phase-list pointers followed by seven code words for command two. The inventory splits these at file $9C6D. Commands 10 and 18 point inside existing lists. The aliases reflect slot addresses in the scene window. This refines the reading of stored words without changing classification or asserting which commands run.
* Split eight code entries at existing instruction labels, including PrepareMapViewport and AdjustLevelCounters. Checked all source locations and physical unit partitions after revising comments, branch targets and aliases. Reviewed suffixes for embedded addresses. Numbers retained in field, bit, selector and service names describe their uses.
* [Redirect-003](../analysis/redirect/r3/review.md) leaves the three $60 bytes unresolved. [Uncertainties](uncertainties.md) also apply to this review. Editorial acceptance covers the boundary explanations and does not establish whole-ROM classification.

The official [audit result](audit.json) records the inventory counts and fresh source and ROM hashes. The reading copy is [reading-after.asm](reading-after.asm).
