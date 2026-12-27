# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001b

Current-source readability complete. Reviewed all 464 scaffold regions, including the one-byte unknown, with 347 physical units split into 653 records at region boundaries. Checked 8,355 instruction starts, named all 880 direct transfer targets and all direct RAM and hardware roles, and explained grouped data and CHR windows. Examples include the menu's pointer matrix, fixed-point flow timing, paired crossing visits, temporary pause backup, priority among ten sound voices and the synthetic return for frame callbacks. See [limitations](uncertainties.md) and [review](review.json).

Initial verification exposed an address bias from referencing relocatable data in the physical image. Absolute PRG origins corrected it. Subsequent builds, including the [final verification](verification.json), were byte-identical to 88dccbec4016e8462ff18b8af4c7b0461b9c11df2357d07c8c4f67634394f569. [Reading copy](reading-after.asm) refreshed. No readability ranges deferred. Editorial audit pending final acceptance. Structural redirect remains necessary.
