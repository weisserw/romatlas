# Commentary uncertainties

## R1 disposition of C1 questions

The [initial questions](../analysis/c1/accept/uncertainties.md) and [R1 checks](../analysis/redirect/r001-fixed/findings.md) use fixed PRG slots [0,1,2,3]. File ranges count the header. The captures involved edited scenarios, so they support the stated behavior under those conditions. Natural reachability remains separate.

* **C1-Q1**. [StepMotionScript](source/game.asm#L4339) interprets a one-based ID. Known writers select horizontal IDs 1–8 and 11–12. No supported writer selected the vertical path or IDs 9, 10, 13 or 14. Both final horizontal words at file [$2042,$2046) point to CancelMotion code. No extra rate stream is established there.
* **C1-Q2**. [DrawWake](source/game.asm#L2497) consumes the last 48 bytes of the main grid art. The ten bytes at file [$12AA,$12B4) supply eight heading and two rotor offsets into the alternate set. Known main grids end before those offsets. The flight and steering samples confirmed [airborne body](source/game.asm#L7949) sprite writes for headings zero through three. The helicopter and side-blade descriptions are interpretations.
* **C1-Q3**. [ChooseTransition](source/game.asm#L10628) points to one of three embedded five-byte descriptors. [StartTransition](source/game.asm#L10231) reads that separate pointer. Route-eight gate samples with player X at $B0 advanced the script one byte on an ordinary override and retained it under $FF. Continued travel reached the road return. No parsed jump reaches a descriptor as a command. The route-eight [equipment read](source/game.asm#L3247) of the next opcode follows from indexing and the fetched lookup, without a data-bus capture. A random choice replaces it before use.

## Residual limits

The first eight bytes at file [$7D68,$7D80) match terrain column $BC. File [$7F40,$7FD5) duplicates the end of palette nine and palettes ten through thirteen. Known row bounds and [palette selection](source/game.asm#L9263) establish no additional indexed records. The alternating portions there and at [$14,$110) and [$7FD5,$800A) have no established fill purpose.

D1 static entry contracts stand. In particular [AdvanceSlotAnimation](source/game.asm#L2094) can enter player completion logic and requires a bounded frame. The lane scans test a loaded constant, and [CenterPeer](source/game.asm#L4243) cannot select its extra height through the consecutive comparisons. These behaviors are preserved. Expansion-register effects, use of every CHR tile and natural selection of every handler remain unconfirmed.
