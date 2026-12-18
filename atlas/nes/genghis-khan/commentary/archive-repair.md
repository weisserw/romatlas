# Genghis Khan archive repair

The archive recipe failed at game.asm line 11617. The annotated listing used quoted display text where the frozen source referenced the cartridge image. The recipe cannot introduce new quoted data literals. The same issue affected 417 directives.

Each affected line now uses a bounded .incbin from the existing image.nes, with the physical file offset and length from its reviewed unit. Format arguments remain visible in order, including field widths. Each label, existing comment and source line number remains in place. The local original listing and prior verification records are in analysis/archive-repair-backups/. Neither the frozen inputs nor the review inventory changed.

## Verification

Decoded all 417 original directives and checked their labels, source locations and nonoverlapping ranges against the review inventory and input image. All 8,305 bytes matched, including line breaks and terminating zeros. Only those directive lines changed. The repaired game.asm has SHA-256 d73ddc024d23ba741d82314a31c8fc3871b1029c7d7d2db4079cb1d70472344e.

The strict [editorial audit](audit.json) passed for 2,254 regions and 2,319 attached unit records. The [fresh rebuild](verification.json) matched all 262,160 input bytes. The disposable archive probe passed. It restored the repaired source tree exactly, rebuilt the ROM byte for byte and reported editorial completion with no outstanding reasons.

## Limits

Reading the full text now requires the local cartridge image or the backed-up listing. This spelling change leaves the [prior findings](progress.md) and [uncertainties](uncertainties.md) intact, including the distinction between artificial ending tests and natural victory. The archive test targets only a disposable location.
