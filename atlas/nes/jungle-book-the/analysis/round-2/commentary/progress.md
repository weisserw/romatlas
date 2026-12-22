# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary on pass-001

Reviewed all current source. The 1,948 physical intervals comprise 1,725 code spans, 39 data or text spans and 184 unresolved gaps. The 406 named code units include shared entries and substantial internal blocks. The 1,852 review records split code units at provenance boundaries and include the data structures. The scaffold remains intact and the final editorial decision remains pending.

The buildable [assembly](source/game.asm) uses [role symbols](source/roles.inc) for RAM, hardware, tables and recurring constants. PRG zero and one cover projectile and sound code plus the low window caption view. Two through four cover movement, map expansion, title and scripted scenes. Five and six include actor movement and rewards. Fixed banks cover motion, OAM, collision, interrupts, input and spawn tracking. Resources in eight through thirteen and all CHR blocks retain local binary backing with format and scope notes. The unclassified complement includes bank seven. No classified spans are deferred.

The first annotated build matched the original. After reviewing conditional labels, adding mechanism notes and refining scene aliases, the final [verification](verification.json) again matched all 262,160 bytes, SHA256 df71e36f3910de9678c93453486310dd87b8df83eea76250c5a376e7528ba0b3. Refreshed [reading copy](reading-after.asm). Current map and internal state both match the frozen baseline at cafdc580bcc8915fa92ba2d98ef6ec15d2cb7394c9ba63b5ba36f386f6f4168a. Structural classification and observed execution have not changed. See [uncertainties](uncertainties.md) and the [handoff](../analysis/r1/commentary.md). No toolkit findings.
