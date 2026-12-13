# Commentary progress — round 2 complete

Current-source readability is complete on pass-006: all 238,404 classified bytes
(90.94% of 262,160). The 23,756 unknown bytes in 232 intervals remain structurally
unknown, with exact local boundary notes. No remaining readability ranges.
Code 17,129; Data 83,432; Text 6,771; CHR Image 131,072 bytes.

Entire prior commentary was preserved before preparing the new baseline at
../analysis/round-002/commentary-pass-005. The preparation original is also retained.
Fresh baseline preparation was byte-identical. Carry matched physical intervals,
checked source boundaries and retained 5,898 exact source regions plus useful prior
symbols/prose and 327 prior meaningful unit reviews. It did not copy stale assembly
across changed unknown spans. The carried build was independently byte-identical.
The bare-incbin unknowns in generated source required explicit boundary recovery;
intermediate failed builds were corrected before source review proceeded.

Reviewed all 56,327 newly classified bytes, including 4,074 Code bytes, and the
changed dependencies/boundaries. Added 95 explained code groups, scoped course
pointer/wait/curve aliases, result digit overlays, audio synchronization/loop fields,
shop table symbols and mechanical branch names. Source explains championship wrap,
shop/equipment choices, result-time parsing/estimation/sorting, arithmetic helpers,
course wait/curve/spawn/call/return/finish mechanics and attribute queue records.

All 389 new Data regions have role/format or honest generic notes. Logical catalog,
stream and record labels expose course programs, curve strides/containers, audio
headers/events/envelopes, display row/RLE/nested scripts, encoded dialogue/dictionaries,
inline object fields/menu pointers, mapper recipes and palette expansion. Short slice
notes reference the shared explanation rather than repeat it. Existing literal Text
and CHR descriptions remain. Corrected stale prior scope claims for accepted music
commands, menu slices, dictionary extents and byte formatting. Scoped aliases avoid
interpreting course pointers as menu coordinates or result digits as live racer speed.

review.json retains its 7,844-entry full-ROM scaffold. All entries and 1,072 meaningful
units have reviewed summaries/current source locations. Prior sound reviews were
carried; code/data source inventory and all pending physical intervals were checked.
Source examples: AudioSynchronizeOrStop:928; DisplayDirectoryBank02:3393;
DialogueDirectoryBank02:3405; AdvanceChampionshipStage:5476;
CourseProgramDirectory:7638; CurveContainerDirectory:19397;
SortResultTimes:20914; CourseBeginCurve:28826;
QueueAttributeNibbleRow:44219; FormatTimeCountDigits:47622;
MapperRecipeDirectory:50976; PaletteRecordDirectory:50979.

Unresolved meanings and changed prior uncertainties are in uncertainties.md. The
seven-word music limit, overwritten audio high-byte load, nonexclusive curve row
strides, dynamic text expansion and unproved natural selection/reachability remain
explicit. R2-D02 shared bank/return contract frontier remains for separate redirect;
no structural research was required or used as an early commentary stop.

Final fresh verify: byte_identical=true; original ROM SHA256 unchanged. Source SHA256:
d3075b20239e8bbf0cecdbdad9bd807797136e2bc0f61d2bcab72565ebb2425e.
verification.json records the result; reading-after.asm refreshed after the last source
edit. Current map/state both SHA256 5c5e5940a67377e364f04aa0ac48ea21c14692c3e25224808d9a59990c9beaea
and match the fresh frozen baseline/manifest. Full inventory/editorial audit remains
pending for terminal acceptance. No audit, toolkit/map/state/input edits, publication,
deletion or server occurred. This is source readability completion, not whole-ROM
classification or final editorial/archive acceptance.
