# Commentary progress — round 3 complete

Current-source readability is complete on pass-008: all 257,004 classified bytes
(98.03% of 262,160). Code 25,636; Data 93,524; Text 6,772; CHR Image 131,072.
The 5,156 unknown bytes in 141 intervals retain exact boundary/uncertainty notes.
No remaining current-source readability ranges; whole-ROM classification is separate.

Entire previous commentary was preserved before preparation at
../analysis/round-003/commentary-pass-006-preserved. Its source remains SHA256
d3075b20239e8bbf0cecdbdad9bd807797136e2bc0f61d2bcab72565ebb2425e.
Fresh pass-008 preparation and the physical-block carry both rebuilt byte-identically.
Carried 7,716 exact source regions and valid prior review; 3,915 changed regions
were reviewed against current boundaries and bank/stack/consumer evidence. No stale
assembly was copied into changed ranges. Full prior evidence and prose remain local.

Reviewed all 18,600 newly classified bytes: 8,507 Code and 10,093 Data/Text.
Applied 156 functional code groups and 94 data/text explanations. Source covers
bank3 equipment/capacity choices, credit and reel arithmetic/motion/rewards, saved
record menus; bank5 presentation/unlock/particle motion; bank11 shop/save/panel
continuations; replicated reset views; fixed-bank save repair, audio mapping,
road/raster setup and formatting. Added scoped reel/credit RAM aliases, stable object
field expressions, inline-field count and balance constants. Branch targets preserve
physical/effective-bank identities and meaningful group context.

Corrected bank11 BC44 / $17C54..$17CA4 to AddPackedPriceToBalanceOrClamp: it adds a
decoded packed award/refund to four-byte balance and clamps at $05F5E0FF. Both
course-award and old-car exchange callers, inventory and prose now agree. Audio
stop/synchronization removes the command-loop frame rather than AudioUpdate's
outer caller. DCEC changes6/7 to12/13 under valid-input conditions; temporary audio
0/1 remains separate from the saved12/13 shadow. AE12 inline fields, E896 merged
recipe9/16/20, C329 forced recipe7 and C539 raster pointers have explicit caveats.

The 11,631-entry full-ROM scaffold is intact. All entries and 1,323 meaningful units
have reviewed summaries/current source locations; prior valid units were preserved
and affected dependency records corrected. Unknowns remain opaque. Catalog notes
explain bounded consumers/layouts or honestly unresolved mixed formats, including
the localized four-byte sprite-record overlap and numeric data ending at $0750A.
Source examples: AudioSynchronizeOrStop:982; BuyEquipmentLevel:5885;
EvaluateReelLines:12207; FormatCreditCount:16411; SpawnPresentationParticle:25805;
AddPackedPriceToBalanceOrClamp:40531; RaceSpriteCatalogBank12:41561;
LoadRoadRasterPointers:49930; RepairSaveCopiesAndRestorePointers:62080;
SaveRecordBaseDirectory:62200.

Unresolved meanings/preconditions are in uncertainties.md. Mixed menu/sprite/traffic
catalog allocation, exact gameplay units, natural selector coverage, malformed-input
termination and remaining structural frontiers are not invented. No new structural
question was needed to finish readability; existing residuals remain in
../analysis/unknown-round-003.json for separate redirect.

Final fresh verify: byte_identical=true; original ROM unchanged. Current source SHA256:
346f1ea480f9ad4d6dcd1f61b7cf5654ac8238e964148431bd14ade4f1f50ec8.
verification.json matches the current source; reading-after.asm refreshed after the
last source edit. Final bounded checks confirmed full inventory, all changed code
and data covered, refreshed review references, no stale CompareShopCost, unchanged
map/state and preserved prior source. Intermediate duplicate-label failure was fixed
before coherent source batches and final rebuild passed. Final editorial/archive
audit remains pending; no audit, toolkit/map/state/input edits, publication, deletion
or server occurred. This completes readability, not whole-ROM classification or final
editorial acceptance.
