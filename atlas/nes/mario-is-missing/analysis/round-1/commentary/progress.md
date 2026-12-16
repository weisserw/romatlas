# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed current-source review

Prepared from verified pass-001. Frozen baseline and phase1-state match the current map and state at SHA-256 03d66486d21f467556870a7d75a5efb6846df26df0f665f4123308d5af9bf4f0. No prior review credit existed.

Reviewed all 148 physical entries and 578 units, including 496 code sections and 82 data, image, padding or boundary entries. Verified that the unit ranges partition all 262,160 bytes in order, each source location resolves to its named label, and no raw non-immediate addresses remain in instructions. The 13,074 original instructions occupy 29,722 bytes. The other 232,432 classified bytes retain their local binary references. The six unresolved bytes have individual [notes for redirect](uncertainties.md). No current-source readability ranges are deferred. Final editorial acceptance remains pending.

The [source](source/game.asm) distinguishes windowed pairs from fixed code, identifies callback and synthetic return addresses, and documents controls, scene descriptors, timer records, actor fields, scrolling, text tokens, music events, password encoding and the encounter sequence. Reviewed 939 additional control-flow labels and checked the 26 input lists against their handlers. Names for animations and cue pointers reflect visible use. No new execution or reachability claims were made.

Three source builds passed. The final python3 /root/romatlas/scripts/commentary.py verify . returned byte_identical true for ROM SHA-256 0c467bbf0742f2a36da0c9d0857be7a8c0de8624511c335b0352266a5b39857f and source SHA-256 2c9ceadbb668936310180891f5eebf80fdc74cc223cf7e7dce3bc0100ea253e1. See [verification](verification.json). The read command then refreshed [the reading copy](reading-after.asm). No final audit was run.
