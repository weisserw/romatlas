# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round one working record

Prepared and verified pass-001. Address-keyed notes in notes/0 through notes/7 now cover the decoded PRG paths, including scheduler, camera, collision, target logic, actor page, audio and presentation. Keys are page plus CPU, preserving distinct MMC1 low windows. Remaining work before review credit is operand and data integration, application to source over all 710 ranges, verification and reading-copy inspection. Keep the frozen reference intact.

## Round one commentary handoff

All 710 [inventory entries](review.json) reviewed, covering physical [0, 262160). The 1,131 distinct unit ranges partition the file, with a spanning unit referenced again where evidence boundaries divide it. Covered all 10,289 instructions (21,970 code bytes), header, all low-window data and reset copies, fixed tables and padding, and sixteen CHR pages. No deferred classified source or unknown region. The original [classification](../analysis/progress.md) remains independent. No structural change or new redirect candidate arose from this reading.

[Current assembly](source/game.asm) and [symbols](source/names.inc) are authoritative. Phase notes and scripts record drafting work only. Keep the local assets with the source. The 16 KiB pair number in comments multiplies by two to give the first physical 8 KiB bank. Effective views remain in the scaffold. The data constants are CPU aliases resolved by the service mapping.

Checked the [reading copy](reading-after.asm) against the source and revised shared storage names, fractional timing, steering choices and helper paths. Selected line pairs below give assembly then reading copy.

|Path|Source|Reading copy|What to follow|
|---|---:|---:|---|
|DispatchSoundCommand and DecodeDuration|531, 1278|1310, 2057|Stacked handler-minus-one words, duration product, fractional codes four and six|
|TestLaneChange and RollTwoLanes|1914, 1946|2693, 2725|Direction gate, NoiseH low bit and restricted NoiseD sign|
|StepTravelingEffect|3558|4337|Delay underflow, alternating frames, sound cadence and edge retirement|
|ResolveStrip and ScaleStripIndex|6292, 6459|7071, 7238|Map index, 23-byte record scaling, metatile halves and attribute payload|
|TickTargetAnimation and FlagSecondaryType|10021, 10253|10800, 11032|Cue/frame/duration triples and secondary flag selection|
|UpdateContacts and CompareActorBounds|13919, 14007|14698, 14786|Exclusions, lane, wrap-aware overlap and bit mask publication|
|RunTaskPass and DispatchTask|15684, 15789|16463, 16568|Eligibility, delay, mapping, split handler and workspace|
|DecodeVideoRun|16582|17361|Direction, explicit step, repetition, fill and pointer carry|

A transient mismatch during specialization of scratch aliases was traced to separate actor counters using one name. The counters now have separate definitions. Final configured [verification](verification.json) rebuilt byte-identical, ROM SHA256 48ef2f7e9aff594ac51467251381fd8a6c6aa182c06a56f6d0556fd79865575e. Reading copy refreshed after verification. [Uncertainties](uncertainties.md) record static and hardware limits. Editorial audit remains pending for final acceptance.

## Final acceptance after R1

[Editorial review](editorial-audit.md) complete. Six stage descriptions and the sound library boundary note incorporate R1 without changing line locations. [Audit](audit.json) passed for 710 regions and 1,339 unit entries covering 1,131 distinct intervals. Fresh byte-identical verification and reading copy completed. No deferred ranges.
