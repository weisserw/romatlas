# Round 2 commentary handoff — current-source readability complete

Pass-006 classification unchanged: 238404/262160 bytes (90.94%);23756 unknown,
232 intervals. All currently classified source is readable; no deferred readability
ranges. Whole-ROM classification and terminal editorial acceptance remain separate.

Entire prior commentary preserved before fresh preparation at
../round-002/commentary-pass-005 (also commentary-preparation-original). Carry by
exact physical intervals/dependencies preserved5898 unchanged regions, useful names/
prose and327 old unit reviews. Fresh source boundaries checked; changed unknowns
were split rather than blindly copying prior assembly. Fresh baseline and carried
build both byte-identical. No blanket review invalidation.

All56327 new classified bytes reviewed, including4074Code.95 functional groups
explain audio synchronization/loop commands, championship wrap/ending, shop/equipment
choices, result-time conversion/estimation/sorting, course wait/curve/spawn/call/
return/finish, arithmetic and attribute output.389 new Data regions have format/role
or bounded generic notes; source labels expose catalogs, records and stream roots.
Full7844-entry scaffold retained;1072 meaningful units reviewed/current locations.
No pending readability entries/units. Evidence/artifacts: ../round-002/carry-report.json,
code-notes.tsv, applied-code-units.json, format-review.json, data-structure-units.json,
readability-review.json; ../../commentary/progress.md and uncertainties.md.

Examples ../../commentary/source/game.asm: AudioSynchronizeOrStop928;
AdvanceChampionshipStage5476; CourseProgramDirectory7638;
CurveContainerDirectory19397; SortResultTimes20914; CourseBeginCurve28826;
QueueAttributeNibbleRow44219; FormatTimeCountDigits47622;
MapperRecipeDirectory50976/PaletteRecordDirectory50979. Display/dictionary source
uses exact bank-local roots, preserves literal Text and explains FF-return/control/
RLE/nested/dynamic expansion formats. Scoped RAM names distinguish menu/course and
live racer/result overlays. Prior stale scope notes corrected where evidence changed.

Uncertainty remains explicit: seven supported music handler words, not eight;
AudioReadAuxiliaryWord high-byte overwritten by RAM26; curve64-stride containers do
not imply exclusive row packets; generic patterned data has no known consumer;
encoded source need not be a self-contained rendered message. No all-script natural
selection, natural championship completion, original generation or full hardware
compatibility claim. Prior uncertainties retained/revised with historical copy intact.

Next separate redirect frontier remains R2-D02 (../leads.json): bounded shared
E000/E003/E006/E009/E00C stack/bank/return contracts and supported caller fallthrough.
Existing annotations and structural evidence untouched. Do not repeat safe already
used QueueTextValue closure. No new structural claim or toolkit issue from commentary.

Final fresh verify byte_identical=true; source SHA256
d3075b20239e8bbf0cecdbdad9bd807797136e2bc0f61d2bcab72565ebb2425e;
../../commentary/verification.json. reading-after.asm refreshed after last source edit.
Input ROM SHA unchanged; map/state both5c5e5940a67377e364f04aa0ac48ea21c14692c3e25224808d9a59990c9beaea
match current frozen baseline/manifest. editorial_audit pending; no terminal audit,
map/state/input/toolkit edit, deletion, publication or server. Source/assets local.
