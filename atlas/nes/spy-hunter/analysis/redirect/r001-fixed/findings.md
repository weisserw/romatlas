# R1 · redirect after C1 / pass-001

[Plan and revisions](plan.md) · [C1 questions](../../../commentary/uncertainties.md) · [source](../../../commentary/source/game.asm) · [check](check.py). Run check.py from the workspace root. It reads the D1 static format walker, current internal state, immutable input and saved scenario outputs only. CPU addresses hex, end-exclusive intervals, file = CPU − $7FF0 for PRG, CNROM [0,1,2,3]. No CHR latch changes affect these slots.

**Structural result.** All 655 evidence-bearing regions contiguous over [0,65552), 17,124 Code and 48,428 Data or Image bytes. Unknown complement [] across header, four PRG and four CHR banks. Unchanged [D1 breakdown and provenance](../../investigation.md). Zero bytes newly proposed or accepted. No classification lead IDs. Findings for final source review follow.

### C1-Q1 · selectors

[StepMotionScript](../../../commentary/source/game.asm#L4328) maps a nonzero low-six-bit ID to twice ID−1. LoadSlot/StoreSlot copy $070A,X ↔ $9A (lines 3466/3517), ClearSlotTail ($9BD7) and ClearTraffic zero fields. RewindSlotScript changes cursor only. Other writes:

* lines 4163/4170, 5617/5652, 6255–6277 write $41/$42, $44/$43 and $41/$42/$45/$46.
* CheckSwerveTimer (6020) receives $46/$48 east, $45/$47 west via speed and Up. EndMotionRun, CancelMotion and CancelTallSwerve clear.
* TestTrailHit 8347 initializes $19 to 1 after page test, negative oil/smoke differences can set 0. SlotOrdinal and RewindSlotScript preserve $19. At 8426 SEC/SBC therefore yields $4B or $4C.

No supported producer of 13/14, 9/10 or a high-bit vertical selector found. The last two horizontal words at file [$2042,$2046) equal $A0AA. Pointer equality alone cannot establish a second rate-stream use. CancelMotion clears both fields and falls into the shared cursor reset and RTS. Retain code, no assertion of dead entries or arbitrary-state impossibility.

### C1-Q2 · sprite bounds and appearance

[Grid](../../../commentary/source/game.asm#L1313) advances X by twice rows times columns. Main straight/turn/spin/crash grids collectively span offsets [$00,$7C), truck [$7C,$88) or [$B4,$BC), other bodies [$88,$B4). NMI wraps WakeClock at 12, so clock >> 2 chooses BC CC DC. DrawWake never sets AlternatePairs. Its three $24 grids occupy [$BC,$EC) exactly. All alternate callers explicitly set and clear $DF around their call. Correct lines 2518 and 2618 to put wakes in **main**. No main-grid extension into file [$12AA,$12B4). These ten bytes supply offsets only in identified paths.

Alternate pairs form a second exact partition. Flat and tall rotors take [$00,$0A) and [$0A,$1C). Eight bodies starting 1C 2C 34 44 4C 5C 64 74 alternate 16 and 8 bytes to $7C. Two flicker bursts to $9C, road sprite and its expanded form to $A6. This pins the boundary with movement code at $934A without needing every heading observed.

[heli](heli.json) from D1 air.snap stayed on page 1 through +168 (Y=3). [flight](flight.json) extended through +356. Heading 1 at +210 with page zero, Y=$D9, grid $22. At [+213](flight213.png) the body pairs at alternate offset $2C match sprite shadow $0224 after nine rotor cells. [+354](flight354.png) shows tracking, phase 2. $BB7F/$BB97/$BBEE fetched in traced windows. The helicopter description remains interpretive. 

### C1-Q3 · transfer gate

[ChooseTransition](../../../commentary/source/game.asm#L10606) installs $DAAF/$DB3C/$DBBC at $0188 for routes 6/7 left of $40 or 8 at/above $A0. Each F7 tag follows a three-byte F3 unconditional jump and no parsed branch points to it. Five bytes are tag, direction, divisor, mode-three step and pose; $0F selects mode 1 with fixed step four. RunTransition reloads the descriptor to $1E around rendering and restores scratch afterward. The parser's F7 arm itself would restart at the same pointer. Treat these as embedded descriptors, without assuming parser consumption.

[sail.snap](../../d1/sail.snap) has scroll Y 120, X 0 and player Y 131. X=$B0 gives column 23 and wrapped row 0, so $0417=10 supplies the gate. [gate](gate.json) with $DB82 and override 00 1F 08 08 0A advances to $DB83 at +1. [reset](reset.json) with $DB89 and all FF stays at $DB89. Both fetch $D7BF and $D53E, install $DBBC into both descriptor and scratch, mode 1 anchor $C8. Gate reaches $DB89 at +183, [$DB8A](gate303.png) at +303 and [$DBC5](gate689.png) route 9 at +689 with $03E4 distance and descriptor intact.

### Independent checks

* $FF30..$FFC4 matches $FE9B..$FF2F exactly, the final 21 bytes of palette 9 followed by palettes 10–13. StagePalette uses 32-byte alignment from $FD70. Script selectors 0–9, repeat choice 10–11 and transfer 12–13 end before this copy. IndexSixteenByteBlock has a different stride and no demonstrated consumer. State the exact duplicate in the generic block comment without assigning a further selector. $FD58..$FD5F likewise matches $FC78..$FC7F, terrain column $BC. Maximum column ID $D7 across all 110 rows, matching independently based 216-entry tile, attribute and terrain stores. No competing read established for this fragment. The adjacent alternating bytes, reset prefix and vector prefix retain D1 generic classifications.
* [D1 extra entries](../../d1/build.py) reviewed against source. $8E48 assumes a bounded frame and valid delay, tail-jumps to the player's crash check (including player completion effects), while $8E72 manipulates the analogous slot bits and shares its RTS. $C011 equality and greater paths converge on held-input masking. $CDDE parallels scroll subtraction. $CF14 extracts packed fields using the setter's layout, $CF48/$CFD9 prepare indices consumed directly on fallthrough. $D166 preserves X and uses the packet cursor. $D236 and $D270 share the $D24C buffer footprint at X, X+1, X+32, X+33. $D320 rotates four high bits before masking and adds the palette base with carry. These contracts support code independently of natural invocation. No new caller claimed.
* No unreviewed source ranges in C1. The sole indirect jump consumes inline handlers at five D1 barriers. Rechecked audio list adjacency and loop alignment, course jump alignment, F9 selectors and remaining generic data. No additional misdecode or boundary conflict. CHR capacity and latch contract still support Image independent of use per tile. No new evidence to infer exact expansion-write effects. The course jumps back through roads and water, no distinct final boss, victory or credits route identified. D1 already exercised Game Over, weapons, and later routes. Repeated long driving or artificially selecting code as rates would add no structural evidence.

### Follow-through and handoff

[Steering](turn.json) confirmed headings 0, 2 and 3 in addition to 1. At +227, +249 and +251 their body pairs match $0214, $0224 and $0214 respectively, after flat or tall rotor cells. [Arrival](arrival.json) reaches $0430 travel and clears mode and flags by +736. At [+901](arrival901.png) road traffic, player and score 90 visible, script $DBCE. One $A267 lookup fetched. During BeginRoadTransfer, route 8 indexes one byte beyond RouteEquipment, reading the $20 JSR opcode of FindEntryX ($A2C0) before replacing EquipmentId with MixFrameSeed & 3 (zero becomes one). The read address follows statically from route and operand, not a captured data bus event. Mention the provisional read at line 3255 and the retained eight-byte directory. No code boundary changes.

[Gate and approach tests](test.py), [extended flight](flight.py), [steering](turn.py), [arrival](arrival.py) use D1 snapshot imports before independent alternatives. The JSON files contain exact byte patches, inputs, sampling budgets in frames, traced windows, RAM and CPU hit counts. All are artificial, operations capped at 100000000 and timeout 120000 ms per step. Zero trace detail capacity by design. Reproduction should use fresh capture names to preserve these files. Scratch 3.5M and disk 20G free at handoff.

No unresolved code/data split, new classification request, or promising untested structural avenue. Revisit if a different producer, alias or competing decoding appears. Final editorial review should incorporate the wake, embedded descriptor, provisional equipment and duplicate data findings. Retain uncertain reachability separately. No archive, publication, source or map edits in R1.
