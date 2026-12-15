# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • Current-source commentary complete

Reviewed [all 271 scaffold entries](review.json) across physical $00000–30010. The 728 reviewed units include 583 code units, 112 data, 18 image, six text, six padding and three explained unknown intervals. Every entry has a source location, summary and bank or storage context in its units. No classified interval is deferred. The separate final editorial audit remains pending.

[Assembly](source/game.asm) and [reading copy](reading-after.asm) cover the game loop, UI and endings, split-screen rendering, player and ball physics, computer movement, input, both audio copies, mapper, vectors and all CHR pages. The 1,939 labels and 610 equates include RAM, object fields, state IDs, operand aliases and hardware ports. All direct control transfers and non-immediate address operands are symbolic. All 13 BIT overlaps expose their alternate loads. Split action, transition, motion, display and sound tables reference their targets by name. Examples include HandleInbound at line 6724, ResolveShot at 7488, PulseOneCommandTable at 9095, ReadControllers at 12957 and ComputeSalary at 14968. Local editing helpers use the pass-001 addresses and are historical working material. Do not replay them against later source.

[Fresh verification](verification.json) rebuilt all 196,624 bytes identically to SHA256 49604bf5cfb87a089d2c9f105a36c981495f4f8c80655bba410159d72bb7ba5e. Assembly SHA256 c5449593e01ec6e560eeac20f26092f83fc5d9cec0984a0e4b0dc9e52af174ae. Reading copy refreshed after verification. Frozen map and state still match pass-001. There were no new toolkit issues.

[Redirect questions](uncertainties.md) include the seven unresolved bytes and a correction to the role of the opening sprite attributes. Classification remains 196,617 of 196,624 bytes. No map, ROM or frozen baseline edits were made.
