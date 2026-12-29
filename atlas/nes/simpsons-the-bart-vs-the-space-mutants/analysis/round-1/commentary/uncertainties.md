# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 structural questions

* In fixed PRG pair 14/15, InlineDispatch at CPU $EF6E pulls a return address and indexes $EF99. Check one handler per distinct selector and account for its parameter width before continuing through the records after CheckDescending ($F1AD). Similarly trace the continuation of AllocateUpperActor/AllocateLowerActor ($E666/$E672) and compare the lengths used by the calls in pages one through four.
* Page four (physical PRG 8/9) has parallel sound tables. StartEffect at $A056 indexes $A323 at stride eight and UpdateEffects at $A01A dispatches through $A0B8. Test the domain against fixed-page PlayEffect call sites, nonzero register writes, and callback boundaries. LocatePattern ($A749) treats high bytes zero and one as controls. Distinguish list and note streams before following further pointers.
* In fixed PRG, DecodePatch ($C6D4) uses carry from length bit seven to repeat one literal. Compare the $C71B/$C78E start and limit arrays, $C801/$C874 pointer halves and $C8E7 offsets with $CE1B bounds before accepting uniform ranges across all arrays.
