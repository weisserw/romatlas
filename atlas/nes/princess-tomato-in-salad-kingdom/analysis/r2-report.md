## Round 2 · Disassembly handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

This map count includes one user-authorized batch exception. Structural evidence still supports 262159 bytes, comprising 23869 code and 238290 data including text and header. The user allowed generic Data for the verified exact residual [[246901,1]] within the ten-byte limit. Region 696 is Manual with confidence 0, unknown meaning, no label or execution view. Mapped data totals 238291 bytes. Header 16/0 and physical PRG banks 00–31 each 8192/0 classified/unknown. Only bank 30 changed, to 6037 code and 2155 data including the exception.

[R1-C465](redirect/r1/review.md) remains structurally unresolved. The $60 at physical [0x3C475,0x3C476), fixed $C465 in [2n,2n+1,30,31], could be a separate RTS or a spare byte. Queue cleanup already returns at $C464 and WaitVideo starts at $C466. Prior direct, indirect and stacked transfer checks found no supported entry, and no pattern establishes padding. No new execution or reachability claims. Preserve the blocked lead unless distinguishing evidence emerges.

State and export matched verified pass-001c before annotation. Unique physical coverage including the header gave exactly the authorized complement. map.load and map.validate succeeded, followed by map.annotate, validation, save and export. Only the new region and next_id changed. State, export and [checkpoint](../maps/pass-002.json) match the [verification digest](pass-002-verification.json). Rebuild byte-identical, input SHA-256 unchanged. Prior editorial work covers pass-001c. [Toolkit report](toolkit-issues.md) unchanged, no toolkit issues found.
