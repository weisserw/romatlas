# Final editorial review — pass-004

Compared the frozen map and state with the previous round. Matched 1,300 unchanged physical spans including evidence and CPU views. Rechecked all eight changed spans against the new assembly origins and lengths. The [review](review.json) partitions 262,160 bytes across 1,308 regions and 2,234 unit records. Split routines retain their parent name across execution views, with each continuation pointing at its own source block.

* Checked symbol suffixes, direct numeric address operands and unit names against the listing. The 138 generic data records have local format or boundary notes instead of invented structure names. Binary includes account for 216,607 bytes. Reviewed examples include PRG identity tags, recurring screen streams and scroll gateway words.
* Traced the three four-way scroll sets through RunDisplayVector and compared SkipScroll. Named the word mask, bank register and strip distances. Distinguished page parity from destination writes. Corrected StageTrailingColumn's wrap explanation after checking the three shifts and BPL.
* Distinguished the room release join and cycling landing path. Both patch slots can select the first crack pattern. Updated names and comments to distinguish slot from pattern. Checked short coordinate copies and clarified the actor indices and reset scope.
* The eight detached returns are inferred. No ordinary jump falls through into them. See [limits](uncertainties.md). No pending editorial ranges.
