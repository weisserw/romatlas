# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary · current-source readability complete

Input pass-001. Frozen baseline prepared and verified here. Read [game.asm](source/game.asm) or the refreshed [reading copy](reading-after.asm). All 554 scaffold entries including the explained one-byte gap have review locations. The [inventory](review.json) splits 309 named units into 635 physical records at evidence boundaries. The source has 952 labels and 670 equates across the header, 16 PRG banks and 16 CHR banks. All classified bytes reviewed, no deferred classified ranges. Editorial acceptance remains pending.

The report templates identify speeders, robbers and escaped counts. Shop text identifies bullets and repairs. See UpdateZoneTimers, ResolveShot, RepeatCommand, PrepareScroll, CopyColumnSuffix and HandleNmi for representative mechanisms. RAM aliases distinguish overlays from patrol and sound state. Only the normal fixed bank view is assumed across program switches. A first edit bound one reset jump to the wrong physical window. Corrected all reset destinations to BootPatrol and reverified. A later duplicate branch label was disambiguated before the final check. [Verification](verification.json) passed byte-identical, ROM SHA-256 e47fd1e0acec88c148692cd6cfc87037efcbc3d59400a619f1a9d9a40d4d36ea. Refreshed reading-after.asm after verification.

[Redirect questions](uncertainties.md) cover the missing byte, boundaries and unusual field writes. Flashing mode probably represents the siren. Some table tails and exact handler entry conditions remain uncertain. No new runs, map changes or lead IDs. The analysis scripts for this pass are historical editing procedures tied to the frozen input. Keep the maintained source as authoritative.
